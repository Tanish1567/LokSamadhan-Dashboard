# LokSamadhan Dashboard

A public grievance dashboard that records complaints and sends each one to the right city department automatically.

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)
![HTML](https://img.shields.io/badge/HTML-E34F26?style=flat-square&logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)

> [!NOTE]
> This is an independent student project with sample data. It is **not an official government website** and is not affiliated with the Delhi Government or the Chief Minister's Office.

## Features

- Table of complaints with ticket ID, district, department, status and date
- Filter by district
- Form to add a new complaint
- Automatic department routing based on words in the complaint

## How routing works

| Words in the complaint | Department |
|---|---|
| water, sewer, leakage, tanker | Delhi Jal Board |
| light, power, transformer | Electricity (BSES) |
| garbage, drainage, road | Municipal Corp (MCD) |
| hospital, clinic, medicine | Health Dept |
| police, patrolling, security | Delhi Police |
| school, teacher, education | Education Dept |
| anything else | General Administration |

The rules are checked from top to bottom, and the first match is used.

## Run it

You need **Python 3.10 or newer**.

```bash
git clone https://github.com/Tanish1567/LokSamadhan-Dashboard.git
cd LokSamadhan-Dashboard
pip install fastapi uvicorn pandas
uvicorn back:app
```

Keep that terminal open, then open `index.html` in your browser.

## Data

The app starts with sample complaints and keeps new ones in memory, so no database setup is needed. Restarting the server resets the data.

## API

| Endpoint | Purpose |
|---|---|
| `GET /api/grievances` | List all complaints |
| `POST /api/grievances` | Add a complaint |

Example:

```json
{
  "citizen_name": "Test User",
  "description": "Water leakage near the market",
  "district": "New Delhi"
}
```

Interactive docs: http://127.0.0.1:8000/docs

## Author

[Tanish Pawar](https://github.com/Tanish1567)
