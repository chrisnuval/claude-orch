# How we develop

## Roles
| Who | Does |
|---|---|
| Human | Says what and why, picks the approach, tests in the real product, merges |
| Claude (lead) | Design, task specs, review, git, pull requests, checking the deploy |
| Worker (cheap model) | Edits files and runs the checks inside one worktree. Never commits |

## 1. Design
Ask what problem it solves, look at the existing code, offer two or three approaches with a recommendation, and
write down the agreed design (`docs/superpowers/specs/` in the project). Small, clear requests skip this.

## 2. Plan
List the files, the exact function signatures, limits and error messages, and the tests that prove each task
(`docs/superpowers/plans/`). Cheap models do well when nothing is left to guess and badly when asked to design.

## 3. Task file
Copy `tasks/_example/template.md` to `tasks/<project>/<n>-<name>.md`. Keep one task to a few files. `allowed` is
enforced by the gate. `checks` are separated by ` | `. These folders are git-ignored on purpose.

## 4. Run

    git -C <project> fetch
    git -C <project> worktree add ../<project>-<task> -b feature/<task> origin/main
    python run_worker.py --worktree <path to that worktree> --task tasks/<project>/<task>.md --tier cheap

Run it in the background (a task usually takes a few minutes). Two in parallel is fine when their files differ.

## 5. Review
Read the whole diff. Look for: behaviour that differs from the spec, tests that cannot fail, security (input
validation, redirects, logging of secrets), data safety (transactions, migrations), cost on large data, and
leftovers. Send problems back with `--notes review.md`.

## 6. Ship
Run the full suite and linter in the worktree, commit, push, open a pull request with a plain summary and how to
test it. Wait for CI. After the merge, check the deployed result rather than assuming it. Remove the worktree.

## Lessons learned
- Fetch before branching; a stale base causes avoidable conflicts.
- Windows line endings break exact-text edits; normalise newlines in edit scripts.
- Compare archive *contents* in tests, not bytes: compression differs between platforms.
- Test with realistic data volumes. A query that is instant on an empty database may take a minute in production.
- When you add recurring work to a server (more downloads, more cache warming), measure CPU, memory and locks
  after deploying.
- Warn before a deploy if it makes the product unavailable.
- When you tell the human how a feature behaves, check the code first.

## Model tiers and cost
`cheap` is the default and does the real work (roughly 0.5 to 3 US cents per task so far). `free` is only good for
tiny tasks. `strong` is for work the cheap model failed twice. See `models.json`.

## What the safety net does and does not do
- `templates/opencode.json` is copied into the worktree (**overwriting** any `opencode.json` there) and denies web
  fetches, outside folders, git commit/push/reset, and common publishing and install commands.
- The runner removes GitHub, cloud and similar variables from the worker's environment.
- The gate fails on out-of-scope files, credential-looking lines or failing checks.
- This is **not a sandbox**. Other shell commands are allowed, so a script could still use the network or read
  files your user can read. Only point workers at code you trust, on a machine where that is acceptable.
- Code in the worktree is sent to the model provider. Do not use this on code that must not leave your machine.
