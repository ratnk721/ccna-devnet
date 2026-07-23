# Git Version Control — How to Use

Public study notes for **DEVASC Topics 1.7–1.8**: advantages of version control and common Git operations.

## Why version control?

Version control systems (VCS) track changes to files over time. That enables collaboration, history tracking, and safer software workflows.

### Key advantages

| Advantage | What it means |
|-----------|----------------|
| Complete history | See who changed what and when |
| Revert changes | Undo mistakes and roll back bad deployments |
| Collaboration | Multiple people work on the same project |
| Branching | Isolated feature work in parallel |
| Backup | Distributed copies (no single point of failure) |
| Code review | Review before merging (e.g. pull requests) |

### Centralized vs distributed

| Feature | Centralized (SVN) | Distributed (Git) |
|---------|-------------------|-------------------|
| Repository | Single central server | Full copy on each machine |
| Network | Needed for most operations | Only for push/pull |
| Speed | Network-dependent | Fast local operations |
| Branching | Difficult / slow | Easy / fast |
| Offline work | Limited | Full capabilities |

### Why Git is the standard

- Created by Linus Torvalds for Linux kernel development
- Distributed architecture supports strong collaboration
- Fast even with large repositories
- Powerful branching and merging
- Huge ecosystem: GitHub, GitLab, Bitbucket

---

## Git workflow (mental model)

```
Working Directory  →  git add  →  Staging Area  →  git commit  →  Local Repo
                                                                    ↓ git push
                                                              Remote (GitHub)
                                                                    ↓ git pull
                                                              Local Repo
```

---

## Best practices

**Do**

- Commit often with meaningful messages
- Pull before you push
- Use branches for features
- Keep commits small and focused
- Review code before merging
- Use `.gitignore` for unnecessary files
- Tag releases and milestones

**Don't**

- Commit secrets (passwords, keys, tokens)
- Commit generated files (binaries, logs)
- Make huge commits with many unrelated changes
- Force-push to shared branches
- Rewrite public history
- Commit directly to `main`/`master` on shared repos

---

## Common Git operations

### Clone — copy a repository

```bash
git clone https://github.com/user/repo.git
git clone https://github.com/user/repo.git my-project
git clone -b develop https://github.com/user/repo.git
```

Clone downloads the full history, creates a local copy, and sets up the remote.

### Add / remove — stage changes

```bash
git add filename.py          # stage one file
git add .                    # stage everything
git add *.py                 # stage all Python files
git reset filename.py        # unstage a file
git rm filename.py           # delete and stage deletion
git rm --cached filename.py  # stop tracking, keep local file
```

### Commit — save a snapshot

```bash
git commit -m "Add user authentication feature"
git commit -m "Fix login bug" -m "Detailed description here"
git commit -am "Update documentation"   # tracked files only
git commit --amend -m "Updated message"
```

**Good commit message style**

```
Short summary (50 chars or less)

Explain what and why, not how.
Use present tense: "Fix bug" not "Fixed bug"

Fixes #123
```

### Push / pull — sync with remote

```bash
git push origin main
git push --all
git push --tags
git pull origin main
git fetch origin
git pull --rebase origin main
```

### Branch — parallel development

```bash
git branch                       # list
git branch feature-login         # create
git checkout feature-login       # switch
git checkout -b feature-api      # create + switch
git branch -d feature-login      # delete local
git push origin --delete feature-login
git branch -m old-name new-name
```

Common branch names: `main`, `develop`, `feature/*`, `bugfix/*`, `hotfix/*`, `release/*`.

### Merge — combine branches

```bash
git merge feature-login
git merge feature-api -m "Merge API feature"
git merge --abort
git merge --ff-only feature-branch
```

### Resolve merge conflicts

1. `git status` — see conflicted files  
2. Edit files and remove conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`)  
3. `git add resolved-file.py`  
4. `git commit -m "Resolve merge conflict"`  
5. Or abort with `git merge --abort`

### Diff — compare changes

```bash
git diff
git diff --staged
git diff main..feature-branch
git diff main feature-branch -- file.py
git diff HEAD~1 HEAD
git diff --name-only
```

- `-` lines removed  
- `+` lines added  

---

## Quick reference

| Command | Purpose | Example |
|---------|---------|---------|
| `git clone` | Copy remote repo | `git clone <url>` |
| `git add` | Stage changes | `git add file.py` |
| `git commit` | Save snapshot | `git commit -m "msg"` |
| `git push` | Upload to remote | `git push origin main` |
| `git pull` | Download + merge | `git pull origin main` |
| `git branch` | Manage branches | `git branch feature-x` |
| `git checkout` / `git switch` | Switch branches | `git switch main` |
| `git merge` | Combine branches | `git merge feature-x` |
| `git diff` | Show changes | `git diff` |
| `git status` | Repo state | `git status` |
| `git log` | History | `git log --oneline` |

---

## Complete workflow example

```bash
# 1. Clone
git clone https://github.com/team/project.git
cd project

# 2. Feature branch
git checkout -b feature-user-auth

# 3. Edit files, then stage + commit
git add .
git commit -m "Add user authentication"

# 4. Sync with latest main
git checkout main
git pull origin main
git checkout feature-user-auth
git merge main

# 5. Push feature branch
git push -u origin feature-user-auth

# 6. Open a pull request on GitHub, review, merge
```

---

## First-time setup on a new machine

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
```

Then authenticate to GitHub with either:

- **HTTPS** + Personal Access Token, or  
- **SSH** key added at [GitHub SSH keys](https://github.com/settings/keys)

---

## License

This material is shared for learning and public reference (DEVASC-oriented study notes).
