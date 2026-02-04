# Mini Table Project

This project implements a tiny table data structure and is tested on Python 3.10 (along with 3.7, 3.8, and 3.9).

The CI configuration ensures testing across multiple Python versions in three places:
- GitHub Actions: `.github/workflows/test.yml`
- Travis CI: `.travis.yml`
- Local multi-version testing: `tox.ini`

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

   This will verify that the CI configurations include Python 3.10 and other expected settings.
