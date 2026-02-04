# Python 3.10 CI Configuration

This project is tested on Python 3.7, 3.8, 3.9, and **3.10**. The Python 3.10
support is verified in three places:

- **GitHub Actions**: `.github/workflows/test.yml` – Runs tests on both Linux and
  Windows runners across all supported Python versions.
- **Travis CI**: `.travis.yml` – Configured to test all supported versions.
- **Local testing**: `tox.ini` – Defines environments for multi-version local
  testing using tox.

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

   This verifies that Python 3.10 is properly included in all CI configurations.

4. To test locally across multiple Python versions, use tox:

   ```bash
   tox
   ```
