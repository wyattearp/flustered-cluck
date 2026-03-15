import typer
from .collect_repo_issues import collect_repo_issues as collect_issues_cmd
from .cluster_issues import cluster_issues as cluster_issues_cmd
from .dashboard import dashboard as dashboard_cmd
from .inspect import inspect_cluster as inspect_cmd
from .verify import verify_agentic_failure as verify_cmd
from .collect_source import collect_source_history as collect_source_cmd
from .treadmill_code import treadmill_analysis as treadmill_code_cmd
from .cluster_source import cluster_source as cluster_source_cmd
from typing import List

app = typer.Typer(
    help="Flustered Cluck: A tool to scan and cluster data from GitHub repository."
)


@app.command()
def collect(
    repo_name: str = typer.Argument(
        ..., help="The full repository name (e.g., 'anthropic/claude-code')"
    ),
    output_file: str = typer.Option(None, help="The output JSON file"),
    limit: int = typer.Option(100, help="Limit the number of issues to fetch"),
    state: str = typer.Option("all", help="Issue state (open, closed, or all)"),
):
    """Fetch issues and comments from a GitHub repository."""
    collect_issues_cmd(
        repo_name=repo_name, output_file=output_file, limit=limit, state=state
    )


@app.command(name="cluster-issues")
def cluster_issues(
    input_file: str = typer.Argument(..., help="The input JSON file"),
    n_clusters: int = typer.Option(5, help="Number of clusters to create"),
    model: str = typer.Option("embeddinggemma:300m", help="The embedding model to use"),
    llm_model: str = typer.Option(
        "mistral-small:24b", help="The LLM model for labeling"
    ),
):
    """Cluster collected issues and label systemic patterns using an LLM."""
    cluster_issues_cmd(
        input_file=input_file, n_clusters=n_clusters, model=model, llm_model=llm_model
    )


@app.command()
def dashboard(
    files: List[str] = typer.Argument(
        ..., help="One or more clustered_*.json files to analyze"
    )
):
    """Display a strategic dashboard of systemic issues, bot noise, and trends."""
    dashboard_cmd(files=files)


@app.command()
def inspect(
    input_file: str = typer.Argument(..., help="The clustered JSON file"),
    cluster_label: str = typer.Argument(
        ..., help="The label of the cluster to inspect"
    ),
    top_n: int = typer.Option(10, help="Number of top aigenic issues to show"),
):
    """Drill down into a specific cluster to identify 'Agenic Submission' drivers."""
    inspect_cmd(input_file=input_file, cluster_label=cluster_label, top_n=top_n)


@app.command()
def verify(
    input_file: str = typer.Argument(..., help="The clustered JSON file"),
    embedding_file: str = typer.Option(None, help="The .npy embedding file"),
    similarity_threshold: float = typer.Option(
        0.85, help="Threshold for semantic 'Echo' detection"
    ),
):
    """Search for 'Going Fast' signatures like Temporal Echoes and Ghost Activity."""
    verify_cmd(
        input_file=input_file,
        embedding_file=embedding_file,
        similarity_threshold=similarity_threshold,
    )


@app.command()
def collect_source(
    repo_path: str = typer.Argument(..., help="Path to the local git repository"),
    output_file: str = typer.Option("source_history.json", help="Output JSON file"),
    limit: int = typer.Option(500, help="Limit the number of commits to analyze"),
):
    """Mine git history for churn and author patterns."""
    collect_source_cmd(repo_path=repo_path, output_file=output_file, limit=limit)


@app.command()
def treadmill_code(
    input_file: str = typer.Argument(..., help="The source history JSON file")
):
    """Analyze source code for 'Agentic Decay' signatures."""
    treadmill_code_cmd(input_file=input_file)


@app.command()
def cluster_source(
    repo_path: str = typer.Argument(..., help="Path to the local git repository"),
    input_file: str = typer.Argument(..., help="The source history JSON file"),
    n_clusters: int = typer.Option(10, help="Number of clusters to create"),
    model: str = typer.Option("embeddinggemma:300m", help="The embedding model to use"),
    llm_model: str = typer.Option(
        "mistral-small:24b", help="The LLM model for labeling"
    ),
):
    """Cluster git history to find 'Developer Intent' workstreams."""
    cluster_source_cmd(
        repo_path=repo_path,
        input_file=input_file,
        n_clusters=n_clusters,
        model=model,
        llm_model=llm_model,
    )


if __name__ == "__main__":
    app()
