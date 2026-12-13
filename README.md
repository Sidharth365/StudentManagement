<<<<<<< HEAD
# StudentManagement

A beginner-friendly Python project for managing student details and demonstrating Git/GitHub version-control operations.

## Project files

- `student.py` — Student class and functions to add, display, and search students.
- `main.py` — Runs the sample Student Management System.
- `.gitignore` — Excludes Python cache files, virtual environments, and editor settings.

## Run in VS Code

1. Extract the ZIP file.
2. Open the `StudentManagement` folder in VS Code.
3. Open Terminal → New Terminal.
4. Run:

```bash
python main.py
```

If `python` is not recognized on Windows, try:

```powershell
py main.py
```

## Git practice

Run these commands in the project terminal:

```bash
git init
git branch -M main
git status
git add .
git commit -m "feat: create student management system"
```

Create and switch to a feature branch:

```bash
git switch -c feature-search
```

After editing and saving your changes:

```bash
git add .
git commit -m "feat: add student search functionality"
git switch main
git merge feature-search
```

### Stash demonstration

Make a temporary edit to a tracked file, then run:

```bash
git stash
git stash list
git stash pop
```

### Cherry-pick demonstration

Create a separate branch, make a small change, and commit it:

```bash
git switch -c feature-course
git add .
git commit -m "feat: add course display function"
git log --oneline
```

Copy the commit hash shown by `git log`, then:

```bash
git switch main
git cherry-pick YOUR_COMMIT_HASH
```

Replace `YOUR_COMMIT_HASH` with the actual hash.

## GitHub

Create an empty repository named `StudentManagement` on GitHub. Then connect and push:

```bash
git remote add origin https://github.com/YOUR_USERNAME/StudentManagement.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

To demonstrate a normal fork-and-pull-request workflow, fork another user's public practice repository, make a change in your fork, push it, and open a Pull Request against the original repository.
=======
# StudentManagement
>>>>>>> 505cc90de76301f1d274e4b1b794b980d9597c03
