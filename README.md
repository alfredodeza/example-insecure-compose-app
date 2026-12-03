# Shelf: a containerized app that keeps itself secure

A small book search made of two services, each in its own container: a website (`web/`)
and an API (`api/`) with a little SQLite database, started together with Docker Compose.
Then the steps that let GitHub watch the repository it lives in: push protection and
secret scanning, a security policy and private vulnerability reporting, code scanning with
CodeQL, Dependabot for the packages and the base images, and two GitHub Actions workflows,
pinned and least-privilege, that test and lint every change and scan both images every day.

The app starts with every weakness in place on purpose: an old base image pinned by digest,
an older `requests` with known advisories, a search query built from what the user types,
a `CMD` written as a plain string instead of JSON, and no workflows at all. It only ever runs on your
own computer, at `127.0.0.1:8305`. Never point these examples at a site you don't own.

## Setup

You need:

* [Docker](https://docs.docker.com/get-started/get-docker/) with Compose (`docker compose`).
* [uv](https://docs.astral.sh/uv/), which installs Python and each service's pinned
  packages (`uv sync --directory web`, `uv sync --directory api`), and runs
  [zizmor](https://docs.zizmor.sh) 1.33.1 with `uvx zizmor@1.33.1`.
* Git, and the [GitHub CLI](https://cli.github.com) signed in with `gh auth login`.
* `curl` and `patch`, which most systems already have.
* Hadolint runs from its own image, `hadolint/hadolint:v2.15.1`: nothing to install.

`sh test.sh` runs both services' tests. It leaves out the API's quote test, which fails until
the search query is fixed (`fixes/parameterized-query.patch`).

## Your own practice repository

This repository is the practice repository from the videos, with every change already in
it. Every GitHub step happens in a public repository of your own, so start from its first
version, tagged `start`: download
https://github.com/alfredodeza/example-insecure-compose-app/archive/refs/tags/start.zip,
unzip it, make an empty public repository on GitHub with your own account, and in the
unzipped folder run:

```bash
git init -q -b main
git add .
git commit -m "First version of the shelf app"
git remote add origin git@github.com:<you>/example-insecure-compose-app.git
git push -u origin main
```

## The steps, in order

1. `docker compose up -d`, then `curl 127.0.0.1:8305/health` and
   `curl "127.0.0.1:8305/?q=the"`. `docker compose down` stops it.
2. In the repository's Settings, Advanced Security: turn on Secret Protection and push
   protection.
3. Write a made-up Slack webhook address to `api/notify.env` and try to push it (add,
   commit, `git push`): the push is refused. Make the address up yourself: in
   `SLACK_WEBHOOK_URL=https://hooks.slack.com/services/T…/B…/…`, put 8 random capital letters
   and digits after `T`, 10 after `B`, and 24 letters and digits at the end. Take the commit
   back with `git reset HEAD~1` and delete the file.
4. Turn on private vulnerability reporting (Settings, Advanced Security). Then
   `cp fixes/SECURITY.md SECURITY.md`, commit and push.
5. Turn on code scanning (CodeQL, default setup). Then `uv run --directory api pytest -q`
   (one test fails), `patch api/app.py fixes/parameterized-query.patch`, the tests again,
   commit and push.
6. Turn on Dependabot alerts and security updates. `mkdir .github`,
   `cp fixes/dependabot.yml .github/dependabot.yml`, commit and push; merge Dependabot's
   pull requests for the base images.
7. `mkdir .github/workflows`, `cp fixes/checks.yml .github/workflows/checks.yml`, check it
   with `uvx zizmor@1.33.1 --offline .github/workflows/`, commit, push, and
   `gh run watch --exit-status`.
8. `patch .github/workflows/checks.yml fixes/hadolint-job.patch`, commit and push:
   `gh run watch --exit-status` fails, `gh run view --log-failed` shows Hadolint's DL3025.
   Then `patch web/Dockerfile fixes/json-cmd.patch`, commit, push, and watch it pass.
   (`docker run --rm -i hadolint/hadolint:v2.15.1 < web/Dockerfile` runs the same check
   on your own computer.)
9. `cp fixes/scan.yml .github/workflows/scan.yml`, commit and push; then
   `patch .github/workflows/scan.yml fixes/upload-sarif.patch`, commit, push, and
   `gh workflow run scan.yml`, then `gh run watch --exit-status`. Grype's findings appear
   under code scanning.
10. `cp fixes/dependency-review.yml .github/workflows/dependency-review.yml`, commit and push.
11. Settings, Rules, Rulesets: a branch ruleset on the default branch that requires a pull
    request and the `tests`, `hadolint` and `dependency-review` checks (open a pull request
    first, so dependency review has run once).
12. On a branch, `cp fixes/dependabot-grouped.yml .github/dependabot.yml`, commit, push,
    `gh pr create --fill`, `gh pr checks --watch`, `gh pr merge --squash --delete-branch`.

`LESSONS.md` lists every command the videos type, in order.
