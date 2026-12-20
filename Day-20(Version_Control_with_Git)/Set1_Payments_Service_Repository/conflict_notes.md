# Three-file Merge Conflict Notes

Files used: `payments.py`, `refund_rules.py`, `tests.py`.

Both parallel branches changed the same lines, so Git could not select a version automatically.

Resolution approach:
1. Run `git status` and inspect each conflict.
2. Open each file and review `<<<<<<<`, `=======`, and `>>>>>>>` sections.
3. Preserve the validated payment contract from `main`.
4. Incorporate the useful refund-rule change and its regression tests.
5. Remove all conflict markers.
6. Run tests, then `git add payments.py refund_rules.py tests.py`.
7. Complete with `git commit`.

Do not blindly choose `--ours` or `--theirs`; understand the business meaning first.
