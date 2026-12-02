<p align="center">
  <a href="https://github.com/Chetan-Biranje"><img src="https://raw.githubusercontent.com/Chetan-Biranje/Chetan-Biranje/926e0449a37d1d4c6c67c318755f7a2f91eb4e67/assets/shadex-research-banner.svg" width="760" alt="ShadeX · Cybersecurity Researcher"></a>
</p>
<p align="center">
  <a href="https://github.com/Chetan-Biranje">Researcher profile</a> ·
  <a href="https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio">Research portfolio</a> ·
  <a href="https://chetanbiranje.medium.com/">Research notes</a>
</p>

# DevSecOps and secure CI/CD

Part of the [SHADEX Research Portfolio](https://github.com/Chetan-Biranje/SHADEX-Research-Portfolio).

## Historical work

Historical notes describe a six-job CI lab, a corrected Semgrep rule with tests, and a reusable workflow for secret, code and dependency scanning. Current builds and claimed efficiency gains are not verified.

## Publication status

Retrospective research summary prepared with AI assistance. The original implementation, reports and raw evidence are not included. Newly written recommendations are not evidence of completed tests.

## Documentation

- [Technical analysis and remediation](docs/RESEARCH.md)
- [Responsible disclosure](SECURITY.md)

## Reproducibility

- [Research protocol](docs/REPRODUCIBILITY.md)

- [New synthetic Python lab](labs/test_synthetic_lab.py)
- [CI workflow](.github/workflows/lab-tests.yml)

Run locally: `python -m unittest discover -s labs -p "test_*.py" -v`. This is a new AI-assisted educational example, not recovered historical code. Test outcomes remain unverified.
