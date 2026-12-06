# Architecture & Security Invariants

## 1. Parameterized Database Queries
- Every SQL query in `app/` MUST pass bound parameters via `execute_query(conn, sql, params)` with `?` placeholders.
- Never interpolate `order_id`, `user_id`, or `tenant_id` into SQL strings using f-strings or `%`.

## 2. Tenant & Ownership Authorization
- Every service or route handler returning or mutating an order record MUST call `verify_tenant_ownership(actor_id, order['owner_id'])` from `app/auth.py` before returning data.

## 3. Safe Frontend API Client
- `web/apiClient.ts` MUST encode dynamic path segments with `encodeURIComponent`.
