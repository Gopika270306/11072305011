# Vehicle Maintenance Scheduler - AffordMed

Microservice for the AffordMed campus hiring assignment.

Fetches depot and vehicle data from the evaluation API then runs
a 0/1 knapsack algorithm to find the best set of maintenance tasks
for each depot without exceeding their mechanic-hours budget.

---

## Project Structure

```
vehicle_scheduler/
│
├── main.py                      # app entry point
├── requirements.txt
│
└── app/
    ├── models/
    │   └── schemas.py           # pydantic models
    │
    ├── routers/
    │   └── scheduler.py         # GET /api/v1/schedule
    │
    └── services/
        ├── api_client.py        # calls the affordmed evaluation API
        └── knapsack.py          # 0/1 knapsack DP algorithm
```

---

## Setup

```bash
# 1. create virtual environment
python -m venv venv

# 2. activate it
venv\Scripts\activate        # windows
source venv/bin/activate     # mac/linux

# 3. install dependencies
pip install -r requirements.txt

# 4. run the server
uvicorn main:app --reload
```

Server runs at → http://localhost:8000

---

## API

### GET /api/v1/schedule

**Header required:**
```
Authorization: Bearer <your_token>
```

**Example using curl:**
```bash
curl -X GET "http://localhost:8000/api/v1/schedule" \
     -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

**Example response:**
```json
{
  "total_depots": 5,
  "total_vehicles": 30,
  "total_impact": 215,
  "depot_results": [
    {
      "depot_id": 1,
      "mechanic_hours": 60,
      "hours_used": 58,
      "hours_left": 2,
      "impact_score": 42,
      "tasks_count": 10,
      "selected_tasks": [
        {
          "TaskID": "abc-123",
          "Duration": 5,
          "Impact": 9
        }
      ]
    }
  ]
}
```

---

## Swagger UI

FastAPI auto generates docs at:
- http://localhost:8000/docs
- http://localhost:8000/redoc

---

## Algorithm

**0/1 Knapsack (Dynamic Programming)**

Each depot gets its own optimal schedule:
- Capacity = MechanicHours (total hours available)
- Weight = Duration (how long the task takes)
- Value = Impact (operational importance score)
- Goal = maximize total Impact without exceeding MechanicHours

Time complexity: O(n × W) per depot
