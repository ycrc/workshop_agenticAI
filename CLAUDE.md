# Workshop: AI agents on Yale clusters

This repo holds hands-on teaching exercises. All data is synthetic.

## Environment
- Sessions run on a Bouchet compute node (`agent` partition, small memory allocation).
- Keep work lightweight. Do not submit batch jobs (`sbatch`) or start long-running computations.
- Do not install packages or create conda environments; use what is already available. If something is missing, say so and ask.

## Python environment (required)
- All Python code in every exercise must run in the `python-common` conda environment.
- In interactive sessions, load Miniconda and list the available environments to find `python-common`:
  ```bash
  module load miniconda
  conda env list
  ```
- After confirming `python-common` is listed, activate it before running Python:
  ```bash
  conda activate python-common
  ```

## Scope
- Work only inside the current exercise folder. Do not read or modify other exercise folders.
- Treat provided input files (data, logs, scripts) as read-only unless explicitly asked to edit them. Write outputs to new files.
- Ask before overwriting any existing file.
