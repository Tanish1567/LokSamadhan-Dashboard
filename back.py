from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import pandas as pd

app = FastAPI(title="Delhi CM Grievance Engine")

# Enable CORS cross-origin calls so your custom HTML file can fetch data seamlessly
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MOCK_GRIEVANCES = [
    {
        "ticket_id": "DLH-752846",
        "citizen_name": "Anita Sharma",
        "description": "No water supply in Greater Kailash block-B for 3 days. Tankers requested but not delivered.",
        "district": "South Delhi",
        "department": "Delhi Jal Board",
        "status": "In-Progress",
        "date": "04 Jun 2026"
    },
    {
        "ticket_id": "DLH-496593",
        "citizen_name": "Harish Chand",
        "description": "Contaminated water supply in Seelampur - urgent quality test needed.",
        "district": "North East Delhi",
        "department": "Delhi Jal Board",
        "status": "In-Progress",
        "date": "03 Jun 2026"
    },
    {
        "ticket_id": "DLH-988867",
        "citizen_name": "Deepak Yadav",
        "description": "Open drainage near Civil Lines metro station - mosquito breeding.",
        "district": "North Delhi",
        "department": "Municipal Corp (MCD)",
        "status": "Received",
        "date": "01 Jun 2026"
    },
    {
        "ticket_id": "DLH-762323",
        "citizen_name": "Geeta Devi",
        "description": "Sub-district hospital Narela waiting time exceeds 4 hours daily.",
        "district": "North Delhi",
        "department": "Health Dept",
        "status": "Received",
        "date": "31 May 2026"
    },
    {
        "ticket_id": "DLH-585850",
        "citizen_name": "Faisal Ahmad",
        "description": "20 broken lights along Mathura Road service lane.",
        "district": "Central Delhi",
        "department": "Municipal Corp (MCD)",
        "status": "In-Progress",
        "date": "30 May 2026"
    },
    {
        "ticket_id": "DLH-685891",
        "citizen_name": "Kavita Joshi",
        "description": "Need additional patrolling in Mayur Vihar Phase-3 after 9 PM.",
        "district": "East Delhi",
        "department": "Delhi Police",
        "status": "Received",
        "date": "30 May 2026"
    },
    {
        "ticket_id": "DLH-885030",
        "citizen_name": "Neha Bansal",
        "description": "Mohalla clinic in Rohini Sector-7 short of essential medicines.",
        "district": "North West Delhi",
        "department": "Health Dept",
        "status": "In-Progress",
        "date": "29 May 2026"
    },
    {
        "ticket_id": "DLH-660041",
        "citizen_name": "Priya Nair",
        "description": "MCD school in Daryaganj missing 4 teachers since term began.",
        "district": "Central Delhi",
        "department": "Education Dept",
        "status": "In-Progress",
        "date": "29 May 2026"
    },
    {
        "ticket_id": "DLH-417436",
        "citizen_name": "Meena Aggarwal",
        "description": "Transformer issue in Khan Market causing voltage fluctuations.",
        "district": "New Delhi",
        "department": "Electricity (BSES)",
        "status": "Resolved",
        "date": "29 May 2026"
    }
]

import random
def generate_random_dlh_id():
    return f"DLH-{random.randint(100000, 999999)}"

class GrievanceCreate(BaseModel):
    citizen_name: str
    description: str
    district: str

def auto_route_department(description: str) -> str:
    text = description.lower()
    if any(k in text for k in ["water", "leakage", "sewer", "sewage", "jal", "tanker"]):
        return "Delhi Jal Board"
    elif any(k in text for k in ["light", "streetlight", "transformer", "power", "electricity", "bses"]):
        return "Electricity (BSES)"
    elif any(k in text for k in ["drainage", "garbage", "trash", "mcd", "road", "lights"]):
        return "Municipal Corp (MCD)"
    elif any(k in text for k in ["clinic", "hospital", "medicine", "health"]):
        return "Health Dept"
    elif any(k in text for k in ["patrolling", "police", "security", "law"]):
        return "Delhi Police"
    elif any(k in text for k in ["school", "teacher", "education"]):
        return "Education Dept"
    return "General Administration"

@app.get("/api/grievances")
def get_grievances():
    return MOCK_GRIEVANCES

@app.post("/api/grievances")
def create_grievance(payload: GrievanceCreate):
    new_ticket = {
        "ticket_id": generate_random_dlh_id(),
        "citizen_name": payload.citizen_name,
        "description": payload.description,
        "district": payload.district,
        "department": auto_route_department(payload.description),
        "status": "Received",
        "date": "22 Jun 2026"
    }
    MOCK_GRIEVANCES.insert(0, new_ticket)
    return new_ticket
