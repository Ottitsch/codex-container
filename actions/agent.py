import subprocess

def run_agent():
    result = subprocess.run(
        [
            "codex", "exec",
            "--approval-mode", "full-auto",  # no confirmation prompts
            "Check for TODOs in the codebase and summarize them",
        ],
        capture_output=True,
        text=True,
        env={**__import__("os").environ, "CODEX_QUIET_MODE": "1"},  # suppress Ink TUI / TTY requirement
    )
    print(result.stdout)
    if result.returncode != 0:
        print("Error:", result.stderr)

if __name__ == "__main__":
    run_agent()
