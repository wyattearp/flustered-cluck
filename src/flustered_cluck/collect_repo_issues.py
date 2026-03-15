import os
import json
import typer
from datetime import datetime
from github import Github
from dotenv import load_dotenv
from tqdm import tqdm
from rich.console import Console

load_dotenv()
console = Console()


def collect_repo_issues(
    repo_name: str,
    output_file: str = None,
    limit: int = 100,
    state: str = "all",
):
    token = os.getenv("GITHUB_TOKEN")
    if not token:
        console.print("[red]Error: GITHUB_TOKEN not found in .env[/red]")
        return

    # Generate timestamped filename if none provided
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%dT%H%M%S")
        safe_repo_name = repo_name.replace("/", "_")
        output_file = f"issues_{safe_repo_name}_{timestamp}.json"

    g = Github(token)
    try:
        repo = g.get_repo(repo_name)
    except Exception as e:
        console.print(f"[red]Error accessing repo '{repo_name}': {e}[/red]")
        return

    console.print(f"Fetching issues from [bold cyan]{repo_name}[/bold cyan]...")
    issues = repo.get_issues(state=state, sort="updated", direction="desc")

    data = []
    count = 0

    # Progress bar for issues
    total_to_fetch = min(issues.totalCount, limit)
    for issue in tqdm(issues, total=total_to_fetch, desc="Issues"):
        if count >= limit:
            break

        # Skip pull requests
        if issue.pull_request:
            continue

        issue_info = {
            "number": issue.number,
            "title": issue.title,
            "body": issue.body or "",
            "labels": [label.name for label in issue.labels],
            "state": issue.state,
            "created_at": issue.created_at.isoformat(),
            "closed_at": issue.closed_at.isoformat() if issue.closed_at else None,
            "updated_at": issue.updated_at.isoformat() if issue.updated_at else None,
            "comments": [],
        }

        # Fetch comments
        comments = issue.get_comments()
        for comment in comments:
            issue_info["comments"].append(
                {
                    "user": comment.user.login,
                    "body": comment.body or "",
                    "created_at": comment.created_at.isoformat(),
                }
            )

        data.append(issue_info)
        count += 1

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    console.print(
        f"\n[green]Successfully collected {len(data)} issues into '{output_file}'[/green]"
    )


def main():
    typer.run(collect_repo_issues)


if __name__ == "__main__":
    main()
