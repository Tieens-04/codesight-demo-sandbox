"""Database query helper enforcing bound parameters."""

from typing import Any, Protocol


class CursorProtocol(Protocol):
    def execute(self, sql: str, params: tuple[Any, ...]) -> Any: ...
    def fetchone(self) -> dict[str, Any] | None: ...


def execute_query(
    cursor: CursorProtocol,
    sql: str,
    params: tuple[Any, ...],
) -> dict[str, Any] | None:
    """Execute a parameterized SQL statement and return a single row."""
    cursor.execute(sql, params)
    return cursor.fetchone()
