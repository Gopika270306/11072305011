from pydantic import BaseModel
from typing import List


# these match exactly what the affordmed evaluation API returns
# checked the response format from the assignment docs

class Depot(BaseModel):
    ID: int
    MechanicHours: int


class Vehicle(BaseModel):
    TaskID: str
    Duration: int
    Impact: int


class DepotAPIResponse(BaseModel):
    depots: List[Depot]


class VehicleAPIResponse(BaseModel):
    vehicles: List[Vehicle]


# response models we send back to the client

class SelectedTask(BaseModel):
    TaskID: str
    Duration: int
    Impact: int


class DepotResult(BaseModel):
    depot_id: int
    mechanic_hours: int
    hours_used: int
    hours_left: int
    impact_score: int
    tasks_count: int
    selected_tasks: List[SelectedTask]


class SchedulerResponse(BaseModel):
    total_depots: int
    total_vehicles: int
    total_impact: int
    depot_results: List[DepotResult]
