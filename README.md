# challenge-devops-003
## incrementN DevOps Assignment

This service is partially instrumented — metrics exist, but some are wrong or misconfigured, and there's a real performance issue hiding in it that you're expected to find using the observability stack, not by just reading app.py and guessing.

## Your Task

- Fork this repo in your GitHub account
- Leave the `main` branch as is. Create a new branch from `main` where you will make changes
- Run `docker-compose up`, confirm the app and Prometheus targets are healthy
- Run the included load script (`load.sh`) against the app for a few minutes
- Using Prometheus, find and fix:
  - Any misconfiguration preventing metrics from being collected correctly
  - A metric that's the wrong type for what it's measuring
  - A real resource/performance issue that only shows up under sustained load
- Add a Prometheus alerting rule that would have caught the issue you found
- Raise a PR to `main`
- Write a short `RCA.md` covering what was wrong, how you found it (what query/graph revealed it), what you changed, why - commit this into the branch as well
- Send back your PR link

AI tools are fine to use. But make sure you understand what code changes you made and why. You are responsible for every change you introduce in a PR. So you should be able to explain each change clearly and confidently.
