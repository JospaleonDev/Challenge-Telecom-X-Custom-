#!/usr/bin/env bash
# Usage:
# 1) Edit the REMOTE_URL variable with your GitHub repo URL (HTTPS or SSH)
# 2) Run: bash git_init.sh

REMOTE_URL="git@github.com:your-username/telecom-x-custom.git"
BRANCH="main"

git init
git checkout -b $BRANCH
git add .
git commit -m "chore: initial commit - scaffold Telecom X custom"
git remote add origin $REMOTE_URL
echo "Remote 'origin' set to $REMOTE_URL"
echo "Now run: git push -u origin $BRANCH"
