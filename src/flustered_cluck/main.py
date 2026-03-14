import typer
from .collect_repo_issues import collect_repo_issues as collect_issues_cmd
from .cluster_issues import cluster_issues as cluster_issues_cmd
from .dashboard import dashboard as dashboard_cmd
from typing import List

app = typer.Typer(help="Flustered Cluck: A tool to scan and cluster GitHub repository issues.")

@app.command()
def collect(
    repo_name: str = typer.Argument(..., help="The full repository name (e.g., 'anthropic/claude-code')"),
    output_file: str = typer.Option(None, help="The output JSON file"),
    limit: int = typer.Option(100, help="Limit the number of issues to fetch"),
    state: str = typer.Option("all", help="Issue state (open, closed, or all)"),
):
    """Fetch issues and comments from a GitHub repository."""
    collect_issues_cmd(repo_name=repo_name, output_file=output_file, limit=limit, state=state)

@app.command()
def cluster(
    input_file: str = typer.Argument(..., help="The input JSON file"),
    n_clusters: int = typer.Option(5, help="Number of clusters to create"),
    model: str = typer.Option("embeddinggemma:300m", help="The embedding model to use"),
    llm_model: str = typer.Option("mistral-small:24b", help="The LLM model for labeling"),
):
    """Cluster collected issues and label systemic patterns using an LLM."""
    cluster_issues_cmd(input_file=input_file, n_clusters=n_clusters, model=model, llm_model=llm_model)

@app.command()
def dashboard(
    files: List[str] = typer.Argument(..., help="One or more clustered_*.json files to analyze")
):
    """Display a strategic dashboard of systemic issues, bot noise, and trends."""
    dashboard_cmd(files=files)

if __name__ == "__main__":
    app()
