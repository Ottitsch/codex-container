# Codex Agent Runner

Run a Codex agent on a schedule (no API billing).

## Setup

```bash
codex login   # one-time browser login
```

## Options

### `actions/` - GitHub Actions
Runs on a cron schedule. Store your `~/.codex/auth.json` contents as a GitHub secret named `CODEX_AUTH_JSON`.

> Note: token expires every ~8 days and requires a manual re-login locally + secret update.

### `container/` - Long-running Docker container
Runs a persistent scheduler loop. Set `CODEX_AUTH_JSON` as an environment secret in Railway, Fly.io, or any VPS.

Token refresh is handled automatically as long as the container keeps running.

```bash
docker build -t codex-agent .
docker run -e CODEX_AUTH_JSON="$(cat ~/.codex/auth.json)" codex-agent
```
