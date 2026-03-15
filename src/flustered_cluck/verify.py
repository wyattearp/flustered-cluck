import os
import json
import typer
import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()


def verify_agentic_failure(
    input_file: str = typer.Argument(
        ..., help="The clustered JSON file (e.g., clustered_issues_full_*.json)"
    ),
    embedding_file: str = typer.Option(
        None, help="The .npy embedding file associated with the input"
    ),
    similarity_threshold: float = typer.Option(
        0.85, help="Threshold for semantic 'Echo' detection"
    ),
    echo_window_days: int = typer.Option(
        7, help="Window in days to look for echoes after closure"
    ),
):
    if not os.path.exists(input_file):
        console.print(f"[red]Error: File {input_file} not found.[/red]")
        return

    # Attempt to find embedding file if not provided
    if embedding_file is None:
        # Our convention: input_file.model_name.npy
        # But clustered_issues_full_*.json came from issues_full.json
        # The .npy is likely issues_full.json.embeddinggemma_300m.npy
        base_name = input_file.replace("clustered_", "").split("_202")[0] + ".json"
        embedding_file = f"{base_name}.embeddinggemma_300m.npy"

    if not os.path.exists(embedding_file):
        console.print(
            f"[yellow]Warning: Embedding file {embedding_file} not found. Echo detection will be skipped.[/yellow]"
        )
        embeddings = None
    else:
        console.print(f"[green]Loading embeddings from {embedding_file}[/green]")
        embeddings = np.load(embedding_file)

    with open(input_file, "r") as f:
        issues = json.load(f)

    df = pd.DataFrame(issues)
    df["created_at"] = pd.to_datetime(df["created_at"])
    df["closed_at"] = pd.to_datetime(df["closed_at"])
    df["updated_at"] = pd.to_datetime(df["updated_at"])

    console.print(
        Panel.fit(
            "[bold]Verification Mode: Searching for Agentic 'Going Fast' Signatures[/bold]",
            border_style="magenta",
        )
    )

    # 1. SEARCH FOR TEMPORAL ECHOES (The "Smoking Gun")
    echo_table = Table(
        title="Detected Temporal Echoes (Shallow Fixes)", show_lines=True
    )
    echo_table.add_column("Cluster", style="cyan")
    echo_table.add_column("Closed Issue", style="white")
    echo_table.add_column("Echoed By (New Issue)", style="bold yellow")
    echo_table.add_column("Similarity", justify="right")

    echo_count = 0
    if embeddings is not None:
        clusters = df["cluster_label"].unique()
        for label in clusters:
            cluster_df = df[df["cluster_label"] == label]
            closed_issues = cluster_df[cluster_df["state"] == "closed"]

            for _, closed_row in closed_issues.iterrows():
                if pd.isna(closed_row["closed_at"]):
                    continue

                # Look for issues created AFTER this was closed
                potential_echoes = cluster_df[
                    cluster_df["created_at"] > closed_row["closed_at"]
                ]

                for _, echo_row in potential_echoes.iterrows():
                    # Calculate Cosine Similarity
                    idx_a = closed_row.name  # Assuming index matches npy
                    idx_b = echo_row.name

                    sim = cosine_similarity(
                        embeddings[idx_a].reshape(1, -1),
                        embeddings[idx_b].reshape(1, -1),
                    )[0][0]

                    if sim >= similarity_threshold:
                        echo_count += 1
                        echo_table.add_row(
                            label,
                            f"#{closed_row['number']}: {closed_row['title'][:40]}...",
                            f"#{echo_row['number']}: {echo_row['title'][:40]}...",
                            f"{sim:.2f}",
                        )

    # 2. SEARCH FOR GHOST ACTIVITY (Post-Closure Friction)
    ghost_table = Table(title="Ghost Activity (High Heat on Closed Issues)")
    ghost_table.add_column("Issue", style="cyan")
    ghost_table.add_column("Closed At")
    ghost_table.add_column("Last Activity")
    ghost_table.add_column("Comment Count", justify="right")

    ghosts = df[df["state"] == "closed"].copy()
    # Issues where updated_at is significantly after closed_at
    # (Checking if comments were added after closure)
    ghosts = ghosts[ghosts["updated_at"] > ghosts["closed_at"] + pd.Timedelta(hours=1)]
    ghosts = ghosts.sort_values(by="updated_at", ascending=False)

    for _, row in ghosts.head(10).iterrows():
        ghost_table.add_row(
            f"#{row['number']}: {row['title'][:50]}...",
            row["closed_at"].strftime("%Y-%m-%d"),
            row["updated_at"].strftime("%Y-%m-%d"),
            str(len(row.get("comments", []))),
        )

    # OUTPUT RESULTS
    if echo_count > 0:
        console.print(echo_table)
    else:
        console.print(
            "[yellow]No Temporal Echoes found (Check similarity threshold or date range).[/yellow]"
        )

    if not ghosts.empty:
        console.print(ghost_table)

    # SUMMARY ANALYSIS
    summary = f"""
    [bold underline]Final Confidence Report[/bold underline]
    
    • [bold]Temporal Echoes:[/bold] {echo_count} detected. 
      (High similarity issues appearing after 'fixes' suggest shallow agentic fixes.)
      
    • [bold]Ghost Issues:[/bold] {len(ghosts)} closed issues showing post-closure heat.
      (Community engagement on closed issues indicates unresolved systemic failure.)
      
    • [bold]Confidence Level:[/bold] {"[bold red]HIGH[/bold red]" if echo_count > 5 else "[bold yellow]MEDIUM[/bold yellow]" if echo_count > 0 else "[bold green]LOW[/bold green]"}
    """
    console.print(
        Panel(summary, title="Hypothesis: 'Going Fast' Failure", border_style="red")
    )


def main():
    typer.run(verify_agentic_failure)


if __name__ == "__main__":
    main()
