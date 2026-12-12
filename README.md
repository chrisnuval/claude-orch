# claude-orch: cheap coding workers, Claude as designer and reviewer

Claude writes the design, task specs and test plan, then reviews every diff. Low-cost models (OpenRouter through
OpenCode, or a local Ollama model) write and test the code inside a git worktree.

```
Claude: task spec ──► run_worker.py ──► opencode run (model tier) in a worktree
                          │                  edits files, runs the task's checks
                          ▼
                 gate.py: scope · secrets · checks ──► Claude reviews the diff
                                                          │ problems → notes → next round
                                                          ▼ good → commit, push, pull request
```

## Start here
- **On a new machine,** tell Claude: *"Clone https://github.com/tradedistrict/claude-orch and set it up by following
  its AGENTS.md."* You will be asked to sign in to OpenRouter and GitHub yourself.
- [SETUP.md](SETUP.md): install and smoke test.
- [AGENTS.md](AGENTS.md): rules for the lead agent.
- [docs/WORKFLOW.md](docs/WORKFLOW.md): how we develop, and the limits of the safety net.

## Commands
```
python run_worker.py --worktree <wt> --task tasks/<project>/<task>.md [--tier free|cheap|strong|local]
python run_worker.py ... --notes review.md        # revision round with review notes
python gate.py --worktree <wt> --task <task>.md   # re-run only the checks
python smoke_test.py                              # prove the install works
```

Each tier in `models.json` is a fallback chain: a model that stalls, hits a rate limit, errors or answers without
using a tool is skipped for the next. Events, tokens and cost are logged to `logs/`.
