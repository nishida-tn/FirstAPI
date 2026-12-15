from sql.database import get_connection


def get_all_tickets() -> list[dict]:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT * FROM tickets ORDER BY id"
            )
            return cursor.fetchall()

def get_ticket_by_id(ticket_id: int) -> dict | None:
    pass

def create_ticket(
    title: str,
    description: str,
    severity: str,
) -> int:
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "INSERT INTO tickets (title, description, severity) VALUES (%s, %s, %s)",
            )
            return cursor.lastrowid

