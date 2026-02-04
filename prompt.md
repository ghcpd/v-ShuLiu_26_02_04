You are working in a small Python project focused on CI configuration
and multi-version testing.

Your tasks in this repository are about **maintenance**, not adding new
business features. The goal is to make sure the project clearly supports
Python 3.10 in all of its basic tooling, and that this support is
verified by automated tests.

### 1. Background and goal

- The project currently contains a tiny table implementation in
  `src/mini_table.py` and some tests under `tests/`.
- CI configuration lives in three places:
  - GitHub Actions: `.github/workflows/test.yml`;
  - Travis CI: `.travis.yml`;
  - Local multi-version test runner: `tox.ini`.
- The provided self-check tests in `tests/test_ci_config.py` already
  express the desired end state: Python 3.10 should be present in all of
  these configurations.

Your goal is to update the configuration and tests so that they are
consistent with the requirement "this project is tested on Python 3.10"
while keeping the existing tiny business logic unchanged.

### 2. What you need to do

1. **Update CI and local tooling to include Python 3.10**:
   - Extend the Python version matrix in `.github/workflows/test.yml` so
     that the workflow runs on Python 3.10 in addition to the existing
     versions.
   - Extend the Python version matrix in `.travis.yml` to include
     Python 3.10.
   - Update `tox.ini` so that there is a `py310` environment in the
     `envlist`, and it uses the same `python -m unittest` command.

2. **Make the self-check tests pass**:
   - Run `python -m unittest` from the project root.
   - Investigate the failures in `tests/test_ci_config.py` and update
     the configuration files so that these tests pass without weakening
     the assertions.

3. **Add at least one additional self-check test**:
   - Create a new test file or test case under `tests/` which verifies
     some aspect of the updated configuration. For example, you could
     check that the GitHub Actions matrix still includes Windows runners
     or that the tox `envlist` contains only the expected Python
     versions.
   - Design this new test so that it would have failed in the initial
     baseline state but passes after your changes.

4. **Update the README**:
   - Update `README.md` so that it clearly states that the project is
     tested on Python 3.10 and briefly mentions the three places where
     this is configured (GitHub Actions, Travis CI and tox).
   - Ensure that the README instructions for running the self-check
     tests locally are accurate for your final configuration.

### 3. Constraints

- Do not change the observable behaviour of the `Table` class in
  `src/mini_table.py`.
- Prefer minimal, targeted changes that are directly related to the
  maintenance task.
- Do not remove existing self-check assertions; you may tighten them if
  needed, but they must still validate the presence of Python 3.10 in
  the configuration.

### 4. Suggested commands

From the project root, you can use commands like:

- Create and activate a virtual environment
  (example, adjust to your shell as needed):

  ```bash
  python -m venv .venv
  # Windows PowerShell:
  .venv\\Scripts\\Activate.ps1
  ```

- Run the tests:

  ```bash
  python -m unittest
  ```

Use a simple "red to green" cycle: run the tests, read
failures, apply small changes, and re-run until everything is green.
