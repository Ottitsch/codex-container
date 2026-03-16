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

## Deployment Methods

```
┌──────────────────────┬─────────────────────┬─────────────┬──────────────┬──────────────────────────────────────┐
│ Provider             │ Method              │ Cost        │ Persistence  │ Notes                                │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ Hetzner VPS          │ Docker + Compose    │ Cheapest    │ Yes          │ Primary recommendation; community    │
│                      │ + SSH tunnel        │             │              │ Terraform repos available            │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ GCP Compute Engine   │ Docker + Compose    │ $12-25/mo   │ Yes          │ e2-micro too small (memory issues);  │
│                      │ + SSH tunnel        │             │              │ e2-small min recommended             │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ Fly.io               │ Docker              │ Varies      │ Yes          │ Supported, no official guide         │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ exe.dev              │ Docker              │ Varies      │ Yes          │ Supported, no official guide         │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ Any VPS              │ Kubernetes          │ Varies      │ Yes (PVC)    │ Single namespace, easy teardown      │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ Any VPS              │ Ansible             │ Varies      │ Yes          │ 4-layer defense: firewall + VPN +    │
│                      │                     │             │              │ Docker + systemd hardening           │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ Any VPS              │ Podman (rootless)   │ Varies      │ Yes          │ Dedicated system user; systemd       │
│                      │ + systemd Quadlet   │             │              │ Quadlet for production               │
├──────────────────────┼─────────────────────┼─────────────┼──────────────┼──────────────────────────────────────┤
│ Any machine          │ Nix / Home Manager  │ Varies      │ Yes          │ Pinned deps, instant rollback,       │
│                      │                     │             │              │ launchd on macOS                     │
└──────────────────────┴─────────────────────┴─────────────┴──────────────┴──────────────────────────────────────┘
```

## VPS Providers

Minimum recommended: 2GB RAM (1GB is too small for Docker builds).

```
┌─────────────────────┬──────────────────────────┬──────────┬────────────────────────────────────┐
│ Provider            │ Cheapest 2GB+ plan       │ $/mo     │ Notes                              │
├─────────────────────┼──────────────────────────┼──────────┼────────────────────────────────────┤
│ Hetzner             │ CX23 — 2 vCPU, 4GB,      │ ~$4      │ Best value; price raised Apr 2026  │
│                     │ 40GB SSD, 20TB traffic   │          │ Limited US regions                 │
├─────────────────────┼──────────────────────────┼──────────┼────────────────────────────────────┤
│ Vultr               │ 1 vCPU, 2GB,             │ $6       │ 32+ locations worldwide            │
│                     │ 55GB SSD, 2TB traffic    │          │                                    │
├─────────────────────┼──────────────────────────┼──────────┼────────────────────────────────────┤
│ Linode (Akamai)     │ 1 vCPU, 2GB,             │ $10      │ Solid docs, predictable pricing    │
│                     │ 55GB SSD, 2TB traffic    │          │                                    │
├─────────────────────┼──────────────────────────┼──────────┼────────────────────────────────────┤
│ DigitalOcean        │ 1 vCPU, 2GB,             │ $12      │ Best UX and docs                   │
│                     │ 50GB SSD, 2TB traffic    │          │                                    │
├─────────────────────┼──────────────────────────┼──────────┼────────────────────────────────────┤
│ OVHcloud            │ VPS-1 — 1 vCPU, 2GB,     │ $7.60    │ EU-based; price increased Apr 2026 │
│                     │ 20GB SSD                 │          │                                    │
└─────────────────────┴──────────────────────────┴──────────┴────────────────────────────────────┘
```

