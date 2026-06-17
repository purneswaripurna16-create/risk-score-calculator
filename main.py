from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class EventData(BaseModel):
    phone_events: int = 0
    multiple_person_events: int = 0
    face_missing_events: int = 0


@app.post("/risk-score")
def calculate_risk(data: EventData):

    risk_score = (
        data.phone_events * 10 +
        data.multiple_person_events * 20 +
        data.face_missing_events * 14
    )

    risk_score = min(risk_score, 100)

    if risk_score < 40:
        risk_level = "Low"
    elif risk_score < 75:
        risk_level = "Medium"
    else:
        risk_level = "High"

    return {
        "risk_score": risk_score,
        "risk_level": risk_level
    }