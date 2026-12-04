# Defensive CI/CD security gates

Define release requirements before selecting scanners. Combine unit tests, dependency audits, static analysis and secret scanning. Restrict workflow permissions, pin reviewed actions, protect credentials and separate deployment privileges. Assign finding owners and time-limited exceptions. Verify fixes with regression tests.

Suggested Python checks: pytest, pip-audit, Bandit. Install reviewed dependencies in an isolated environment. This is guidance, not an activated workflow or verified production configuration.

Reference: [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final).
