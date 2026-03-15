import os
import json
import typer
import re
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from .dashboard import calculate_bot_score

console = Console()


def inspect_cluster(
    input_file: str = typer.Argument(..., help="The clustered JSON file"),
    cluster_label: str = typer.Argument(
        ..., help="The label of the cluster to inspect"
    ),
    top_n: int = typer.Option(10, help="Number of top aigenic issues to show"),
):
    if not os.path.exists(input_file):
        console.print(f"[red]File not found: {input_file}[/red]")
        return

    with open(input_file, "r") as f:
        issues = json.load(f)

    # Filter by cluster
    cluster_issues = [i for i in issues if i.get("cluster_label") == cluster_label]

    if not cluster_issues:
        # Try case-insensitive and partial matching if no exact match
        cluster_issues = [
            i
            for i in issues
            if cluster_label.lower() in (i.get("cluster_label") or "").lower()
        ]
        if cluster_issues:
            actual_label = cluster_issues[0].get("cluster_label")
            console.print(
                f"[yellow]No exact match for '{cluster_label}'. Inspecting '{actual_label}' instead.[/yellow]"
            )
        else:
            console.print(
                f"[red]No issues found for cluster label: {cluster_label}[/red]"
            )
            return

    # Calculate scores and store evidence
    scored_issues = []
    for issue in cluster_issues:
        score = calculate_bot_score(issue)

        # Track which evidence was found
        evidence = []
        body = issue.get("body", "") or ""
        title = issue.get("title", "") or ""

        if re.search(
            r"reproduction steps|expected behavior|actual behavior", body, re.IGNORECASE
        ):
            evidence.append("Template")
        if re.search(r"\[(\w+)\]\s*\[\1\]|(\w+):\s*\1:", title, re.IGNORECASE):
            evidence.append("Glitched Title")
        if re.search(
            r"automatically generated|automated issue|created via", body, re.IGNORECASE
        ):
            evidence.append("Automation Mention")
        if (body.count("```") // 2) >= 3:
            evidence.append("High Code Density")

        scored_issues.append(
            {
                "issue": issue,
                "score": score,
                "evidence": ", ".join(evidence) if evidence else "None",
            }
        )

    # Sort by score descending
    scored_issues.sort(key=lambda x: x["score"], reverse=True)

    console.print(
        Panel.fit(
            f"[bold]Inspection: {cluster_label}[/bold]\nTotal Issues: {len(cluster_issues)}",
            border_style="green",
        )
    )

    # Table 1: Top Suspects
    table = Table(title=f"Top {top_n} Suspects for Agenic Submission", show_lines=True)
    table.add_column("Score", style="bold red", justify="right")
    table.add_column("Issue", style="cyan")
    table.add_column("Evidence Found", style="magenta")
    table.add_column("Comments", justify="right")

    for item in scored_issues[:top_n]:
        issue = item["issue"]
        table.add_row(
            str(item["score"]),
            f"#{issue['number']}: {issue['title']}",
            item["evidence"],
            str(len(issue.get("comments", []))),
        )

    console.print(table)

    # Table 2: Metadata stats
    stats_table = Table(title="Cluster Agenic Statistics")
    stats_table.add_column("Metric", style="green")
    stats_table.add_column("Value", justify="right")

    avg_score = sum(i["score"] for i in scored_issues) / len(scored_issues)
    zero_comment_pct = (
        len([i for i in cluster_issues if len(i.get("comments", [])) == 0])
        / len(cluster_issues)
    ) * 100

    stats_table.add_row("Average Agenic Score", f"{avg_score:.2f}")
    stats_table.add_row("Issues with 0 Comments (%)", f"{zero_comment_pct:.1f}%")
    stats_table.add_row("Total Issues", str(len(cluster_issues)))

    console.print(stats_table)


def main():
    typer.run(inspect_cluster)


if __name__ == "__main__":
    main()
