import os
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
        # Truncate text to avoid model limits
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


def cluster_issues(
    input_file: str = typer.Argument(..., help="The input JSON file"),
    n_clusters: int = 5,
    model: str = "embeddinggemma:300m",
    llm_model: str = "mistral-small:24b",
    output_file: str = None,
):
    if not os.path.exists(input_file):
        console.print(f"[red]Error: Input file '{input_file}' not found.[/red]")
        return

    with open(input_file, "r") as f:
        issues = json.load(f)

    if not issues:
        console.print("[yellow]No issues to cluster.[/yellow]")
        return

    client = OpenAI(
        base_url=os.getenv("OPENAI_BASE_URL"), api_key=os.getenv("OPENAI_API_KEY")
    )

    # Prepare texts for embedding (Title + Body + Comments)
    processed_texts = []
    for issue in issues:
        text = f"Title: {issue['title']}\nBody: {issue['body']}\n"
        for comment in issue["comments"]:
            text += f"Comment: {comment['body']}\n"
        processed_texts.append(text)

    # Stage A: Embedding with Cache
    cache_path = f"{input_file}.{model.replace(':', '_')}.npy"
    embeddings = get_embeddings(processed_texts, client, model, cache_path)

    # Stage B: Clustering
    console.print(f"Clustering into {n_clusters} groups...")
    actual_n_clusters = min(n_clusters, len(issues))
    if actual_n_clusters < n_clusters:
        console.print(
            f"[yellow]Reducing cluster count to {actual_n_clusters} (cannot exceed sample count).[/yellow]"
        )

    kmeans = KMeans(n_clusters=actual_n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(embeddings)

    # Group issues by cluster
    clusters = {i: [] for i in range(actual_n_clusters)}
    for idx, label in enumerate(labels):
        clusters[label].append(issues[idx])
        issues[idx]["cluster_id"] = int(label)

    # Stage C: LLM Labeling
    console.print(f"Labeling clusters using [bold cyan]{llm_model}[/bold cyan]...")

    table = Table(title="Systemic Issue Clusters", show_lines=True)
    table.add_column("Cluster", style="cyan", justify="center")
    table.add_column("Proposed Label", style="green", width=30)
    table.add_column("Count", style="magenta", justify="right")
    table.add_column("Representative Examples", style="white")

    cluster_labels = {}

    for i in range(actual_n_clusters):
        cluster_issues_list = clusters[i]
        examples_for_llm = "\n---\n".join(
            [
                f"Issue #{is_['number']}: {is_['title']}\n{is_['body'][:200]}..."
                for is_ in cluster_issues_list[:5]
            ]
        )

        prompt = f"""As a senior engineer, provide a 3-5 word technical category name for these GitHub issues.
Return ONLY the category name. No quotes, no preamble.

ISSUES:
{examples_for_llm}

CATEGORY NAME:"""

        try:
            response = client.chat.completions.create(
                model=llm_model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=100,
                temperature=0.0,
            )

            label = response.choices[0].message.content.strip()
            if not label:
                msg_dict = response.choices[0].message.model_dump()
                if "reasoning" in msg_dict and msg_dict["reasoning"]:
                    label = "Reasoning Response (Check Model Output)"
                else:
                    label = f"Cluster {i}"

            label = label.split("\n")[0].strip(' "')
            label = label.replace("Category Name:", "").replace("Category:", "").strip()

        except Exception as e:
            console.print(f"[dim red]Labeling failed for cluster {i}: {e}[/dim red]")
            label = f"Cluster {i}"

        cluster_labels[i] = label
        example_titles = "\n\n".join(
            [f"• #{is_['number']}: {is_['title']}" for is_ in cluster_issues_list[:3]]
        )
        table.add_row(str(i), label, str(len(cluster_issues_list)), example_titles)

    console.print(table)

    # Persist
    if output_file is None:
        timestamp = datetime.now().strftime("%Y%m%dT%H%M%S")
        input_name = os.path.splitext(os.path.basename(input_file))[0]
        output_file = f"clustered_{input_name}_{timestamp}.json"

    for issue in issues:
        issue["cluster_label"] = cluster_labels.get(issue.get("cluster_id"))

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(issues, f, indent=2)

    console.print(f"\n[green]Clustered data saved to '{output_file}'[/green]")


def main():
    typer.run(cluster_issues)


if __name__ == "__main__":
    main()
