"""Order business logic enforcing tenant isolation."""

from typing import Any

from app.auth import verify_tenant_ownership
from app.db import CursorProtocol
from app.orders_repo import get_order_by_id


def read_order_receipt(
    cursor: CursorProtocol,
    actor_id: str,
    order_id: str,
) -> dict[str, Any] | None:
    """Load an order receipt after verifying tenant ownership."""
    order = get_order_by_id(cursor, order_id)
    if order is None:
        return None
    verify_tenant_ownership(actor_id, str(order["owner_id"]))
    return order
