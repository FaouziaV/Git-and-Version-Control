# Branching Strategy Recommendation

**Recommendation: Trunk-based development with short-lived feature branches** for a reporting codebase that values release stability while still needing frequent integration.

- Keep `main` deployable and protected by required reviews and CI.
- Integrate small changes frequently through short-lived branches.
- Use release tags such as `v1.0.0` to identify tested release points.
- Use a release branch only when a supported release must receive maintenance while new work continues.

GitFlow can be useful when the organisation has scheduled releases, long-lived maintenance branches and formal release hardening. It introduces more branches and merge coordination. Trunk-based development reduces long-lived divergence, provided automated tests and review gates are reliable.
