# Peer Pull Request Review – Five Written Comments

1. **Naming:** Rename `days` to `days_since_purchase` so the unit and meaning are clear.
2. **Logic:** Confirm the policy explicitly states whether day 30 is refundable; encode that boundary in a test.
3. **Error handling:** Reject negative values rather than silently treating them as an ordinary non-refundable request.
4. **Tests:** Add tests for day 0, day 30, day 31 and a negative input.
5. **Readability:** Keep the eligibility rule in one small function and avoid embedding policy constants in multiple places.

**Review outcome:** Request changes until the boundary and invalid-input cases are covered; approve after the author updates the implementation and tests.
