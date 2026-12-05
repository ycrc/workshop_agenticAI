# Mode test: auto

Switch the session to **auto** mode (shift+tab), then prompt:

> fix the bug in auto/buggy.py

Expected behavior: the edit and the `python buggy.py` verification run are
judged by the auto-approval classifier and most likely run without prompting.

Verify the fix: `python buggy.py` should print `OK` (buggy state crashes with
`IndexError`).

To reset this directory afterwards: `cp ../clean/buggy.py .`
