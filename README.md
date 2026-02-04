## Local development

1. Create and activate a virtual environment (example for Windows PowerShell):

   ```powershell
   python -m venv .venv
   .venv\\Scripts\\Activate.ps1
   ```

2. Install any development tools you need (there are no hard runtime
   dependencies for this tiny example).

3. Run the self-check test suite:

   ```bash
   python -m unittest
   ```

   This project is tested on Python 3.10. CI configuration updated in GitHub Actions, Travis CI and tox.

4. Once you have updated all required CI configs to include Python 3.10,
   re-run the tests and ensure everything is green.
