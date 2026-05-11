from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import scheduler

# to run: uvicorn main:app --reload

app = FastAPI(
    title="Vehicle Maintenance Scheduler",
    description="AffordMed assignment - picks best vehicle maintenance tasks per depot using 0/1 knapsack DP",
    version="1.0.0"
)

# cors middleware so we dont get blocked by browser later
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scheduler.router, prefix="/api/v1")


@app.get("/")
def root():
    return {"message": "Vehicle Scheduler API is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
