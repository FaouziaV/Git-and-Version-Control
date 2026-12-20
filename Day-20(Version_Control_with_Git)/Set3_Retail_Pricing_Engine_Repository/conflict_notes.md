# Retail Pricing – Parallel Pull Request Conflict

Conflicting files: `pricing.py`, `festival.py`, `tests_festival.py`.

Resolution:
- Keep one agreed public pricing function signature in `pricing.py`.
- Combine the intended festival rule with the latest catalogue assumptions in `festival.py`.
- Preserve both PRs' useful test intentions, removing duplicate or contradictory assertions.
- Run the complete pricing test suite and inspect the final diff before completing the merge.

Do not resolve a pricing conflict solely by accepting the newest file: compare the expected checkout total and business rule.
