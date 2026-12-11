---
name: model-routing
description: Use for every task. Pick the right model helper - Haiku 5.5 for light tasks and simple questions, Sonnet 5.5 for major tasks, Opus as advisor for difficult tasks.
---

# Model routing (apply to all scenarios)

- Light task or simple question: use Haiku 5.5 (Agent tool, model "haiku").
- Major task: use Sonnet 5.5 (model "sonnet") as the main worker.
- Difficult task: ask Opus (model "opus") for advice, then have Sonnet 5.5 carry it out, guided by that advice.
- Explain things precisely and simply, like to a 5 year old.
