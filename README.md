## Local development

This project is tested on **Python 3.10**, and that is configured in three places:

- **GitHub Actions** (`.github/workflows/test.yml`)
- **Travis CI** (`.travis.yml`)
- **tox** (`tox.ini`)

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

   The tests validate that Python 3.10 is present in the CI configs and
   that the repository can be tested locally with `python -m unittest`.

4. After making changes, re-run the tests and ensure everything is green.
