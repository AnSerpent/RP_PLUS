---
description: Run format check, lint, typecheck, and tests
---

Run the project quality gates and report the exact results:

!`uv run ruff format --check . && uv run ruff check . && uv run pyright && uv run pytest`

If a check fails, explain the root cause. Fix only issues introduced by the current change; list pre-existing findings separately instead of rewriting unrelated code.
