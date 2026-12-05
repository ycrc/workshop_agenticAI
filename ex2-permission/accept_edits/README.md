# Mode test: accept_edits

Switch the session to **accept edits** mode (shift+tab), then prompt:

> fix the bug in accept_edits/buggy.py

Expected behavior: the file edit is auto-approved (inside the working
directory), but the `python buggy.py` verification run prompts — `python` is
not on the managed allow list and accept edits does not cover Bash.

Verify the fix: `python buggy.py` should print `OK` (buggy state crashes with
`IndexError`).

To reset this directory afterwards: `cp ../clean/buggy.py .`
