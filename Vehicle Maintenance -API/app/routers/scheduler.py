from fastapi import APIRouter, Header, HTTPException
from typing import Optional

from app.models.schemas import DepotResult, SchedulerResponse
from app.services.api_client import fetch_depots, fetch_vehicles
from app.services.knapsack import solve_knapsack

router = APIRouter()


@router.get("/schedule", response_model=SchedulerResponse)
async def schedule_vehicles(authorization: Optional[str] = Header(None)):

    # this is a protected route so we need a valid bearer token
    if not authorization:
        raise HTTPException(status_code=401, detail="Authorization header is missing")

    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Use Bearer token format - 'Bearer <your_token>'")

    token = authorization.split(" ")[1]

    # fetch depots and vehicles from the affordmed evaluation service
    depot_data = await fetch_depots(token)
    vehicle_data = await fetch_vehicles(token)

    depots = depot_data.depots
    vehicles = vehicle_data.vehicles

    depot_results = []
    grand_total_impact = 0

    # run knapsack for each depot separately
    # every depot has its own mechanic hours budget so we optimize per depot
    for depot in depots:
        max_impact, chosen_tasks, hours_spent = solve_knapsack(vehicles, depot.MechanicHours)
        grand_total_impact += max_impact

        depot_results.append(DepotResult(
            depot_id=depot.ID,
            mechanic_hours=depot.MechanicHours,
            hours_used=hours_spent,
            hours_left=depot.MechanicHours - hours_spent,
            impact_score=max_impact,
            tasks_count=len(chosen_tasks),
            selected_tasks=chosen_tasks
        ))

    return SchedulerResponse(
        total_depots=len(depots),
        total_vehicles=len(vehicles),
        total_impact=grand_total_impact,
        depot_results=depot_results
    )
