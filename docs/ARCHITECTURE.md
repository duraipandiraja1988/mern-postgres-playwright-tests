# Architecture — 3-Repo MERN + Postgres + Playwright System

## Why 3 repositories?

| Repo | Contents | Deploys to |
|---|---|---|
| `mern-postgres-frontend` | React + Vite Task Manager UI | SQA, then UAT (static hosting) |
| `mern-postgres-backend` | Express + PostgreSQL API, JWT auth | SQA, then UAT (Node hosting + Postgres) |
| `mern-postgres-playwright-tests` | Playwright Python, Pytest, Cucumber/Behave, Extent Report | Runs against SQA/UAT, deploys nowhere |

Separate repos = separate pipelines: a frontend-only change does not
redeploy the backend, and the test suite is versioned independently and
triggered by both app repos after each deployment.

## Environments: SQA vs UAT

- **SQA** — QA environment. Every merge to `main` auto-deploys here.
  **Smoke tests** (critical paths: login, add task, API health) run
  immediately after deployment. Fast feedback for developers + QA.
- **UAT** — User Acceptance Testing. Deployment needs **manual approval**
  (GitHub Environment protection) and only happens after SQA + smoke.
  **Full regression suite** runs after UAT deployment.
- Each environment has its own frontend URL, API URL, PostgreSQL
  database and JWT secret. Nothing is shared between SQA and UAT.
- **Nightly**: regression suite runs against SQA on a schedule to catch
  environment/data drift.

## Pipeline flow

```
Developer pushes / merges PR to main
        |
        v
+-------------------+        +-------------------+
|  Frontend repo    |        |  Backend repo     |
|  build (CI)       |        |  CI + Postgres    |
|        |          |        |  service + health |
|  deploy SQA       |        |        |          |
|        |          |        |  deploy SQA       |
+--------|----------+        +--------|----------+
         |  repository_dispatch: run-smoke (environment=sqa)
         +--------------------+--------------------+
                              v
                  +---------------------------+
                  | Playwright tests repo     |
                  | pytest -m smoke (SQA)     |
                  | + behave --tags=@smoke    |
                  | Extent Report artifact    |
                  +---------------------------+
                              |  smoke passed
                              v
                  Manual approval (UAT environment)
                              |
                              v
                  Deploy frontend + backend to UAT
                              |
                              |  repository_dispatch: run-regression (environment=uat)
                              v
                  +---------------------------+
                  | Playwright tests repo     |
                  | pytest -m regression (UAT)|
                  | Extent Report artifact    |
                  +---------------------------+
```

## Required GitHub configuration

Set in **each** repo (Settings -> Secrets and variables -> Actions),
or once at organisation level:

### Variables (not secret)
| Name | Example |
|---|---|
| `SQA_BASE_URL` | `https://app-sqa.example.com` |
| `UAT_BASE_URL` | `https://app-uat.example.com` |
| `SQA_API_URL` | `https://api-sqa.example.com` |
| `UAT_API_URL` | `https://api-uat.example.com` |

### Secrets
| Name | Where | Purpose |
|---|---|---|
| `PLAYWRIGHT_REPO_TOKEN` | frontend + backend repos | Fine-grained PAT with access to the playwright-tests repo, used to send `repository_dispatch` events |
| `DATABASE_URL`, `JWT_SECRET` | backend repo, per Environment (SQA/UAT) | Environment-specific DB + auth secret (also set on hosting platform) |
| Hosting tokens (e.g. `VERCEL_TOKEN`) | frontend/backend as needed | Real deploy commands replacing the placeholders |

## One-time setup steps

1. Create the 3 GitHub repositories and push each project folder.
2. In frontend + backend repos: Settings -> Environments -> create
   `SQA` and `UAT`. On `UAT`, enable **Required reviewers** (manual
   approval before UAT deployment).
3. Add the variables and secrets listed above.
4. Create a fine-grained Personal Access Token with access to
   `mern-postgres-playwright-tests` (Contents: read/write is enough for
   dispatch) and save it as `PLAYWRIGHT_REPO_TOKEN` in the frontend and
   backend repos.
5. Provision SQA and UAT PostgreSQL databases, apply
   `backend/db/schema.sql` to each, and register the demo user
   (`demo@example.com` / `Demo@123`) in each environment.
6. Replace the marked DEPLOY PLACEHOLDER echo steps with your real
   hosting deploy commands (Vercel/Netlify for frontend,
   Render/Railway/etc. for backend).
7. Protect `main` in all repos: require PR + passing CI before merge.

## Test strategy summary

| Suite | Marker | When | Environment |
|---|---|---|---|
| Smoke | `pytest -m smoke`, `behave --tags=@smoke` | After every SQA deploy | SQA |
| Regression | `pytest -m regression` | After UAT deploy + nightly | UAT / SQA |
| API | `pytest -m api` (also in smoke/regression) | With the suites above | SQA / UAT |
