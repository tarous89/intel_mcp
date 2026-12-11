# Repository instructions

Read PROJECT_CONTEXT.md and docs/OPTIMIZATION_PERMISSION_REQUIRED.md before changing research preparation, caching, recovery, or workspace loading.

The owner explicitly requires fresh permission before implementing or deploying the staged/background-loading and additional optimization proposals listed in that document. They are suggestions only, not a roadmap authorization. Do not include them in future bug fixes, refactors, performance work, or deployments without that permission.

The implemented release in App PR #288 and MCP PRs #119/#120 is distinct from those later proposals. Do not interpret the hold on future proposals as a request to remove already approved fixes. Do not change features, UX, or content without owner permission.

Read docs/MCP_ENTRY_2026-10-15.md before changing MCP entry routing, documentation, or email handoff.

## Claude plugin frozen under directory appeal (since 2026-12-11)

TrialAgents Intel 0.1.11 for Claude (`plugins/trialagents-intel-claude/`, commit e699337) is under appeal in the Claude directory. The submission tracks the branch `claude-plugin-v0.1.11`. A new version would close the appeal and restart review, and every refused version also blocks updates to the owner's other plugins (CTIS, Outsource, Pipeline, Feasibility).

- Never push to, rebase, reset or delete the branch `claude-plugin-v0.1.11`.
- Do not change anything under `plugins/trialagents-intel-claude/` until the owner says the appeal is decided, even for typos or icon fixes.
- Do not change the directory submission's tracked branch, publish settings or "Check for new commits".
- Server, App and ChatGPT work elsewhere in this repository continues normally. Changes to the Claude endpoint text in `src/intel_mcp/claude_research.py` need owner permission while the appeal is open, because the appeal describes it.
