# mini-table (CI maintenance)

This repository's CI and local tooling are configured to test the project
on Python 3.10 in addition to older supported versions.

CI locations updated to include Python 3.10:

- GitHub Actions: `.github/workflows/test.yml`
- Travis CI: `.travis.yml`
- tox: `tox.ini` (added `py310` env)

Running the self-checks locally:

1. Create and activate a virtual environment (PowerShell):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Run the self-check tests:

   ```bash
   python -m unittest
   ```

All tests validate that CI configs include Python 3.10 and basic test
commands use `python -m unittest`. If the tests pass, the project is
correctly configured for Python 3.10.
