# GitFlow versus Trunk-Based Development

| Aspect | GitFlow | Trunk-based |
|---|---|---|
| Main branches | main, develop, release, hotfix and feature | One main trunk plus short-lived branches |
| Integration | Often later in the feature lifecycle | Frequent |
| Release model | Suits scheduled/versioned releases | Suits continuous delivery |
| Merge complexity | More long-lived branches can diverge | Smaller changes reduce divergence |
| Controls | Release branch and merge policies | CI, feature flags and protected main |

**Recommendation:** Trunk-based development for weekly price-rule changes. Small pull requests, automated tests, protected main and feature flags help keep the main branch deployable. Use GitFlow if the organisation needs parallel supported release lines or a formal release-hardening period.
