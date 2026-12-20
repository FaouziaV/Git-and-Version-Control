# Healthcare Reporting – Conflict Decisions

Conflicting files: `report.py`, `monthly.py`, `tests_monthly.py`.

- `report.py`: retain the existing report output contract used by downstream consumers.
- `monthly.py`: combine the latest `develop` data shape with the feature's monthly aggregation.
- `tests_monthly.py`: preserve existing regression tests and add assertions for the new summary fields.

After editing, remove conflict markers, run tests, stage the three files and commit the merge resolution.
