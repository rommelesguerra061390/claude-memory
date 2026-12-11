#!/usr/bin/env bash
# Commit and push memory/skills/rules to the current branch. Safe to run repeatedly.
cd "$(git rev-parse --show-toplevel)" || exit 0
git add memory .claude/skills CLAUDE.md scripts 2>/dev/null
git diff --cached --quiet && exit 0
git commit -qm "Update memory and skills" || exit 0
br=$(git rev-parse --abbrev-ref HEAD)
for i in 1 2 3 4; do git push -q -u origin "$br" && exit 0; sleep $((i*2)); done
exit 0
