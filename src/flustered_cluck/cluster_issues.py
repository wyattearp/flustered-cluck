import os
import json
import typer
import pandas as pd
import numpy as np
from openai import OpenAI
from dotenv import load_dotenv
from sklearn.cluster import KMeans
from rich.console import Console
from rich.table import Table
from tqdm import tqdm

load_dotenv()
console = Console()

def get_embeddings(texts, client, model="embeddinggemma:300m"):
    embeddings = []
    for text in tqdm(texts, desc="Generating Embeddings"):
        # Truncate text to avoid model limits
        truncated_text = text[:8000]
        response = client.embeddings.create(input=[truncated_text], model=model)
        embeddings.append(response.data[0].embedding)
    return np.array(embeddings)

def cluster_issues(
    input_file: str = "issues.json",
    n_clusters: int = 5,
    model: str = "embeddinggemma:300m",
    llm_model: str = "nemotron-3-nano:30b",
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
        base_url=os.getenv("OPENAI_BASE_URL"),
        api_key=os.getenv("OPENAI_API_KEY")
    )

    # Prepare texts for embedding (Title + Body + Comments)
    processed_texts = []
    for issue in issues:
        text = f"Title: {issue['title']}\nBody: {issue['body']}\n"
        for comment in issue['comments']:
            text += f"Comment: {comment['body']}\n"
        processed_texts.append(text)

    # Stage A: Embedding
    console.print(f"Embedding {len(issues)} issues using [bold cyan]{model}[/bold cyan]...")
    embeddings = get_embeddings(processed_texts, client, model)

    # Stage B: Clustering
    console.print(f"Clustering into {n_clusters} groups...")
    # Handle cases where we have fewer issues than requested clusters
    actual_n_clusters = min(n_clusters, len(issues))
    if actual_n_clusters < n_clusters:
        console.print(f"[yellow]Reducing cluster count to {actual_n_clusters} due to low issue count.[/yellow]")
        
    kmeans = KMeans(n_clusters=actual_n_clusters, random_state=42, n_init=10)
    labels = kmeans.fit_predict(embeddings)

    # Group issues by cluster
    clusters = {i: [] for i in range(actual_n_clusters)}
    for idx, label in enumerate(labels):
        clusters[label].append(issues[idx])

    # Stage C: LLM Labeling
    console.print(f"Labeling clusters using [bold cyan]{llm_model}[/bold cyan]...")
    
    table = Table(title="Systemic Issue Clusters")
    table.add_column("Cluster", style="cyan")
    table.add_column("Proposed Label", style="green")
    table.add_column("Count", style="magenta")
    table.add_column("Representative Examples", style="white")

    for i in range(actual_n_clusters):
        cluster_issues_list = clusters[i]
        # Take up to 5 examples to show the LLM
        examples = "\n---\n".join([f"Issue #{is_['number']}: {is_['title']}" for is_ in cluster_issues_list[:5]])
        
        prompt = f"""
        Analyze the following GitHub issues from a cluster and provide a concise (3-5 words) label that describes the systemic problem they share.
        
        Issues:
        {examples}
        
        Label:"""
        
        try:
            response = client.chat.completions.create(
                model=llm_model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=20,
                temperature=0.3
            )
            label = response.choices[0].message.content.strip()
        except Exception as e:
            label = f"Cluster {i} (Labeling failed: {e})"

        example_titles = "\n".join([f"- {is_['title']}" for is_ in cluster_issues_list[:3]])
        table.add_row(str(i), label, str(len(cluster_issues_list)), example_titles)

    console.print(table)

def main():
    typer.run(cluster_issues)

if __name__ == "__main__":
    main()
