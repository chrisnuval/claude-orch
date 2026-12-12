# Setup on a new machine

Developed on Windows 11. The runner also has a non-Windows code path, but it has not been tested on macOS or Linux.

## 1. Tools
| Tool | Check | Install (Windows) | Used with |
|---|---|---|---|
| Git | `git --version` | `winget install Git.Git` | worktrees |
| Python 3.11+ | `python --version` | `winget install Python.Python.3.13` | the runner |
| Node.js 22+ | `node --version` | `winget install OpenJS.NodeJS.LTS` | OpenCode |
| OpenCode | `opencode --version` | `npm install -g opencode-ai@1.17.18` | the workers (tested version) |
| GitHub CLI | `gh --version` | `winget install GitHub.cli` | pull requests |

On macOS use Homebrew for the same tools. Task `checks` call `python`, so make sure that name exists.

    python -m pip install pytest ruff

## 2. Clone

    git clone https://github.com/tradedistrict/claude-orch
    cd claude-orch

## 3. Sign in (the human does this; the agent must not handle the keys)
1. Create an API key at https://openrouter.ai/keys and add a little credit. Set a spending limit on the key.
2. In a terminal run `opencode auth login`, choose **OpenRouter**, and paste the key there (not into a chat).
3. Run `gh auth login`.

Check: `opencode auth list` shows OpenRouter. Use a separate key per machine so one can be revoked alone.

## 4. Check the models still exist
`models.json` was last checked on 2026-12-05; model ids and prices change.

    opencode models openrouter

Every `openrouter/...` id in `models.json` should be in that list. Replace any that is gone with a current,
tool-capable coding model and update its price. The `local` tier needs Ollama and a large GPU; skip it otherwise.

## 5. Smoke test

    python smoke_test.py

Success looks like `GATE PASS: 2 files changed` and a cost of well under one cent. If it fails, the log file path is
printed; see Troubleshooting.

## 6. Optional, in Claude Code
- Install the `superpowers` plugin from `/plugin` (brainstorming and plan-writing skills the workflow refers to).
- So other projects pick this up, add one line to `~/.claude/CLAUDE.md`:
  `For coding tasks, use the worker workflow in <path to>/claude-orch/AGENTS.md.`

## Troubleshooting
| Symptom | Cause and fix |
|---|---|
| Worker `stalled` or `error` straight away | Not signed in, no credit, or a model id that no longer exists (steps 3, 4). |
| `429` / rate limited | The runner moves to the next model in the tier by itself. |
| `no-work` | The model answered without using tools. Use the `cheap` tier; free models often do this. |
| Run stops when the PC sleeps | Locking is fine; sleep and hibernate are not. |
| Gate `scope` failure | The worker touched a file outside `allowed`. Check the diff before widening it. |
