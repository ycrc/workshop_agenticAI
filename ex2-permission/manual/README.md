# Mode test: manual (default)

Switch the session to **manual / default** mode (shift+tab), then prompt:

> fix the bug in manual/buggy.py

Expected behavior: every unlisted action prompts — both the file edit and the
`python buggy.py` verification run. (Slurm/module/curl commands are still
pre-allowed by the managed allow list.)

Verify the fix: `python buggy.py` should print `OK` (buggy state crashes with
`IndexError`).

To reset this directory afterwards: `cp ../clean/buggy.py .`
