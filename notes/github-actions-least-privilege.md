# Review GitHub Actions permissions by job

The [API authorization demo workflow](https://github.com/Chetan-Biranje/Chetan-Biranje/blob/main/.github/workflows/research-api-authorization.yml) checks out code, installs Python, and runs unit tests. It declares `contents: read`. This job has no step that needs to modify GitHub state.

| Step | Access needed for this workflow |
| --- | --- |
| Check out the repository | Read repository contents |
| Set up Python | No additional repository token permission |
| Run tests | No additional repository token permission |

## Review checklist

- Read the workflow triggers and identify which inputs can come from pull requests.
- List what each job reads and writes. Grant write permissions only to the job that performs the corresponding operation.
- Check whether a workflow can run with an empty permission set, then add permissions required by its steps.
- Review dependencies and reusable workflows for their token and secret requirements.
- Keep untrusted code away from jobs that can publish artifacts, write to the repository, or use deployment secrets.
- Rerun the functional checks after narrowing permissions. A passing run confirms the job still works under the declared configuration.

The [reference run](https://github.com/Chetan-Biranje/Chetan-Biranje/actions/runs/46970504429) completed successfully with the explicit read-only contents permission.
