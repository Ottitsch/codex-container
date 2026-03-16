import os
import json
import pathlib
import subprocess
import schedule
import time

# Write auth.json from environment variable at startup
auth = os.environ.get("CODEX_AUTH_JSON")
if auth:
    p = pathlib.Path.home() / ".codex" / "auth.json"
    p.parent.mkdir(exist_ok=True)
    p.write_text(auth)

def run_agent():
    result = subprocess.run(
        [
            "codex", "exec",
            "--approval-mode", "full-auto",  # no confirmation prompts
            "Check for TODOs in the codebase and summarize them",
        ],
        capture_output=True,
        text=True,
        env={**os.environ, "CODEX_QUIET_MODE": "1"},  # suppress Ink TUI / TTY requirement
    )
    print(result.stdout)
    if result.returncode != 0:
        print("Error:", result.stderr)

schedule.every().hour.do(run_agent)

print("Scheduler running...")
while True:
    schedule.run_pending()
    time.sleep(60)
