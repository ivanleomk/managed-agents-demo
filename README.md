# Gemini Managed Agents — Minimal PR Reviewer

A single-file, zero-dependency workshop version of [`google-gemini/gemini-managed-agents-workshop`](https://github.com/google-gemini/gemini-managed-agents-workshop):

- [`review_pr.py`](review_pr.py) — Python 3 stdlib only (no `pip install`). Calls the Gemini Managed Agents `v1beta` REST API (`antigravity-preview-09-2026` + `gemini-4-carbon`).
- [`.github/workflows/pr-review.yml`](.github/workflows/pr-review.yml) — Runs automatically on `pull_request` (and manually via `workflow_dispatch`).

## What it demonstrates

1. **Write-only Credential Vault** (`POST /v1beta/credentials`) — stores `GITHUB_TOKEN` outside the sandbox; an egress proxy injects it only for allowlisted hosts.
2. **Scoped Network Allowlist** — restricts outbound traffic to `github.com`, `*.githubusercontent.com`, `api.github.com`, and `api.githubcopilot.com`.
3. **Remote GitHub MCP** (`https://api.githubcopilot.com/mcp/`) — reads PR metadata, files, and diffs directly (with `url_context` omitted).
4. **SSE Streaming & Teardown** (`POST /v1beta/interactions?alt=sse`) — streams progress to `stderr` and the review markdown to `stdout`, then deletes the temporary credential and sandbox in `finally:`.

## Run locally

```bash
export GEMINI_API_KEY="your-key"   # from https://aistudio.google.com/apikey
export GITHUB_TOKEN="your-github-token"

# Review the latest open PR on google/budoux (prints to stdout, does not comment)
python3 review_pr.py google/budoux

# Review a specific PR
python3 review_pr.py google/budoux 1609

# Review and post the result as a PR comment
python3 review_pr.py owner/repo 42 --post
```

Optional: set `GEMINI_AGENT_MODEL` (default: `gemini-4-carbon`, e.g. `gemini-3.8-flash`).

## Run in GitHub Actions

1. Add `GEMINI_API_KEY` as a repository secret (**Settings → Secrets and variables → Actions**).
2. *(Optional)* Add `GITHUB_PAT` if you want Remote GitHub MCP authenticated with a personal access token instead of the default `GITHUB_TOKEN`.
3. Open a pull request or trigger **Gemini PR Review** manually from the **Actions** tab.
