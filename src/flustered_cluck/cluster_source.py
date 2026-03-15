import os
import subprocess
import json
import typer
import numpy as np
from datetime import datetime
from openai import OpenAI
from dotenv import load_dotenv
from sklearn.cluster import KMeans
from rich.console import Console
from rich.table import Table
from tqdm import tqdm

load_dotenv()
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


def get_embeddings(texts, client, model="embeddinggemma:300m", cache_path=None):
    if cache_path and os.path.exists(cache_path):
        try:
            cached_data = np.load(cache_path)
            if len(cached_data) == len(texts):
                console.print(
                    f"[green]Loading cached embeddings from {cache_path}[/green]"
                )
                return cached_data
            else:
                console.print(
                    f"[yellow]Cache size mismatch ({len(cached_data)} vs {len(texts)}). Regenerating...[/yellow]"
                )
        except Exception as e:
            console.print(
                f"[yellow]Failed to load cache: {e}. Regenerating...[/yellow]"
            )

    embeddings = []
    for text in tqdm(texts, desc="Generating Embeddings"):
        truncated_text = text[:8000]
        try:
            response = client.embeddings.create(input=[truncated_text], model=model)
            embeddings.append(response.data[0].embedding)
        except Exception as e:
            console.print(
                f"[yellow]Warning: Failed to embed text: {e}. Using zero vector.[/yellow]"
            )
            embeddings.append([0.0] * 1024)

    arr = np.array(embeddings)
    if cache_path:
        np.save(cache_path, arr)
        console.print(f"[blue]Embeddings cached to {cache_path}[/blue]")
    return arr


def cluster_source(
    repo_path: str = typer.Argument(..., help="Path to the local git repository"),
    input_file: str = typer.Argument(..., help="The source history JSON file"),
    n_clusters: int = 10,
    model: str = "embeddinggemma:300m",
    llm_model: str = "mistral-small:24b",
    output_file: str = None,
):
    if not os.path.exists(input_file):
        console.print(f"[red]Error: Input file '{input_file}' not found.[/red]")
        return

    if not os.path.exists(os.path.join(repo_path, ".git")):
        console.print(f"[red]Error: {repo_path} is not a git repository.[/red]")
        return

    with open(input_file, "r") as f:
        history = json.load(f)

    if not history:
        console.print("[yellow]No history to cluster.[/yellow]")
        return

    client = OpenAI(
        base_url=os.getenv("OPENAI_BASE_URL"), api_key=os.getenv("OPENAI_API_KEY")
    )

    # Prepare texts for embedding (Commit Msg + Diffs)
    processed_texts = []
    console.print(f"Fetching diffs for {len(history)} commits...")
    for commit in tqdm(history, desc="Processing Diffs"):
        diff = run_git_command(["show", "--format=", commit["hash"]], repo_path)
        diff_summary = diff[:4000]
        text = f"Subject: {commit['subject']}\nFiles: {', '.join(commit['files'][:10])}\nDiff:\n{diff_summary}"
        processed_texts.append(text)

    # Stage A: Embedding
    cache_path = f"{input_file}.diff_aware.{model.replace(':', '_')}.npy"
    embeddings = get_embeddings(processed_texts, client, model, cache_path)

    # Stage B: Clustering (FIXED: Ensure n_clusters <= n_samples)
    actual_n_clusters = min(n_clusters, len(history))
    if actual_n_clusters < n_clusters:
        console.print(
            f"[yellow]Reducing cluster count to {actual_n_clusters} (cannot exceed commit count).[/yellow]"
        )

    console.print(f"Clustering into {actual_n_clusters} structural intent groups...")
    kmeans = KMeans(n_clusters=actual_n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(embeddings)

    # Group commits by cluster
    clusters = {i: [] for i in range(actual_n_clusters)}
    for idx, label in enumerate(labels):
        clusters[label].append(history[idx])
        history[idx]["cluster_id"] = int(label)

    # Stage C: LLM Labeling
    console.print(
        f"Labeling structural intent groups using [bold cyan]{llm_model}[/bold cyan]..."
    )

    table = Table(
        title="Structural Intent Clusters (Logic Workstreams)", show_lines=True
    )
    table.add_column("Cluster", style="cyan", justify="center")
    table.add_column("Structural Intent Label", style="green", width=30)
    table.add_column("Commits", style="magenta", justify="right")
    table.add_column("Representative Logic Changes", style="white")

    cluster_labels = {}

    for i in range(actual_n_clusters):
        cluster_commits = clusters[i]
        examples = []
        for c in cluster_commits[:5]:
            diff_stat = run_git_command(
                ["show", "--format=", "--shortstat", c["hash"]], repo_path
            )[:1000]
            examples.append(f"Msg: {c['subject']}\nChanges:\n{diff_stat}")

        examples_for_llm = "\n---\n".join(examples)
        prompt = f"""You are a principal architect. Analyze these code changes and provide a 3-5 word label for the logical pattern they represent.
Return ONLY the label. No preamble.

COMMITS:
{examples_for_llm}

LOGIC PATTERN:"""

        try:
            response = client.chat.completions.create(
                model=llm_model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=100,
                temperature=0.0,
            )

            label = response.choices[0].message.content.strip()
            # FIX: Fallback for reasoning models like Qwen
            if not label:
                msg_dict = response.choices[0].message.model_dump()
                if "reasoning" in msg_dict and msg_dict["reasoning"]:
                    label = "Reasoning Response (Check Model Output)"
                else:
                    label = f"Cluster {i}"

            label = label.split("\n")[0].strip(' "')
        except Exception:
            label = f"Pattern {i}"

        cluster_labels[i] = label
        example_msgs = "\n\n".join(
            [f"• {c['subject'][:60]}" for c in cluster_commits[:3]]
        )
        table.add_row(str(i), label, str(len(cluster_commits)), example_msgs)

    console.print(table)

    # Persist
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%dT%H%M%S")
        input_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = f"clustered_diffs_{input_name}_{timestamp}.json"

    for commit in history:
        commit["cluster_label"] = cluster_labels.get(commit.get("cluster_id"))

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(history, f, indent=2)

    console.print(
        f"\n[green]Clustered structural history saved to '{output_file}'[/green]"
    )


def main():
    typer.run(cluster_source)


if __name__ == "__main__":
    main()
