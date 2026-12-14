from typing import List

from fastapi import FastAPI

tickets = [
    {
        "id": 101,
        "title": "Payment service unavailable",
        "severity": "critical",
        "status": "open",
    },
    {
        "id": 102,
        "title": "Incorrect dashboard layout",
        "severity": "low",
        "status": "open",
    },
    {
        "id": 103,
        "title": "Authentication Failed",
        "severity": "critical",
        "status": "closed",
    }
]

def get_open_tickets(list_tickets: List[dict]) -> None:
    for ticket in list_tickets:
        if ticket["status"] == "open":
            print(ticket)

def get_critical_tickets(list_tickets: List[dict]) -> None:
    for ticket in list_tickets:
        if ticket["severity"] == "critical":
            print(ticket)


app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}