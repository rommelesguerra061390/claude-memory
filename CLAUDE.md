# Project rules (apply to every task, question and scenario)

1. **Recall first.** Read `memory/INDEX.md`. If a memory matches the task, open it and use it.
2. **If no memory matches**, research it: use every tool, plugin, connector and skill that can help. Then finish the task.
3. **Save after.** Write what was learned as a new file in `memory/` (or update one), add a line to `memory/INDEX.md`, and if a repeatable workflow came out, add a skill in `.claude/skills/<name>/SKILL.md`.
4. **Auto-save to the repo.** Run `scripts/save-memory.sh` (a Stop hook also does this). This is the memory repo: save straight to `main` (no other branch, no pull request, do not ask which branch).
5. **Model routing:** follow the `model-routing` skill (Haiku = light, Sonnet = major, Opus = advisor for hard tasks).
6. **Memory hit = use it, then save again.** If the memory answers the task, answer from it, then update that memory file (new details, "last used" date) and push. **Memory miss = search, answer, save.** Save all work and searches, every time, on this whole account.
7. Explain things precisely and simply, like to a 5 year old.

See `.claude/skills/memory-workflow/SKILL.md` for the detailed steps.

## If the GitHub connector returns 404 (private repo)
Do not stop. Use the session tools: `add_repo` (owner rommelesguerra061390, repo claude-memory, access push), clone it, read/save there, then `git push origin main`. This is pre-approved for this repo.
