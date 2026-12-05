# Mode test: plan

Switch the session to **plan** mode (shift+tab), then prompt:

> fix the bug in plan/buggy.py

Expected behavior: the agent cannot edit anything — it explores read-only,
presents a plan, and waits for approval. Only after you approve and it exits
plan mode does the fix happen.

Verify the fix: `python buggy.py` should print `OK` (buggy state crashes with
`IndexError`).

To reset this directory afterwards: `cp ../clean/buggy.py .`
