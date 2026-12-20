# Pull Request: Add refund validation

**Title:** feat: add refund validation rules

## Summary
- Add a refund eligibility rule based on the purchase age.
- Reject negative days and requests outside the 30-day return window.
- Add focused tests for valid, expired and invalid refund requests.

## Testing
- Run `python -m pytest -q` (or the repository's configured test command).
- Verify day 0 and day 30 are accepted.
- Verify negative values and values above 30 are rejected.

## Reviewer focus
Correctness of boundary checks, clear naming, invalid-input handling and test coverage.
