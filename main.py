from fastapi import FastAPI
from assesment1.event import ScheduleEvent
from pydantic import BaseModel,Field, EmailStr
from datetime import datetime
from typing import Dict,Any

app = FastAPI()

class ScheduleRequest(BaseModel):
    email: EmailStr = Field()
    start_time: datetime = Field()
    end_time: datetime = Field()

class ScheduleResponse(BaseModel):
    status: bool = Field(..., description="Success or failure flag")
    event_details: Dict[str, Any] = Field(
        ..., description="Calendly event creation response"
    )

@app.post("/schedule_link",response_model=ScheduleResponse)
async def create_calendly_event(request : ScheduleRequest):
    calendly = ScheduleEvent(request.email,request.start_time,request.end_time,"https://api.calendly.com/event_types/12345ABCDE")
    calendly.get_organization()
    event_types = calendly.scheduling_link()
    event_collection = event_types.get("collection", [])
    if not event_collection:
        return {
            "status": False,
            "event_details": {"message": "No event types found"}
        }

    scheduling_url = event_collection[0].get("scheduling_url")
    return {
        "status": True,
        "event_details": {
            "scheduling_url": scheduling_url,
            "raw_data": event_types
        }
    }