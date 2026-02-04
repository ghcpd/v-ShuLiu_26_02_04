# CI compatibility: Python 3.10 ✅

This small project is tested on Python 3.10 across three places:

- GitHub Actions: `.github/workflows/test.yml` (matrix includes Python 3.10)
- Travis CI: `.travis.yml` (includes `3.10`)
- tox: `tox.ini` (includes a `py310` environment)

Running the self-check tests locally

1. Create and activate a virtual environment (example for Windows PowerShell):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

2. Run the self-check test suite to verify the CI configurations include Python 3.10:

   ```bash
   python -m unittest
   ```

All tests should pass when the configurations are correctly updated to include Python 3.10 and the GitHub Actions workflow includes a Windows runner.
