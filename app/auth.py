"""Tenant ownership and authorization helpers."""

class AuthorizationError(PermissionError):
    """Raised when an actor attempts cross-tenant resource access."""


def verify_tenant_ownership(actor_id: str, owner_id: str) -> None:
    """Ensure the authenticated actor owns the requested order."""
    if not actor_id or actor_id != owner_id:
        raise AuthorizationError("Actor does not own target order")
