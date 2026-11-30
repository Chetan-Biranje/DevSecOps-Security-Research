# DevSecOps and secure CI/CD: technical research notes

## Scope

Defensive review and authorized lab work only.

## Technical analysis and remediation

Use least-privilege CI tokens, pinned dependencies, secret scanning, static analysis and dependency review. Record failures and verify remediation before release.

## Evidence and verification

Historical notes describe a six-job CI lab, a corrected Semgrep rule with tests, and a reusable workflow for secret, code and dependency scanning. Current builds and claimed efficiency gains are not verified.

Future verification should preserve sanitized test cases, expected and observed results, environment versions and remediation checks. No new test execution is claimed in these notes.

## Reference

- https://owasp.org/www-project-devsecops-guideline/
