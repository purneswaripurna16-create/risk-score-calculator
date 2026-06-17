# Risk Score Calculator

A FastAPI-based backend service that calculates a risk score from monitoring events and categorizes the risk level.

## Objective

This project calculates a risk score based on different monitoring violations such as:

* Phone usage events
* Multiple person detection events
* Face missing events

The API returns:

* Risk Score (0–100)
* Risk Level (Low, Medium, High)

---

## Tech Stack

* Python 3
* FastAPI
* Uvicorn

---

## Project Structure

```text
risk-score-calculator/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/risk-score-calculator.git
cd risk-score-calculator
```

### Create Virtual Environment

```bash
python3 -m venv venv
```

### Activate Virtual Environment

Mac/Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run Application

```bash
uvicorn main:app --reload
```

Server will start at:

```text
http://127.0.0.1:8000
```

API Documentation:

```text
http://127.0.0.1:8000/docs
```

---

## API Endpoint

### POST /risk-score

Request:

```json
{
  "phone_events": 2,
  "multiple_person_events": 1,
  "face_missing_events": 3
}
```

Response:

```json
{
  "risk_score": 82,
  "risk_level": "High"
}
```

---

## Risk Scoring Logic

| Event Type             | Weight |
| ---------------------- | ------ |
| Phone Events           | 10     |
| Multiple Person Events | 20     |
| Face Missing Events    | 14     |

Formula:

```text
Risk Score =
(phone_events × 10)
+ (multiple_person_events × 20)
+ (face_missing_events × 14)
```

Maximum score is capped at 100.

---

## Risk Levels

| Score Range | Level  |
| ----------- | ------ |
| 0 - 39      | Low    |
| 40 - 74     | Medium |
| 75 - 100    | High   |

---

## Edge Cases Handled

### Missing Logs

Request:

```json
{}
```

Response:

```json
{
  "risk_score": 0,
  "risk_level": "Low"
}
```

### No Violations

Request:

```json
{
  "phone_events": 0,
  "multiple_person_events": 0,
  "face_missing_events": 0
}
```

Response:

```json
{
  "risk_score": 0,
  "risk_level": "Low"
}
```

---

## Deployment

This project can be deployed on Render.

Start Command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

Build Command:

```bash
pip install -r requirements.txt
```

---

## Author

Purneswari Ramisetty

