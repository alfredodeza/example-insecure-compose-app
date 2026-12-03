# The commands from each lesson

Every command typed in the lesson videos, in order. Run them from the root of
this repository, after the setup in README.md.

## 2.1.2 Starting and verifying a practice Compose app

```bash
ls
cat compose.yaml
docker compose up -d
curl 127.0.0.1:8305/health
curl "127.0.0.1:8305/?q=the"
```

## 2.1.3 Pushing a project to a public repository

```bash
git init -q -b main
git add .
git commit -m "First version of the shelf app"
gh repo view alfredodeza/example-insecure-compose-app
git remote add origin git@github.com:alfredodeza/example-insecure-compose-app.git
git push -u origin main
```

## 2.2.2 Pushing a practice token and seeing it blocked

```bash
echo "SLACK_WEBHOOK_URL=https://hooks.slack.com/services/T…/B…/…" > api/notify.env
git add api/notify.env
git commit -m "Add the API's notification settings"
git push
git reset HEAD~1
git status --short
```

## 2.2.4 Adding a security policy to a repository

```bash
cp fixes/SECURITY.md SECURITY.md
cat SECURITY.md
git add SECURITY.md
git commit -m "Add a security policy"
git push
```

## 2.3.2 Fixing and verifying a code scanning alert

```bash
uv run --directory api pytest -q
cat fixes/parameterized-query.patch
patch api/app.py fixes/parameterized-query.patch
uv run --directory api pytest -q
git commit -am "Pass the search words to the database separately"
git push
```

## 2.4.2 Configuring Dependabot for Docker and Python

```bash
mkdir .github
cp fixes/dependabot.yml .github/dependabot.yml
cat .github/dependabot.yml
git add .github/dependabot.yml
git commit -m "Check for newer base images and packages"
git push
```

## 3.1.3 Writing a pinned, least-privilege workflow

```bash
mkdir .github/workflows
cp fixes/checks.yml .github/workflows/checks.yml
head -11 .github/workflows/checks.yml
grep uses .github/workflows/checks.yml
uvx zizmor@1.33.1 --offline .github/workflows/
git add .github/workflows/checks.yml
git commit -m "Run the tests on every push"
git push
gh run watch --exit-status
```

## 3.1.4 Linting Dockerfiles on every push

```bash
cat fixes/hadolint-job.patch
patch .github/workflows/checks.yml fixes/hadolint-job.patch
git commit -am "Lint both Dockerfiles on every push"
git push
gh run watch --exit-status
gh run view --log-failed
patch web/Dockerfile fixes/json-cmd.patch
git commit -am "Start the website with CMD in JSON form"
git push
gh run watch --exit-status
```

## 3.2.2 Building and scanning images on a schedule

```bash
cp fixes/scan.yml .github/workflows/scan.yml
head -11 .github/workflows/scan.yml
grep -A4 anchore .github/workflows/scan.yml
uvx zizmor@1.33.1 --offline .github/workflows/
git add .github/workflows/scan.yml
git commit -m "Scan both images every day"
git push
```

## 3.2.3 Sending scan results to code scanning

```bash
cat fixes/upload-sarif.patch
patch .github/workflows/scan.yml fixes/upload-sarif.patch
uvx zizmor@1.33.1 --offline .github/workflows/
git commit -am "Send the image scans to code scanning"
git push
gh workflow run scan.yml
gh run watch --exit-status
```

## 3.3.2 Adding dependency review to pull requests

```bash
cp fixes/dependency-review.yml .github/workflows/dependency-review.yml
cat .github/workflows/dependency-review.yml
uvx zizmor@1.33.1 --offline .github/workflows/dependency-review.yml
git add .github/workflows/dependency-review.yml
git commit -m "Review the dependencies of every pull request"
git push
```

## 3.4.1 Grouping Dependabot's version updates

```bash
git switch -c group-updates
cp fixes/dependabot-grouped.yml .github/dependabot.yml
grep -n -A2 groups .github/dependabot.yml
git commit -am "Group Dependabot's version updates"
git push -u origin group-updates
gh pr create --fill
gh pr checks --watch
gh pr merge --squash --delete-branch
```
