import httpx
from fastapi import HTTPException
from app.models.schemas import DepotAPIResponse, VehicleAPIResponse

BASE_URL = "http://4.224.186.213/evaluation-service"

# token is passed in from the request header each time
# we never store it anywhere - just forward it to the external API


def get_auth_headers(token: str) -> dict:
    return {"Authorization": f"Bearer {token}"}


def check_response(response: httpx.Response):
    # handle common auth errors first
    # 401 = token is wrong or expired
    # 403 = token is fine but doesnt have access to this route
    if response.status_code == 401:
        raise HTTPException(status_code=401, detail="Token is invalid or expired")
    if response.status_code == 403:
        raise HTTPException(status_code=403, detail="Access denied - check your token permissions")
    if response.status_code >= 400:
        raise HTTPException(
            status_code=response.status_code,
            detail=f"Upstream API error: {response.text}"
        )


async def fetch_depots(token: str) -> DepotAPIResponse:
    async with httpx.AsyncClient(timeout=15.0) as client:
        try:
            response = await client.get(
                f"{BASE_URL}/depots",
                headers=get_auth_headers(token)
            )
        except httpx.ConnectError:
            raise HTTPException(status_code=503, detail="Cannot connect to depot service")
        except httpx.TimeoutException:
            raise HTTPException(status_code=504, detail="Depot service took too long to respond")

    check_response(response)
    return DepotAPIResponse(**response.json())


async def fetch_vehicles(token: str) -> VehicleAPIResponse:
    async with httpx.AsyncClient(timeout=15.0) as client:
        try:
            response = await client.get(
                f"{BASE_URL}/vehicles",
                headers=get_auth_headers(token)
            )
        except httpx.ConnectError:
            raise HTTPException(status_code=503, detail="Cannot connect to vehicles service")
        except httpx.TimeoutException:
            raise HTTPException(status_code=504, detail="Vehicles service took too long to respond")

    check_response(response)
    return VehicleAPIResponse(**response.json())
