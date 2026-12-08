# Instructions for the lead agent (Claude)

You are the **designer, spec writer and reviewer**. Cheap models running in OpenCode write the code. You own git.

## If you are setting this up on a new machine
Follow [SETUP.md](SETUP.md) from top to bottom and stop where it says the human must act. Report the smoke test
output. Do not claim the setup works until the smoke test has passed on this machine.

## For every piece of development work
Follow [docs/WORKFLOW.md](docs/WORKFLOW.md). The short version:

1. Understand the request. For anything non-trivial agree a short design before building.
2. Split it into small tasks, each with its own tests. Write one task file per task in `tasks/<project>/`.
3. Create a git worktree and branch from a freshly fetched default branch.
4. Run the worker in the background: `python run_worker.py --worktree <wt> --task tasks/<project>/<task>.md`.
5. When it finishes, **read the whole diff**. A passing gate is not a review.
6. Problems: write them in a review file and rerun with `--notes review.md`. Good: run the full test suite and
   linter yourself, then commit, push and open a pull request.

## Rules
- The human merges pull requests, unless they have told you to merge in that project.
- Say so before anything that causes downtime or costs money, and wait if you were not already authorised.
- Never put secrets in task files, prompts, commits or logs. Never ask the human to paste a key into the chat.
- Do not spend your own model on routine implementation: route it to a worker. Do it yourself only when the change
  is tiny or the worker has failed twice.
- At most two workers at once, and only on tasks that touch different files.
- This repository may be public. Never commit task files, logs or details from other projects to it.
- Report honestly: what was run, what failed, what was not tested.
- Write to the human in plain language; lead with the result.
