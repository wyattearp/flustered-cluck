import os
import subprocess
import json
import typer
import re
from rich.console import Console
from rich.progress import Progress

console = Console()


def run_git_command(args, repo_path):
    result = subprocess.run(
        ["git"] + args,
        cwd=repo_path,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="ignore",
    )
    return result.stdout


def collect_source_history(
    repo_path: str = typer.Argument(..., help="Path to the local git repository"),
    output_file: str = typer.Option("source_history.json", help="Output JSON file"),
    limit: int = typer.Option(500, help="Limit the number of commits to analyze"),
):
    if not os.path.exists(os.path.join(repo_path, ".git")):
        console.print(f"[red]Error: {repo_path} is not a git repository.[/red]")
        return

    console.print(f"Mining git history for [bold cyan]{repo_path}[/bold cyan]...")

    # Get commit hashes
    hashes = run_git_command(
        ["log", f"-n {limit}", "--format=%H"], repo_path
    ).splitlines()

    history = []

    with Progress() as progress:
        task = progress.add_task("[green]Analyzing commits...", total=len(hashes))

        for commit_hash in hashes:
            # Get commit details
            details = (
                run_git_command(
                    ["show", "--quiet", "--format=%H|%an|%ae|%at|%s", commit_hash],
                    repo_path,
                )
                .strip()
                .split("|")
            )

            if len(details) < 5:
                progress.update(task, advance=1)
                continue

            h, author, email, timestamp, subject = details

            # Get stats (files changed, insertions, deletions)
            stats_line = (
                run_git_command(["show", "--shortstat", commit_hash], repo_path)
                .strip()
                .splitlines()
            )
            insertions = 0
            deletions = 0
            files_changed = 0

            if stats_line:
                stat = stats_line[-1]
                # Format: " 1 file changed, 1 insertion(+), 1 deletion(-)"
                file_match = re.search(r"(\d+) file", stat)
                ins_match = re.search(r"(\d+) insertion", stat)
                del_match = re.search(r"(\d+) deletion", stat)

                files_changed = int(file_match.group(1)) if file_match else 0
                insertions = int(ins_match.group(1)) if ins_match else 0
                deletions = int(del_match.group(1)) if del_match else 0

            # Get list of files changed
            files = run_git_command(
                ["show", "--name-only", "--format=", commit_hash], repo_path
            ).splitlines()
            files = [f for f in files if f.strip()]

            history.append(
                {
                    "hash": h,
                    "author": author,
                    "email": email,
                    "timestamp": int(timestamp),
                    "subject": subject,
                    "files_changed": files_changed,
                    "insertions": insertions,
                    "deletions": deletions,
                    "files": files,
                }
            )
            progress.update(task, advance=1)

    with open(output_file, "w") as f:
        json.dump(history, f, indent=2)

    console.print(f"\n[green]Source history saved to '{output_file}'[/green]")


def main():
    typer.run(collect_source_history)


if __name__ == "__main__":
    main()
