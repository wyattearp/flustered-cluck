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
    input_file: str = typer.Argument(..., help="The clustered JSON file"),
    embedding_file: str = typer.Option(None, help="The .npy embedding file"),
    similarity_threshold: float = typer.Option(
        0.85, help="Similarity threshold for echoes"
    ),
    echo_window_days: int = typer.Option(14, help="Window in days to look for echoes"),
):
    if not os.path.exists(input_file):
        console.print(f"[red]Error: File {input_file} not found.[/red]")
        return

    with open(input_file, "r") as f:
        data = json.load(f)

    if not data:
        return

    # Detect Mode
    mode = "source" if "hash" in data[0] or "subject" in data[0] else "issue"

    # Resolve Embedding File
    if embedding_file is None:
        # Try to find the associated .npy
        # Source diff-aware: input_file.diff_aware.model.npy
        # Issue: input_file.model.npy
        if mode == "source":
            # Strip timestamp and 'clustered_diffs_' to find base
            base = input_file.replace("clustered_diffs_", "").split("_202")[0] + ".json"
            embedding_file = f"{base}.diff_aware.embeddinggemma_300m.npy"
        else:
            base = input_file.replace("clustered_", "").split("_202")[0] + ".json"
            embedding_file = f"{base}.embeddinggemma_300m.npy"

    if not os.path.exists(embedding_file):
        console.print(
            f"[yellow]Warning: Embedding file {embedding_file} not found. Skipping echo detection.[/yellow]"
        )
        embeddings = None
    else:
        console.print(f"[green]Loading embeddings from {embedding_file}[/green]")
        embeddings = np.load(embedding_file)

    df = pd.DataFrame(data)

    if mode == "issue":
        df["created_at"] = pd.to_datetime(df["created_at"])
        df["closed_at"] = pd.to_datetime(df.get("closed_at"))
        df["updated_at"] = pd.to_datetime(df.get("updated_at"))
    else:
        df["created_at"] = pd.to_datetime(df["timestamp"], unit="s")
        # For commits, we treat every commit as a 'potential fix' that might be echoed
        df["closed_at"] = df["created_at"]

    console.print(
        Panel.fit(
            f"[bold]Verification Mode: {mode.upper()} Mode - 'Going Fast' Analysis[/bold]",
            border_style="magenta",
        )
    )

    echo_table = Table(
        title=f"Detected {mode.capitalize()} Echoes (The Treadmill)", show_lines=True
    )
    echo_table.add_column("Cluster", style="cyan")
    echo_table.add_column("Original", style="white")
    echo_table.add_column("Echo (Recent)", style="bold yellow")
    echo_table.add_column("Similarity", justify="right")

    echo_count = 0
    if embeddings is not None:
        clusters = df["cluster_label"].unique()
        for label in clusters:
            cluster_df = df[df["cluster_label"] == label]

            # Sort by time
            cluster_df = cluster_df.sort_values("created_at")

            # Compare each item to future items in the same cluster
            rows = cluster_df.to_dict("records")
            indices = cluster_df.index.tolist()

            for i in range(len(rows)):
                for j in range(i + 1, len(rows)):
                    # Time window check
                    delta = rows[j]["created_at"] - rows[i]["created_at"]
                    if delta.days > echo_window_days:
                        break  # Too far apart

                    # Semantic check
                    sim = cosine_similarity(
                        embeddings[indices[i]].reshape(1, -1),
                        embeddings[indices[j]].reshape(1, -1),
                    )[0][0]

                    if sim >= similarity_threshold:
                        echo_count += 1
                        orig_txt = rows[i].get("title") or rows[i].get("subject")
                        echo_txt = rows[j].get("title") or rows[j].get("subject")
                        echo_table.add_row(
                            label,
                            f"{orig_txt[:40]}...",
                            f"{echo_txt[:40]}...",
                            f"{sim:.2f}",
                        )
                        break  # Only count first echo for simplicity

    if echo_count > 0:
        console.print(echo_table)
    else:
        console.print("[yellow]No semantic echoes found in this snapshot.[/yellow]")

    # SUMMARY
    summary = f"""
    [bold underline]Final Verification Report ({mode.upper()})[/bold underline]
    
    • [bold]Temporal Echoes:[/bold] {echo_count} detected. 
      (Clusters of high-similarity work appearing in short windows.)
      
    • [bold]Treadmill Probability:[/bold] {"[bold red]HIGH[/bold red]" if echo_count > 10 else "[bold yellow]MEDIUM[/bold yellow]" if echo_count > 0 else "[bold green]LOW[/bold green]"}
    """
    console.print(Panel(summary, title="Hypothesis Verdict", border_style="red"))


def main():
    typer.run(verify_agentic_failure)


if __name__ == "__main__":
    main()
