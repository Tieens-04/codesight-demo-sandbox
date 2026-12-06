"""Order repository queries."""

from typing import Any

from app.db import CursorProtocol, execute_query


def get_order_by_id(cursor: CursorProtocol, order_id: str) -> dict[str, Any] | None:
    """Fetch an order row safely using bound parameters."""
    return execute_query(
        cursor,
        "SELECT id, owner_id, total_cents, status FROM orders WHERE id = ?",
        (order_id,),
    )
