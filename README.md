# DeskGuide

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="app/static/brand/deskguide-reverse.svg">
  <img alt="DeskGuide Open Guide logo" src="app/static/brand/deskguide.svg" width="268">
</picture>

DeskGuide is Team 4’s CMSC 495 capstone project: a browser application for customer-support questions using fictional workplace documents and links to supporting sources.

**Unit 8 grader guide.** Start with [Run locally](#run-locally) using the [tested Open Guide release `27d30f7`](https://github.com/vlad8110/deskguide/tree/27d30f77b7f6045829120e3c233806585fdb65dd). The support workflow and automated checks use fictional local accounts and run without a Cohere key. For live question answering in your local copy, follow [Run the AI demo](#run-the-ai-demo) with an authorized Cohere key. [Passing GitHub Actions checks](https://github.com/vlad8110/deskguide/actions/runs/47125989405) · [Matching manual Render deployment](https://dashboard.render.com/web/srv-dbplie0u01pc73dnfrt0/deploys/dep-dc8oi1c0916s738t084g) · [Hosted app](https://deskguide.onrender.com/)

The application includes the customer question and support screens, [inquiry coordination](docs/inquiry-coordinator.md), [support persistence](docs/support-backend.md), the [agent workflow](docs/agent-support.md), version-pinned citations, and customer feedback submission. The feedback review queue remains future work. For an existing database, see [Database upgrades](docs/foundation.md#database-upgrades) before running `migrate-db`. Gunicorn is configured to purge expired inquiry metadata and linked feedback at startup and daily. For manual cleanup, run `cleanup-inquiries`.

For screen-by-screen guidance, see the [customer and agent user manual](docs/user-manual.md). See the [inquiry API](docs/inquiry-coordinator.md), [support API](docs/support-backend.md), and [agent API](docs/agent-support.md) for request and response contracts.

The Unit 8 test evidence includes [Python backend coverage on `d35e227`](docs/unit-8/python-coverage.md) and the [historical local benchmark on `c34f414` with a simulated provider](docs/unit-8/historical-local-benchmark.md).

## Team

| Member | Role | Responsibility |
| --- | --- | --- |
| Vladimyr Merci | Lead Architect | System diagrams and architecture coordination |
| Hanlin Wang | Interface Designer | API specifications and component interfaces |
| Collins Amponsah | Integration Lead | AI flow and integration strategy |
| David Warren | Solutions Engineer | Testing, security validation, and integration troubleshooting |

## Release scope

- Questions answered from retrieved fictional document passages with source links.
- An explicit insufficient-evidence response and saved support-request fallback.
- Separate customer, agent and document-administrator permissions enforced by the server.
- Feedback, answer-support tests, access checks, and API failure handling.

Real company integrations, password resets, autonomous actions, and custom model training are outside the prototype scope.

## Tools

Python, Flask, HTML, CSS, JavaScript, and SQLite. The application retrieves passages from three pinned fictional guides and uses Cohere for supported questions when configured.

## Design baseline

The [Unit 3 design hub](docs/unit-3/README.md) links to the combined architecture review. Application integration uses the [Unit 3 interface contracts](docs/unit-3/interface-contracts.md). Vlad coordinates implementation through the [module handoff](docs/unit-5/module-handoff.md), with completed work recorded in [contributions](contributions.md).

Vlad's [architecture first draft](docs/unit-3/architecture-first-draft/README.md) is available for team review, with the editable Google Doc, shared draw.io diagram, PNG preview and Markdown copies. PDFs are reserved for final submission.

## Start here

1. Read [the collaboration guide](CONTRIBUTING.md).
2. Review [requirements](docs/requirements.md), [the weekly plan](docs/weekly-plan.md), and [free resource options](docs/resources.md).
3. Use Issues to agree on work and acceptance criteria. Vlad coordinates tasks; technical roles remain in place throughout the course.
4. Implement small changes on branches and open pull requests for peer review.

The [foundation guide](docs/foundation.md) covers the schema, accounts, and session API. The two requirements files pin runtime and development dependencies. Before a pull request, run the [offline checks](#6-run-the-offline-checks) below. The [GitHub Actions workflow](.github/workflows/checks.yml) runs the same checks and reports CI separately from the manual Render deployment.

## Run locally

These steps start a new DeskGuide instance with its own Python environment, `.env`, SQLite database, and fictional accounts. Run the commands from the repository root unless a step says otherwise. If you use the hosted app, use demo credentials supplied separately by the team.

### 1. Install the prerequisites

- Install **Python 3.13**. The release was checked with **3.13.18**, as pinned in `.python-version`. Python includes SQLite support. [Python downloads](https://www.python.org/downloads/)
- Install **Git** to clone, or use the source ZIP in step 2. [Git downloads](https://git-scm.com/downloads)
- For the full offline test suite, install **Node.js 24** as used in CI and ensure `node` is on your PATH. The Python reply contract invokes Node. Node is optional for running the app. [Node.js downloads](https://nodejs.org/en/download/)

On Windows, use **PowerShell** for the Windows commands below. On macOS/Linux, use a terminal. Run one command at a time from the project folder.

### 2. Check out the tested Unit 8 release

From the parent folder where you want a new `deskguide` directory, run:

```sh
git clone --config core.autocrlf=false https://github.com/vlad8110/deskguide.git
cd deskguide
git checkout --detach 27d30f77b7f6045829120e3c233806585fdb65dd
git rev-parse HEAD
```

The last command should show the same full commit. The clone setting preserves the tracked line endings used by the citation manifest's file hashes, including on Windows. If you prefer a download, extract the [source ZIP for this commit](https://github.com/vlad8110/deskguide/archive/27d30f77b7f6045829120e3c233806585fdb65dd.zip) and run the remaining steps from the extracted folder.

### 3. Create your Python environment and local settings

Use the block for your operating system. These commands call the environment's Python directly, so activating the environment or changing PowerShell script permissions is unnecessary.

**macOS/Linux:**

```sh
python3.13 --version
python3.13 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
cp .env.example .env
```

**Windows PowerShell:**

```powershell
py -3.13 --version
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
Copy-Item .env.example .env
```

The version check should show Python 3.13.x. If `python3.13` or `py -3.13` is unavailable, finish installing Python 3.13 and reopen the terminal before continuing.

Copy `.env.example` only on first setup. If `.env` already exists, keep your settings and skip the copy command. For your local preview, open `.env` and uncomment or add:

```dotenv
DESKGUIDE_LOCAL_HTTP=1
```

This setting is for the loopback server in step 5. Leave the AI settings blank for the offline support workflow. Keep `.env`, `.venv`, and database files on your computer.

### 4. Initialize your database and create test accounts

**macOS/Linux:**

```sh
.venv/bin/python -m flask --app app init-db
.venv/bin/python -m flask --app app seed-demo
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\python.exe -m flask --app app init-db
.\.venv\Scripts\python.exe -m flask --app app seed-demo
```

At the hidden password prompt, choose a local demonstration password containing **12–128 characters**, then enter it again to confirm. No characters appear while typing. There is no built-in default password. The four accounts below use the password you choose on your computer:

| Username | Application role | Test purpose |
| --- | --- | --- |
| `customer-demo` | Customer | First fictional customer scope |
| `customer-two` | Customer | Separate customer scope for isolation checks |
| `agent-demo` | Agent | Support queue, claim, and resolution |
| `admin-demo` | Document administrator | Document-admin role testing, without support-content access |

The database is created at `instance/deskguide.sqlite3`. `init-db` can be rerun without dropping existing records. `seed-demo` only works when both the customer and user stores are empty; it refuses to overwrite existing accounts. On an existing setup, skip seeding and use your existing login or the management commands below.

**Optional: create a first-name customer login.** Replace `yourname` with your first name in both commands, including the customer ID. Keep the ID unique on your local database. Enter a 12–128-character password at the hidden prompt.

macOS/Linux:

```sh
.venv/bin/python -m flask --app app create-customer team-yourname --name "Fictional team test customer"
.venv/bin/python -m flask --app app create-user yourname --role customer --customer-id team-yourname
```

Windows PowerShell:

```powershell
.\.venv\Scripts\python.exe -m flask --app app create-customer team-yourname --name "Fictional team test customer"
.\.venv\Scripts\python.exe -m flask --app app create-user yourname --role customer --customer-id team-yourname
```

Use usernames of 3–64 letters, digits, dots, dashes or underscores, beginning with a letter or digit. Creating an account does not give it staff permissions. See the [foundation guide](docs/foundation.md#account-management) for controlled agent/admin provisioning, access changes and password changes.

### 5. Start DeskGuide and sign in

Run the appropriate command from the repository root:

**macOS/Linux:**

```sh
.venv/bin/python -m flask --app app --no-debug run --host 127.0.0.1 --port 5055 --no-reload
```

**Windows PowerShell:**

```powershell
.\.venv\Scripts\python.exe -m flask --app app --no-debug run --host 127.0.0.1 --port 5055 --no-reload
```

Leave that terminal running. Open [http://127.0.0.1:5055/](http://127.0.0.1:5055/) in a browser on the same computer and sign in with a seeded username or the account you created. Use your locally chosen password.

Open the [health check](http://127.0.0.1:5055/health) and look for `"status": "ok"`. After login, DeskGuide shows `Welcome, <username>` and the application role. To verify the workflow without a Cohere key:

1. Sign in as `customer-demo`. In **Contact support**, enter a fictional request such as “I need help installing a training printer.” Select **Review request**, check the consent box, and select **Send to support**. Confirm that the request appears under **Your support requests**.
2. Open an incognito or private browser window and sign in as `agent-demo` using the same local password. In **Support queue**, find the new request and select **Claim**.
3. Return to the customer's window. Under **Your support requests**, select **Refresh** and open the same reference. The request should show **An agent has picked this up**. The [user manual](docs/user-manual.md) covers the follow-up, reply, and resolution steps.

Press **Ctrl+C** in the server terminal to stop it. To return later, open the repository folder and rerun only the start command; keep your `.env` and existing database/accounts. The server uses `--no-reload`, so restart it after Python code changes. `127.0.0.1` refers to the computer opening the link; it is not a shared team website.

### 6. Run the offline checks

Use a second terminal at the repository root with Node on your PATH. An activated Python environment is optional.

**macOS/Linux:**

```sh
node --version
.venv/bin/python -m pip check
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
.venv/bin/python -m pytest -q
node --test "tests/*.test.cjs"
```

**Windows PowerShell:**

```powershell
node --version
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m pytest -q
node --test "tests/*.test.cjs"
```

The tests use fictional accounts, isolated temporary SQLite databases and a simulated provider. The tested revision passed **434 Python tests** and **177 Node tests**. The Python suite includes the local browser/backend reply contract.

### Troubleshooting

| Symptom | What to check |
| --- | --- |
| `127.0.0.1 refused to connect` | Start the Flask command and leave its terminal open. Check that the browser uses the same port. |
| Port 5055 is already in use | Change `--port 5055` to an available loopback port, such as `--port 5056`, and open the matching URL. |
| `No module named flask` or `pytest` | Install `requirements-dev.txt` using the `.venv` Python command for your operating system. Use that same interpreter to start/test. |
| Missing `app/` files or Flask cannot import `app` | Use the pinned release and run the commands from its folder containing `app/` and `requirements-dev.txt`. |
| Setup is incomplete or tables are missing | Use `init-db` for a new database; coordinate `migrate-db` and a verified backup for an existing older version. A newer database needs matching application code. |
| `Accounts already exist` during `seed-demo` | Skip seeding. Sign in with existing credentials or use `create-user`/`set-password`; retain the existing database. |
| Password rejected during account creation | Choose 12–128 characters and confirm the same value at the hidden prompt. |
| Login fails | Use an account created on this computer and its chosen password. Vlad's local accounts do not travel with the repository. |
| Login succeeds but the session is not retained | Confirm `.env` contains `DESKGUIDE_LOCAL_HTTP=1`, restart the server, and use its localhost/loopback URL. |
| Node is required for browser/backend contract checks | Install Node.js 24 or use your existing Node 24 installation, reopen the terminal, and run `node --version` before retrying. |
| The citation release fails hash verification | Use the pinned source ZIP or a fresh clone with `core.autocrlf=false` as shown in step 2. Preserve your existing checkout and database. |
| Too many sign-in attempts | Wait for the displayed retry interval before trying again. |

When reporting a setup problem, include your operating system, Python version, selected branch, command used and the error message. Omit passwords, `.env` contents and API keys. Use the [module handoff](docs/unit-5/module-handoff.md) for your assigned implementation and completion checks.

Setup references: [GitHub cloning](https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository), [Python virtual environments](https://docs.python.org/3.13/library/venv.html), [Flask installation](https://flask.palletsprojects.com/en/stable/installation/).

## Run the AI demo

Start from a fresh local demo database with the fictional accounts from step 4. Follow the [release checklist](sample_documents/corpus_v1/UNIT5-RELEASE-CHECKLIST.md) if using an existing database. It describes the exact guide versions and how to audit existing grants before import.

Import the pinned release using the virtual environment’s Python. This grants the customer role access to DOC-001 v1, DOC-002 v1, and DOC-003 v3.

```sh
.venv/bin/python -m flask --app app import-citation-release sample_documents/corpus_v1/release.json --grant-customer DOC-001 --grant-customer DOC-002 --grant-customer DOC-003
```

On Windows, use `.\.venv\Scripts\python.exe` in place of `.venv/bin/python`. Set these entries in the ignored local `.env`:

```dotenv
DESKGUIDE_AI_PROVIDER=cohere
DESKGUIDE_CITATION_RELEASE=sample_documents/corpus_v1/release.json
COHERE_API_KEY=
```

Enter your authorized evaluation key on the last line in your local file. Keep it out of Git and browser settings. Restart Flask from the repository root and sign in as `customer-demo`. In **Ask a question**, submit:

- **How do I set up the Campus VPN profile?** The answer’s citation should open DOC-003, section s2, version 3.
- **Which printer driver should I install?** DeskGuide should offer a support request. The offline regression tests use a simulated provider and assert zero calls for this question.

[The recorded release decision](https://github.com/vlad8110/deskguide/issues/4#issuecomment-6961363565) lists the exact guide and manifest hashes.

## AI verification records

On December 3, 2026, a signed-in hosted check on `27d30f7` returned the Campus VPN answer and opened its citation, `DOC-003`, section `s2`, version `3`. The unsupported printer question offered support. The full customer-to-agent workflow was rehearsed locally on `d35e227` with a simulated provider. Provider transport counts come from the separate historical run below. [December 3 Render deployment](https://dashboard.render.com/web/srv-dbplie0u01pc73dnfrt0/deploys/dep-dc8oi1c0916s738t084g)

### Local Cohere acceptance record

For the Unit 5 alpha on November 17, 2026, between 4:21 and 4:24 p.m. Eastern, the team ran the cases below through a local Flask test client with fictional accounts and disposable SQLite. The combined PR #33 and #34 source tree matched [alpha revision `c34f414`](https://github.com/vlad8110/deskguide/tree/c34f414b2d235e32b50cdb094cd702fc7c1f8d6d). SQLite contained exactly the three pinned guide versions and three customer-role grants, with no individual grants. The live configuration used Cohere Chat v2, model `command-r7b-12-2024`, and a server-side evaluation key.

| Case | Observed result | Outgoing Cohere calls |
| --- | --- | ---: |
| Q08 Campus VPN profile | Answer returned. Opening the citation for DOC-003, section s2, version 3 returned HTTP 200. | 1 successful |
| Q18 Printer driver | DeskGuide offered a support request. | 0 |

The test counted calls at the provider transport. To repeat it, use the pinned revision and [AI demo setup](#run-the-ai-demo) with disposable data, submit the two cases, and record provider transport counts for each. [The GitHub project checks](https://github.com/vlad8110/deskguide/actions/runs/44179913048) ran offline. The [Cohere regression tests](tests/test_cohere_services.py) use a simulated provider. The live results above apply to the local run. Render deployment and health were verified separately.

## Where work belongs

| Location | Contents |
| --- | --- |
| GitHub | Code, tests, interface definitions, diagrams, technical notes, and tasks |
| Google Docs and Drive | Editable Unit 3 Google Doc/draw.io review sources, submission exports and course artifacts kept outside the public repository |
| Email | Optional notification only; decisions and coordination are recorded in GitHub |

## Folder layout

```text
app/                Flask application, schema, access controls and local sign-in
tests/              Automated foundation and authorization tests
docs/               Requirements and planning
sample_documents/   Fictional source material only
.github/            Project-check workflow, issue and pull request templates
```

Keep API keys, `.env` files, real workplace records, personal information, and live databases out of Git. Use `.env.example` only for placeholders.

Work from a local clone using GitHub Desktop or your editor. Review local changes before committing and pushing; see the [collaboration guide](CONTRIBUTING.md). Shared Google Doc and diagram edits must be reconciled explicitly before updating their repository snapshots.

## Backlog and implementation tracking

Use the [backlog hub](docs/backlog/README.md), [refined four-week sprint](docs/backlog/refined-four-week-sprint-backlog.md) and [implementation map](docs/backlog/implementation-map.md) to connect the original/refined tasks to current work. The [module handoff](docs/unit-5/module-handoff.md) identifies the next implementation deliverables and owners.
