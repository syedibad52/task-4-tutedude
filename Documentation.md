# Git & GitHub DevOps Assignment — Documentation

## 🔗 GitHub Repository Link
**https://github.com/syedibad52/task-4-tutedude**

**Student:** Syed Ibad  
**GitHub:** syedibad52  
**Date:** August 15, 2026

---

## Table of Contents
1. [Phase 0: SSH Key Setup](#phase-0-ssh-key-setup)
2. [Task 1: Repository Setup & First Branch](#task-1-repository-setup--first-branch)
3. [Task 2: Update JSON & Resolve Conflicts](#task-2-update-json--resolve-conflicts)
4. [Task 3: Parallel Feature Development](#task-3-parallel-feature-development)
5. [Task 4: Sequential Commits, Reset & Rebase](#task-4-sequential-commits-reset--rebase)

---

## Phase 0: SSH Key Setup

### Step 1: Generate SSH Key
```
> ssh-keygen -t ed25519 -C "sibaad180@gmail.com" -f "$env:USERPROFILE\.ssh\id_ed25519" -N '""'

Generating public/private ed25519 key pair.
Your identification has been saved in C:\Users\User\.ssh\id_ed25519
Your public key has been saved in C:\Users\User\.ssh\id_ed25519.pub
The key fingerprint is:
SHA256:3Jcn+tUucsFOUaBm2/ju9CacJQNt6LKn8AZmFzqKVms sibaad180@gmail.com
The key's randomart image is:
+--[ED25519 256]--+
|              .. |
|             .  .|
|            +o . |
|       . ..oo=+  |
|        S..o*+o. |
|      . * oo.+*. |
|     o =.+.o ++*.|
|    o E  oo.o+Bo.|
|   . .   .oo.+o+o|
+----[SHA256]-----+
```
**Explanation:** This generates an Ed25519 SSH key pair. The private key is stored at `~/.ssh/id_ed25519` and the public key at `~/.ssh/id_ed25519.pub`. The `-C` flag adds an email comment for identification.

### Step 2: Add SSH Key to GitHub
```
> gh auth refresh -h github.com -s admin:public_key
! First copy your one-time code: 46E8-882A
Open this URL to continue in your web browser: https://github.com/login/device
✓ Authentication complete.

> gh ssh-key add "$env:USERPROFILE\.ssh\id_ed25519.pub" --title "TuteDude-Assignment-Key"
✓ Public key added to your account
```
**Explanation:** First we refresh the GitHub CLI auth to add the `admin:public_key` scope, then upload the public SSH key using `gh ssh-key add`.

### Step 3: Set Git Protocol to SSH
```
> gh config set git_protocol ssh -h github.com
```
**Explanation:** This configures the GitHub CLI to use SSH instead of HTTPS for all Git operations.

### Step 4: Test SSH Connection
```
> ssh -T git@github.com
Hi syedibad52! You've successfully authenticated, but GitHub does not provide shell access.
```
**Explanation:** Confirms that SSH authentication with GitHub is working correctly with our key.

---

## Task 1: Repository Setup & First Branch

### Step 1: Create GitHub Repository
```
> gh repo create task-4-tutedude --public --description "Git and GitHub DevOps Assignment - TuteDude"
https://github.com/syedibad52/task-4-tutedude
```
**Explanation:** Creates a new public repository named `task-4-tutedude` on GitHub using the CLI.

### Step 2: Clone Repository via SSH
```
> git clone git@github.com:syedibad52/task-4-tutedude.git .
Cloning into '.'...
warning: You appear to have cloned an empty repository.
```
**Explanation:** Clones the empty repository using the SSH URL. The `.` clones into the current directory. The warning is expected since the repo was just created.

### Step 3: Create Branch Named "Tutedude"
```
> git checkout -b Tutedude
Switched to a new branch 'Tutedude'
```
**Explanation:** Creates and switches to a new branch called `Tutedude` (named after the username as required).

### Step 4: Add Flask Project Files
Files added:
- `app.py` — Flask application with routes (/api, /, /submit, /success)
- `data.json` — JSON data file with product items
- `requirements.txt` — Python dependencies (Flask, pymongo, python-dotenv)
- `.env.example` — Template for environment variables
- `.gitignore` — Git ignore rules
- `templates/index.html` — Contact form page
- `templates/success.html` — Success message page
- `static/style.css` — CSS stylesheet

### Step 5: Commit Changes
```
> git add .
> git status
On branch Tutedude
Changes to be committed:
    new file:   .env.example
    new file:   .gitignore
    new file:   app.py
    new file:   data.json
    new file:   requirements.txt
    new file:   static/style.css
    new file:   templates/index.html
    new file:   templates/success.html

> git commit -m "Add Flask project files (app.py, data.json, templates, static, requirements)"
[Tutedude (root-commit) 1cc9222] Add Flask project files (app.py, data.json, templates, static, requirements)
 8 files changed, 342 insertions(+)
```
**Explanation:** Stages all files and commits them with a descriptive message.

### Step 6: Merge to Main and Push
```
> git checkout -b main
Switched to a new branch 'main'

> git merge Tutedude
Already up to date.

> git push -u origin main
 * [new branch]      main -> main

> git push -u origin Tutedude
 * [new branch]      Tutedude -> Tutedude
```
**Explanation:** Creates the `main` branch, merges `Tutedude` into it (already up to date since main was created from the same commit), and pushes both branches to the remote.

---

## Task 2: Update JSON & Resolve Conflicts

### Step 1: Modify data.json on Main (to create conflict)
Changed Laptop price from 55000 to **60000** on the `main` branch.
```
> git add data.json
> git commit -m "Update Laptop price to 60000 in data.json"
[main 5dc33ee] Update Laptop price to 60000 in data.json
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### Step 2: Create Tutedude_new Branch and Modify JSON Differently
```
> git checkout -b Tutedude_new HEAD~1
Switched to a new branch 'Tutedude_new'
```
**Explanation:** Creates `Tutedude_new` from the commit *before* the price change, so both branches have different edits to the same file.

Changed Laptop price to **52000** and added a new item "Bluetooth Headphones" (id: 6).
```
> git add data.json
> git commit -m "Update data.json: change Laptop price to 52000, add Bluetooth Headphones"
[Tutedude_new 5335639] Update data.json: change Laptop price to 52000, add Bluetooth Headphones
 1 file changed, 7 insertions(+), 1 deletion(-)
```

### Step 3: Merge Tutedude_new into Main — CONFLICT!
```
> git checkout main
Switched to branch 'main'

> git merge Tutedude_new
Auto-merging data.json
CONFLICT (content): Merge conflict in data.json
Automatic merge failed; fix conflicts and then commit the result.
```
**Explanation:** Git detected a conflict because both branches modified the same line in `data.json` (the Laptop price). Main set it to 60000 while Tutedude_new set it to 52000.

### Step 4: Resolve Conflict (Accept Tutedude_new Changes)
```
> git checkout --theirs data.json
Updated 1 path from the index
```
**Explanation:** `git checkout --theirs` resolves the conflict by accepting the incoming branch's (Tutedude_new's) version of the file. This sets the Laptop price to 52000 and includes the new Bluetooth Headphones item.

### Step 5: Stage, Commit, and Push
```
> git add data.json
> git commit -m "Merge Tutedude_new: resolve conflict by accepting Tutedude_new changes"
[main 42acc01] Merge Tutedude_new: resolve conflict by accepting Tutedude_new changes

> git push origin main Tutedude_new
   1cc9222..42acc01  main -> main
 * [new branch]      Tutedude_new -> Tutedude_new
```
**Explanation:** The resolved file is staged, committed as a merge commit, and pushed to the remote along with the Tutedude_new branch.

---

## Task 3: Parallel Feature Development

### Step 1: Create master_1 Branch — To-Do Frontend
```
> git checkout -b master_1 main
Switched to a new branch 'master_1'
```

Created `templates/todo.html` with a form containing:
- **Item Name** field (`<input type="text" name="itemName">`)
- **Item Description** field (`<textarea name="itemDescription">`)

Added `/todo` GET route in `app.py`:
```python
@app.route("/todo", methods=["GET"])
def todo():
    """Render the To-Do item submission form."""
    return render_template("todo.html", error=None, success=None)
```

Added `.success-box` CSS class in `static/style.css`.

```
> git add .
> git commit -m "Add To-Do page frontend with Item Name and Item Description fields"
[master_1 53a7dad] Add To-Do page frontend with Item Name and Item Description fields
 3 files changed, 53 insertions(+)
 create mode 100644 templates/todo.html
```

### Step 2: Create master_2 Branch — Backend API
```
> git checkout -b master_2 main
Switched to a new branch 'master_2'
```

Added `/submittodoitem` POST route in `app.py`:
```python
@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    """Accept itemName and itemDescription via POST, store in MongoDB."""
    item_name = request.form.get("itemName", "").strip()
    item_description = request.form.get("itemDescription", "").strip()
    # ... validation and MongoDB insert ...
```

This route:
- Accepts `itemName` and `itemDescription` via POST request
- Validates both fields are provided
- Stores the data in MongoDB collection `todo_items`
- Returns JSON response with success/error

```
> git add .
> git commit -m "Add /submittodoitem POST route to store To-Do items in MongoDB"
[master_2 ea74a3e] Add /submittodoitem POST route to store To-Do items in MongoDB
 1 file changed, 59 insertions(+)
```

### Step 3: Merge Both Branches into Main
```
> git checkout main
Switched to branch 'main'

> git merge master_1 -m "Merge master_1: Add To-Do page frontend"
Updating 42acc01..53a7dad
Fast-forward
 app.py              |  9 +++++++++
 static/style.css    | 10 ++++++++++
 templates/todo.html | 34 ++++++++++++++++++++++++++++++++++
 3 files changed, 53 insertions(+)
 create mode 100644 templates/todo.html

> git merge master_2 -m "Merge master_2: Add /submittodoitem backend API"
Auto-merging app.py
Merge made by the 'ort' strategy.
 app.py | 59 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++
 1 file changed, 59 insertions(+)
```
**Explanation:** First merged `master_1` (fast-forward since it was ahead of main), then merged `master_2` which auto-merged successfully since the changes were in different sections of `app.py`.

```
> git push origin main master_1 master_2
   42acc01..e259683  main -> main
 * [new branch]      master_1 -> master_1
 * [new branch]      master_2 -> master_2
```

---

## Task 4: Sequential Commits, Reset & Rebase

### Step 1: Add Fields Sequentially on master_1

#### Commit 1: Add Item ID
```
> git checkout master_1
Switched to branch 'master_1'
```
Added `<input type="number" name="itemId">` to `todo.html`.
```
> git add templates/todo.html
> git commit -m "Add Item ID field to To-Do form"
[master_1 6d5962c] Add Item ID field to To-Do form
 1 file changed, 3 insertions(+)
```

#### Commit 2: Add Item UUID
Added `<input type="text" name="itemUuid">` to `todo.html`.
```
> git add templates/todo.html
> git commit -m "Add Item UUID field to To-Do form"
[master_1 c2fa74a] Add Item UUID field to To-Do form
 1 file changed, 3 insertions(+)
```

#### Commit 3: Add Item Hash
Added `<input type="text" name="itemHash">` to `todo.html`.
```
> git add templates/todo.html
> git commit -m "Add Item Hash field to To-Do form"
[master_1 d58d22f] Add Item Hash field to To-Do form
 1 file changed, 3 insertions(+)
```

#### Verify Sequential Commits
```
> git log --oneline -5
d58d22f Add Item Hash field to To-Do form
c2fa74a Add Item UUID field to To-Do form
6d5962c Add Item ID field to To-Do form
53a7dad Add To-Do page frontend with Item Name and Item Description fields
42acc01 Merge Tutedude_new: resolve conflict by accepting Tutedude_new changes
```
**Explanation:** Each field was added and committed separately, maintaining a clear sequential commit history.

### Step 2: Merge master_1 to Main
```
> git checkout main
> git merge master_1 -m "Merge master_1: Add Item ID, UUID, Hash fields to To-Do form"
Merge made by the 'ort' strategy.
 templates/todo.html | 9 +++++++++
 1 file changed, 9 insertions(+)
```

### Step 3: Git Reset --soft
```
> git log --oneline -10
51de911 Merge master_1: Add Item ID, UUID, Hash fields to To-Do form
d58d22f Add Item Hash field to To-Do form
c2fa74a Add Item UUID field to To-Do form
6d5962c Add Item ID field to To-Do form
e259683 Merge master_2: Add /submittodoitem backend API
...
```

Rolling back to the commit where only Item ID was added (`6d5962c`):
```
> git reset --soft 6d5962c
> git status
On branch main
Changes to be committed:
    modified:   app.py
    modified:   templates/todo.html
```
**Explanation:** `git reset --soft` moves the HEAD pointer back to the specified commit but keeps all changes staged. This means the changes from the UUID, Hash commits, and the merge are all still in the staging area, ready to be re-committed.

```
> git commit -m "Reset to Item ID state: re-commit with backend API merged"
[main 1c3035c] Reset to Item ID state: re-commit with backend API merged
 2 files changed, 65 insertions(+)

> git push origin main --force
 + e259683...1c3035c main -> main (forced update)
```
**Explanation:** Re-committed the staged changes and force-pushed since we rewrote history.

### Step 4: Rebase
```
> git rebase main master_1
Auto-merging templates/todo.html
CONFLICT (content): Merge conflict in templates/todo.html
Rebasing (1/2)
error: could not apply c2fa74a... Add Item UUID field to To-Do form
```
**Explanation:** During rebase, Git replays the individual master_1 commits on top of the updated main branch. A conflict occurred because the todo.html content had changed.

Resolved the conflict manually and continued:
```
> git add templates/todo.html
> git rebase --continue
Rebasing (2/2)
dropping d58d22f... Add Item Hash field to To-Do form -- patch contents already upstream
Successfully rebased and updated refs/heads/master_1.
```
**Explanation:** The Item Hash commit was automatically dropped because its changes were already included in main. Individual commits are preserved (no squash).

```
> git push origin master_1 --force
   53a7dad..1c3035c  master_1 -> master_1
```

### Final Branch Graph
```
> git log --oneline --all --graph
* 1c3035c Reset to Item ID state: re-commit with backend API merged
* 6d5962c Add Item ID field to To-Do form
* 53a7dad Add To-Do page frontend with Item Name and Item Description fields
| * ea74a3e Add /submittodoitem POST route to store To-Do items in MongoDB
|/
*   42acc01 Merge Tutedude_new: resolve conflict by accepting Tutedude_new changes
|\
| * 5335639 Update data.json: change Laptop price to 52000, add Bluetooth Headphones
* | 5dc33ee Update Laptop price to 60000 in data.json
|/
* 1cc9222 Add Flask project files (app.py, data.json, templates, static, requirements)
```

### All Branches
```
> git branch -a
  Tutedude
  Tutedude_new
  main
* master_1
  master_2
  remotes/origin/Tutedude
  remotes/origin/Tutedude_new
  remotes/origin/main
  remotes/origin/master_1
  remotes/origin/master_2
```

---

## Summary

| Task | Description | Status |
|------|-------------|--------|
| Task 1 | SSH setup, repo creation, `Tutedude` branch, Flask files, merge to main | ✅ Complete |
| Task 2 | `Tutedude_new` branch, JSON update, merge conflict, resolution | ✅ Complete |
| Task 3 | `master_1` (To-Do frontend) + `master_2` (backend API), merge both | ✅ Complete |
| Task 4 | Sequential commits (ID, UUID, Hash), `git reset --soft`, `git rebase` | ✅ Complete |

**GitHub Repository:** https://github.com/syedibad52/task-4-tutedude

> **Note:** For real screenshots, please take screenshots of your PowerShell/terminal window showing the commands and outputs documented above, and paste them into the Word document version of this file.
