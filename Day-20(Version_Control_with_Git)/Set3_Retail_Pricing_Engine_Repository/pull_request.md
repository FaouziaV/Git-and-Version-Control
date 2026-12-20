# Pull Request: Festival Discount Rule

**Title:** feat: add festival discount rule

## Summary
- Add a reusable festival discount calculation.
- Keep the pricing calculation separate from catalogue concerns.
- Add tests for the expected discounted amount and boundary inputs.

## Test plan
- Run all unit tests.
- Verify a ₹100 base price at 10% discount returns ₹90.
- Verify zero discount returns the original price.
- Verify invalid discount rates are rejected.

## Risk
Pricing affects customer checkout totals. Require review and CI before merging.
