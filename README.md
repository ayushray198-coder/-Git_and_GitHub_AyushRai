# Git and GitHub DevOps Assignment

**Developer:** Ayush Rai  
**Course:** DevOps – Tutedude

## Project Overview

A Flask assignment project used to practise Git and GitHub workflows. It serves assignment data as JSON and provides a To-Do form whose backend stores item names and descriptions in MongoDB Atlas. Item ID, Item UUID, and Item Hash were added as separate frontend commits for the Git history exercise; the backend does not store those fields.

## Technologies Used

Git, GitHub, SSH, Ubuntu (WSL), Python, Flask, MongoDB Atlas, PyMongo, and python-dotenv.

## Project Folder Structure

```text
.
├── app.py                 # Flask routes and MongoDB insert handler
├── data.json              # Assignment details for /api
├── requirements.txt       # Python dependencies
├── templates/
│   ├── index.html         # Home page
│   └── todo.html          # To-Do form
├── screenshots/           # Selected assignment evidence
├── .env                   # Local configuration; do not commit
└── .gitignore
```

## Installation and Setup

Run from Ubuntu on WSL, with Python 3 installed:

```bash
git clone git@github.com:ayushray198-coder/-Git_and_GitHub_AyushRai.git
cd ./-Git_and_GitHub_AyushRai
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Configure the environment variables below, then start the development server:

```bash
python app.py
```

Open `http://127.0.0.1:5000/`. The Flask development server is intended for local assignment use.

## Environment Variable Configuration

Create a local `.env` file in the project root and set the MongoDB Atlas connection string:

```dotenv
MONGO_URI=mongodb+srv://<username>:<password>@<cluster-host>/<database>?retryWrites=true&w=majority
```

Keep the real URI private. The app currently selects the `devops_assignment` database and `todo_items` collection in `app.py`; it reads `MONGO_URI` from the environment. A `DB_NAME` value may exist in a local `.env`, but the current code does not use it.

## API Endpoints

| Method | Route | Purpose | Success response |
|---|---|---|---|
| GET | `/` | Render the home page | `200 OK` |
| GET | `/api` | Return the contents of `data.json` as JSON | `200 OK` |
| GET | `/todo` | Render the To-Do form | `200 OK` |
| POST | `/submittodoitem` | Accept form fields `itemName` and `itemDescription`, then insert them into MongoDB Atlas | `201 Created` |

The POST endpoint returns `400` if either stored field is missing. Example request:

```bash
curl -i -X POST http://localhost:5000/submittodoitem \
  -d "itemName=Learn Git" \
  -d "itemDescription=Complete DevOps Assignment"
```

## Git and GitHub Workflow

The screenshots below document the completed tasks. Commands shown here describe the historical assignment workflow; they are not being run as part of this README update.

### Task 1: Repository setup and first branch

An Ed25519 SSH key was generated, its public key was registered with GitHub, and `ssh -T git@github.com` verified authentication. The repository was cloned over SSH, then local identity was configured inside the repository:

```bash
ssh-keygen -t ed25519 -C "<github-email>"
ssh -T git@github.com
git clone git@github.com:ayushray198-coder/-Git_and_GitHub_AyushRai.git
git config --local user.name "ayushray198-coder"
git config --local user.email "<github-email>"
git switch -c ayushray198-coder
```

A Flask application with `/` and `/api` routes was created on the branch, committed, merged into `main`, and pushed to GitHub.

### Task 2: JSON update and merge conflict

The `ayushray198-coder_new` branch changed `data.json`. A conflicting status update on `main` produced a merge conflict. The incoming branch version was selected, staged, committed, and pushed:

```bash
git switch -c ayushray198-coder_new
git switch main
git merge ayushray198-coder_new
git checkout --theirs data.json
git add data.json
git commit -m "fix: resolve JSON merge conflict by accepting incoming changes"
git push origin main
```

### Task 3: Parallel feature development

`master_1` added the To-Do frontend while `master_2` added the `/submittodoitem` POST handler and MongoDB Atlas integration. The endpoint was checked with `curl` and returned `HTTP/1.1 201 CREATED`; MongoDB showed a document with `itemName` and `itemDescription`. Both branches were merged into `main`, followed by application testing.

```bash
git switch main
git switch -c master_1
git switch main
git switch -c master_2
# Develop and commit each feature on its own branch
git switch main
git merge --no-ff master_1
git merge --no-ff master_2
```

### Task 4: Sequential commits, soft reset, and rebase

The Item ID, Item UUID, and Item Hash form fields were added in three separate commits. After merging the enhanced form, `backup-before-reset` preserved that state. A soft reset to `14a4885` and a follow-up commit restored `main` to the Item ID-only form while retaining backend integration. `master_1` was rebased onto `main` with its separate commits preserved, then pushed with `--force-with-lease`.

```bash
git commit -m "feat: add Item ID field"
git commit -m "feat: add Item UUID field"
git commit -m "feat: add Item Hash field"
git branch backup-before-reset
git reset --soft 14a4885
# Commit the restored Item ID-only form with backend integration
git rebase main master_1
git push --force-with-lease origin master_1
git fetch origin
git branch -vv
git log --oneline --graph --decorate --all
```

### Branch Summary

| Branch | Purpose and final state |
|---|---|
| `main` | Final reset state: backend integration remains and the form has the Item ID field only. |
| `ayushray198-coder` | First Flask and JSON API implementation; merged into `main`. |
| `ayushray198-coder_new` | `data.json` update used for the merge-conflict exercise; its incoming status was accepted on `main`. |
| `master_1` | Frontend branch rebased onto `main`; retains individual Item ID, Item UUID, and Item Hash commits. |
| `master_2` | MongoDB-backed To-Do submission API; merged into `main`. |
| `backup-before-reset` | Backup reference to the enhanced form before `main` was reset. |

## Screenshots

Selected screenshots are stored in [`screenshots/`](screenshots/). Repeated or incomplete captures were omitted. The available frontend capture shows the early To-Do form, not the final Item ID-only reset state; no GitHub repository page capture was supplied.

1. **SSH key generation** — Ed25519 key created: [01-ssh-key-generation.png](screenshots/01-ssh-key-generation.png)

   ![Ed25519 SSH key generation](screenshots/01-ssh-key-generation.png)

2. **GitHub SSH authentication** — GitHub recognizes the configured SSH identity: [02-github-ssh-authentication.png](screenshots/02-github-ssh-authentication.png)

   ![Successful GitHub SSH authentication](screenshots/02-github-ssh-authentication.png)

3. **Repository cloning and initial push** — SSH clone, local identity, and initial `main` push: [03-repository-cloning.png](screenshots/03-repository-cloning.png)

   ![Repository cloning and setup](screenshots/03-repository-cloning.png)

4. **First branch merge** — Flask feature branch merged into `main`: [04-first-branch-merge.png](screenshots/04-first-branch-merge.png)

   ![First branch merge](screenshots/04-first-branch-merge.png)

5. **Flask API output** — JSON response from `/api`: [05-flask-api-output.png](screenshots/05-flask-api-output.png)

   ![Flask JSON API output](screenshots/05-flask-api-output.png)

6. **Merge conflict** — Conflicting `data.json` edits: [06-merge-conflict.png](screenshots/06-merge-conflict.png)

   ![JSON merge conflict](screenshots/06-merge-conflict.png)

7. **Conflict resolution** — Incoming JSON accepted and merge committed: [07-conflict-resolution.png](screenshots/07-conflict-resolution.png)

   ![Resolved JSON merge conflict](screenshots/07-conflict-resolution.png)

8. **To-Do frontend** — Form with item name and description: [08-todo-frontend.png](screenshots/08-todo-frontend.png)

   ![To-Do frontend form](screenshots/08-todo-frontend.png)

9. **Backend API test** — `curl` request returned HTTP 201: [09-backend-api-testing.png](screenshots/09-backend-api-testing.png)

   ![Successful To-Do API request](screenshots/09-backend-api-testing.png)

10. **MongoDB insertion** — Stored item name and description: [10-mongodb-data-insertion.png](screenshots/10-mongodb-data-insertion.png)

    ![To-Do document in MongoDB Atlas](screenshots/10-mongodb-data-insertion.png)

11. **Frontend and backend merge** — `master_1` and `master_2` merged into `main`: [11-frontend-backend-merge.png](screenshots/11-frontend-backend-merge.png)

    ![Feature branch merges](screenshots/11-frontend-backend-merge.png)

12. **Sequential commits** — Item ID, UUID, and Hash added separately: [12-sequential-commits.png](screenshots/12-sequential-commits.png)

    ![Three individual field commits](screenshots/12-sequential-commits.png)

13. **Soft reset** — `main` reset to `14a4885` before restoring the state: [13-git-soft-reset.png](screenshots/13-git-soft-reset.png)

    ![Git soft reset](screenshots/13-git-soft-reset.png)

14. **Rebase history** — Separate field commits visible on `master_1`: [14-git-rebase.png](screenshots/14-git-rebase.png)

    ![Rebased commit history](screenshots/14-git-rebase.png)

15. **Final Git history and branch verification** — Local and remote refs shown after fetch: [15-final-git-history.png](screenshots/15-final-git-history.png)

    ![Final Git branch and history verification](screenshots/15-final-git-history.png)

## GitHub Repository

[ayushray198-coder/-Git_and_GitHub_AyushRai](https://github.com/ayushray198-coder/-Git_and_GitHub_AyushRai)
