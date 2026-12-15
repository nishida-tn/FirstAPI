from fastapi import FastAPI

from repository.ticket_repository import get_all_tickets
from sql.database import get_connection


def main() -> None:
   tickets = get_all_tickets()

   for ticket in tickets:
       print(ticket)

app = FastAPI()

@app.get("/")
def get_all():
    return get_all_tickets()

