# KaamMitra — Codex Evidence Pack

**Project owner:** Shivam Kumar Gupta<br>
**Repository requested:** <https://github.com/Shivam-01-hub/KaamMitra><br>
**Evidence prepared:** 2026-12-17 (Asia/Calcutta)<br>
**Evidence basis:** This conversation, command output captured in this conversation, and the project files present in the workspace. Stage boundaries below are an evidence-oriented reconstruction of the conversation, not timestamps for separate Codex runs.

## Executive summary

KaamMitra began as an empty Git repository and was developed into a React/Vite frontend connected to a Django REST Framework API backed by SQLite. The implemented demonstration flow supports customer and contractor accounts, local project discovery, job posting, quotations, hiring, status changes, and reviews.

Dependencies were installed, migrations applied, six backend tests passed, and the Vite production build completed. The frontend was also opened in a browser and observed loading jobs from the live API. A localhost connection-refused report was resolved by restarting both development servers. The project was committed locally and pushed without force to the requested GitHub repository. Git reported creation of `origin/master`, and a later push advanced it. A post-push `ls-remote` retry returned the same `master` commit as local HEAD. One earlier read-back intermittently failed DNS. No GitHub authentication error was reported.

## Lifecycle evidence

### 1. Understand

**Objective**<br>
Turn the product idea and startup requirements into an implementable India-focused marketplace.

**Codex tasks performed**

- Inspected the existing repository before implementation. It contained Git metadata and no application source.
- Recorded the requested customer and contractor roles, marketplace flow, React/Vite frontend, Django REST API, SQLite development database, INR amounts, Indian cities, and responsive SaaS design direction.
- Preserved a clear distinction between implemented functionality and AI or production features that were not present.

**Prompt used (user prompt excerpt)**

> “Build a professional, startup-ready web application called KaamMitra” with React/Vite, Django REST Framework and SQLite; “Build real working functionality”; “Start building KaamMitra now.”

**Actual changes / files**<br>
No source changes belong solely to this stage. The initial repository inspection and project brief were conversation evidence.

**Commands / results**

- `Get-ChildItem -Force` and `rg --files` — repository was empty except for `.git` metadata.
- `git status --short --branch` — `No commits yet on master`.

**Evidence references:** conversation prompt and initial repository inspection output.

### 2. Plan

**Objective**<br>
Deliver a manageable first release that demonstrates the marketplace loop end to end.

**Codex tasks performed**

- Proposed phases: backend models, API and authentication; frontend experience and API wiring; then documentation and focused verification.
- Chose to begin with accounts, location-based project discovery, quotations, hiring and status updates, so the product would be usable beyond a static landing page.

**Prompt used (user prompt excerpt)**

> “First inspect the repository. Then create a development plan. Start by implementing the frontend, backend, database models and authentication. Work in manageable phases.”

**Actual changes / files**<br>
No separate planning document or issue tracker was created. The plan was stated in the conversation before implementation.

**Commands / results**<br>
Repository inspection commands are listed in Stage 1. No plan-specific test was run.

**Evidence references:** initial plan commentary in the conversation.

### 3. Build

**Objective**<br>
Implement the core marketplace on the requested stack without rebuilding an existing app (the starting repository had no app files).

**Codex tasks performed**

- Created the Django configuration, custom user and marketplace models, REST serializers and endpoints, admin integration, initial migrations and a repeatable demo-data command.
- Created the React/Vite application, responsive landing page, project discovery and filters, account dialogs, customer dashboard, project posting, quotation and hiring UI, and API client.
- Connected the frontend to the Django API and added CORS settings for both common local frontend hostnames.
- Fixed category deep links and connected the maximum-budget filter to the API.
- Added `.env` loading and examples, a root `.gitignore`, and the npm lockfile.
- Removed the seeded accounts' fixed demo password; the local seed command now generates a temporary random password at runtime.

**Prompts used (user prompt excerpts)**

> “Do not create only a static landing page.”<br>
> “Create REST APIs with Django.”<br>
> “Use environment variables for secrets.”<br>
> “Add sample data for demonstration.”

**Actual changes / files**

- Frontend: `src/App.jsx`, `src/api.js`, `src/main.jsx`, `src/styles.css`, `index.html`, `vite.config.js`, `package.json`, `package-lock.json`.
- Backend: `backend/config/settings.py`, `backend/config/urls.py`, `backend/config/wsgi.py`, `backend/manage.py`, `backend/requirements.txt`.
- Marketplace: `backend/marketplace/models.py`, `serializers.py`, `views.py`, `urls.py`, `admin.py`, `tests.py`, migrations, and `management/commands/seed_demo.py`.
- Project setup: `README.md`, `.gitignore`, `.env.example`, `backend/.env.example`.

**Commands executed**

- `python -m pip install -r requirements.txt`
- `npm install`
- `python manage.py makemigrations marketplace` (generated the user-manager migration)
- `python manage.py migrate`
- `python manage.py seed_demo`
- `npm run dev -- --host localhost`
- `python -u manage.py runserver 127.0.0.1:8000 --noreload` (in the managed Windows terminal, with `ANSICON=1` set for Django terminal color detection)

**Evidence references:** workspace source files listed above; install and server startup output in this conversation.

### 4. Test

**Objective**<br>
Verify database setup, core API behavior, frontend build, and the live browser-to-API connection.

**Codex tasks performed**

- Added backend API tests for customer registration/login, contractor registration/login and profile creation, customer job posting, contractor quotation submission, customer hiring, status transitions, completed-job review, role enforcement, and protecting quotations from public job-feed responses.
- Ran Django configuration and migration consistency checks.
- Built the frontend for production.
- Started both local servers and verified the browser displayed live project results from Django.

**Prompt used (user prompt excerpts)**

> “Run Django migrations.”<br>
> “Run backend tests.”<br>
> “Run npm build.”<br>
> “Verify frontend and backend integration.”<br>
> “Test customer registration and login. Test contractor registration and login. Test job posting and quotation submission. Test the contractor hiring workflow.”

**Commands and observed results**

| Command | Observed result |
| --- | --- |
| `python manage.py check` | `System check identified no issues (0 silenced).` |
| `python manage.py migrate` | Applied marketplace migrations `0001_initial` and `0002_alter_user_managers`, plus Django migrations. |
| `python manage.py showmigrations marketplace` | Both marketplace migrations marked `[X]`. |
| `python manage.py makemigrations --check --dry-run` | `No changes detected`. |
| `python manage.py test` | `Ran 6 tests ... OK`; Django system check clean. |
| `npm install` | Added 85 packages; audit output reported `0 vulnerabilities`. |
| `npm run build` | Vite transformed 1,590 modules and completed the production build successfully. |
| Browser: `http://localhost:5173/` | Homepage rendered live projects from the Django API; browser console error list was empty. |

The six Django tests are automated API tests. The browser check verified live API-backed project loading, search, category and budget filtering, clearing filters, project details, and account dialogs. It did not submit sign-up forms through the browser; account and hiring transactions were exercised by the Django API test client.

**Evidence references:** `backend/marketplace/tests.py`; `package-lock.json`; `npm run build` and Django test command output in this conversation; browser DOM snapshots and console check in this conversation. No screenshot or log file was saved separately.

### 5. Review

**Objective**<br>
Inspect real failures and correct configuration and behavior issues before reporting completion.

**Bugs discovered and fixed**

1. **Custom-user manager migration missing:** Django’s migration check detected a manager-state change. Added `backend/marketplace/migrations/0002_alter_user_managers.py`; the migration was applied and consistency check then passed.
2. **CORS blocked one local hostname:** API calls from `127.0.0.1:5173` were rejected because only `localhost:5173` was allowed. Added both development origins in Django settings and `backend/.env.example`; browser then showed `Live projects in your area`.
3. **Search filter wiring gaps:** category deep links were not initialized from the URL, and maximum budget had no API value. Connected both and verified category and budget result counts in the browser.
4. **Django `.env` example was not being loaded:** added `load_dotenv(BASE_DIR / ".env")` to `backend/config/settings.py`.
5. **Connection refused:** both development server processes had been stopped after an earlier verification. Restarting them restored the site at `localhost:5173`.
6. **Managed Windows terminal color check:** Django’s interactive startup tried to read a registry key and hit `WinError 5`. The server started successfully with ANSI support enabled in the command environment; this is a terminal-environment issue, not a code test failure.
7. **Git hygiene:** expanded `.gitignore` to exclude environment files (while allowing example files), credentials/certificates, virtual environments, Node modules, build output, Python caches, and local databases.

**Review process / files**<br>
Targeted source and runtime inspection occurred during testing. No separate formal code-review report, PR review, or security audit was created.

**Evidence references:** migration check output; Django startup/test output; browser check; `.gitignore`, `backend/config/settings.py`, `backend/.env.example`, and `src/App.jsx`.

### 6. Document

**Objective**<br>
Make the local development setup, API, demo accounts, tests and limitations understandable to another developer.

**Codex tasks performed**

- Wrote setup and API instructions in `README.md`.
- Added environment examples and ignore rules.
- This evidence pack records the lifecycle and evidence limitations.
- Added project-specific contributor instructions in `AGENTS.md`.

**Prompt used**

> “Add README with installation instructions.”<br>
> “Also create or update AGENTS.md with project-specific development instructions.”

**Commands / test results**<br>
Documentation was inspected as workspace files. No documentation-specific test was run.

**Evidence references:** `README.md`, `.env.example`, `backend/.env.example`, `.gitignore`, `AGENTS.md`, and this file.

### 7. Ship

**Objective**<br>
Prepare the source for the requested GitHub repository and verify the delivery state honestly.

**Codex tasks performed**

- Inspected the Git branch and working tree.
- Checked Git author configuration; it was set to `Shivam Kumar Gupta` and `shivam89607512@gmail.com`.
- The initial remote check returned no configured remotes; then configured `origin` as the user-provided GitHub URL.
- Updated ignore rules and checked that `node_modules`, `dist`, the SQLite database, `.env`, and `.venv` are ignored.
- Attempted to inspect the requested GitHub refs with `git ls-remote`.
- Staged the source files and evidence documents, reviewed the staged path list and ran `git diff --cached --check`.
- Created local root commit `eb00c11` (`Build KaamMitra MVP and add evidence pack`).
- Pushed `master` using `git push --set-upstream origin master`; Git returned `* [new branch] master -> master` and confirmed upstream tracking.
- Tried a post-push `git ls-remote origin refs/heads/master`; this later read-back failed because DNS could not resolve `github.com`.
- After a subsequent documentation update was pushed, retried the remote read-back successfully; the returned `master` hash matched local HEAD.

**Prompt used (user prompt excerpts)**

> “Commit all project source files.”<br>
> “Push the changes to my GitHub repository.”<br>
> “Do not force push.”<br>
> “Ensure GitHub does not contain passwords, API keys or sensitive data.”

**Actual delivery state**

- Branch: `master`.
- Local branch: `master`; the remote read-back matched local `HEAD` at `c91c624` during the verification check.
- Configured remote: `origin https://github.com/Shivam-01-hub/KaamMitra.git`.
- Push results: the initial push created `master`; a later non-force push advanced it to `c91c624`.
- Follow-up read-back: `git ls-remote origin refs/heads/master` returned `c91c624b4d9805b31e0e2a66533c4abc506191c2`, matching local HEAD.
- No authentication error was returned.
- The evidence pack and `AGENTS.md` are included in the verified remote `master` branch.

**Secret-safety evidence**

- `.gitignore` excludes `.env*`, `*.pem`, `*.key`, virtual environments, `node_modules/`, `dist/`, Python caches, and `*.sqlite3`, `*.sqlite3-journal`, and `*.db`; `.env.example` files are allowed.
- The committed environment examples contain placeholders, not usable credentials.
- The project settings still include a development-only fallback secret string. Set `DJANGO_SECRET_KEY` to a unique secret through an ignored `.env` file for local use and never use the fallback or demo credentials in production.
- The demo-data command generates and prints a temporary random shared password only when run; no fixed demo password is committed in source. Test passwords are generated at runtime in the isolated test database.
- Git's push responses and matching `ls-remote` read-back confirmed the remote `master` branch. One earlier verification attempt was blocked by an intermittent DNS failure.
- The staged-file review found no matching AWS access-key, private-key, or high-entropy `sk-...` patterns. Fixed demo and test password literals were replaced with runtime-generated temporary values. This was a targeted pattern scan, not a full security audit.

**Evidence references:** `git status --short --branch`, `git remote -v`, `git config --get user.name`, `git config --get user.email`, `git check-ignore -v ...`, and `git ls-remote ...` output in this conversation.

### 8. Automate

**Objective**<br>
Identify repeatable local workflows and distinguish them from automation that has not been built.

**Codex tasks performed**

- Added `seed_demo` as a repeatable Django management command.
- Added npm scripts for development, production build and preview.
- Added a Django API test suite and documented its command.
- Added reusable migrations and project ignore rules.

**Prompts used (user prompt excerpts)**

> “Add sample data for demonstration.”<br>
> “Add tests for important features.”

**Commands**

- `python manage.py seed_demo`
- `python manage.py test`
- `npm run dev`, `npm run build`, and `npm run preview`

**Automation not present**

- No GitHub Actions workflow, CI pipeline, deployment automation, scheduled job, or automated release was created or observed.
- No GitHub Actions workflow or other remote automation exists in the project, so the successful push did not trigger CI or deployment.

**Evidence references:** `backend/marketplace/management/commands/seed_demo.py`, `backend/marketplace/tests.py`, and `package.json`.

## Codex and session metadata

| Item | Evidence-backed value |
| --- | --- |
| Project owner | Shivam Kumar Gupta (provided by user) |
| Codex model | GPT-6, as identified in the session instructions; exact runtime model metadata is not available. |
| Reasoning effort setting | Not available. |
| Token usage | Not available. |
| Date | 2026-12-17, provided by the workspace environment. |
| Time zone | Asia/Calcutta, provided by the workspace environment. |
| Per-task timestamps | Not available. Django development-server output included local timestamps 14:14:26 and 14:30:03 on 2026-12-17; these are server startup times, not timestamps for each lifecycle stage. |
| Git commit references | `eb00c11` (source and first evidence pack), `84ac2b7` (delivery status), `877fb7d` (runtime-generated test credentials), `a0b3f4e` (evidence commit references), and `c91c624` (remote read-back matched local HEAD at the verification check). |
| Screenshots | Not available as saved files. Browser UI was observed through live accessibility/DOM snapshots. |
| Persisted test/build log files | Not available. Command output was captured in this conversation. |
| Authentication errors | None reported by the successful push command. |

## Features not yet implemented and known limitations

- The job-description helper is a local writing template, not an AI-model integration.
- AI contractor recommendations, AI budget estimates, and AI contract drafting are not implemented.
- Messaging, payments/escrow, document signing, dispute handling, identity-verification workflows, and production deployment are not implemented.
- Reviews can be submitted after completion through the API; a complete customer-facing review flow and profile-rating aggregation are not established by the current evidence.
- The admin experience is Django admin, not a separate polished React admin dashboard.
- Development authentication uses DRF tokens; a production-grade session, refresh-token, and abuse-protection design is not evidenced.
- SQLite and the Vite/Django development servers are for local development, not production hosting.
- Seeded accounts use a temporary shared password printed by the local seed command. Do not use those accounts or their temporary password in production.

## Downloading for submission

In Codex, open this workspace file and use the file’s download/save control:

- `CODEX_EVIDENCE_PACK.md` — the evidence pack.
- `AGENTS.md` — project-specific development instructions.

If the interface does not show a download control, open the workspace folder in File Explorer and copy `CODEX_EVIDENCE_PACK.md` to the submission location. The file is at the repository root next to `README.md`.
