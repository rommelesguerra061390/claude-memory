---
name: memory-workflow
description: Use on every task or question. Find a matching memory in memory/ first; if none, research with all available tools and plugins, then save the result as memory and skill in the repository.
---

# Memory workflow

1. Read `memory/INDEX.md`. Match the task by topic/keywords. Open the matching file(s) and follow them.
2. No match? Search: ListSkills/SearchSkills, ToolSearch for connectors (Notion, Drive, Zapier, Make, Firecrawl, Context7, GitHub, etc.), web search, the codebase. Use whatever helps finish the task.
3. When done, save:
   - `memory/<topic>.md` with front matter (`name`, `description`, `tags`, `updated`) and the facts/steps learned.
   - One line in `memory/INDEX.md`: `- [Title](topic.md) - hook`.
   - If it is a repeatable process, also `.claude/skills/<name>/SKILL.md`.
4. Run `scripts/save-memory.sh` to commit and push to the session branch.
5. Never store secrets (keys, passwords, tokens) in memory.

6. Memory repo rule: push straight to `main`. If the GitHub connector gives 404, attach the repo with add_repo (push access), clone, and push to main. Do not ask which branch.
