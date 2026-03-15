import os
import json
import typer
import pandas as pd
import numpy as np
from rich.console import Console
from rich.table import Table
from rich.panel import Panel

console = Console()

def calculate_wrestling_score(file_history, primary_author):
    """
    Measures 'Architectural Wrestling' by checking if the primary author's impact 
    stabilizes (decreases) or stays high/erratic over time.
    """
    author_commits = [c for c in file_history if c['author'] == primary_author]
    if len(author_commits) < 3:
        return 0.0, "Stable (Low Sample)"
    
    # Impact over time (older to newer)
    impacts = [c['insertions'] + c['deletions'] for c in reversed(author_commits)]
    
    # Calculate trend (slope of simple linear regression)
    x = np.arange(len(impacts))
    y = np.array(impacts)
    slope = np.polyfit(x, y, 1)[0] if len(x) > 1 else 0
    
    avg_impact = np.mean(impacts)
    
    # Rationale: Wrestling occurs when slope is >= 0 (not stabilizing) 
    # AND avg_impact is high (> 100 LOC per commit for a single file)
    if slope >= -1 and avg_impact > 100:
        return avg_impact, "[red]WRESTLING[/red]"
    elif slope < -5:
        return avg_impact, "[green]STABILIZING[/green]"
    else:
        return avg_impact, "Normal"

def treadmill_analysis(
    input_file: str = typer.Argument(..., help="The source history JSON file from collect-source")
):
    if not os.path.exists(input_file):
        console.print(f"[red]Error: File {input_file} not found.[/red]")
        return

    with open(input_file, "r") as f:
        history = json.load(f)

    df = pd.DataFrame(history)
    total_commits = len(df)
    
    # 1. CONCENTRATION (The Pareto of Churn)
    # oftware churn follows a power law. High concentration in 5% of files (the "Hotspots") 
    # is the primary predictor of bugs and technical debt.
    # Citation: Tornhill, A. (2015). "Your Code as a Crime Scene."
    all_files = []
    for files_list in df["files"]:
        all_files.extend(files_list)
    
    file_series = pd.Series(all_files)
    file_churn = file_series.value_counts()
    
    total_modifications = len(file_series)
    top_5_percent_count = max(1, int(len(file_churn) * 0.05))
    top_5_percent_mods = file_churn.head(top_5_percent_count).sum()
    concentration_ratio = (top_5_percent_mods / total_modifications) * 100
    
    # 2. CONTINUITY (The Knowledge Loss Metric)
    # Measures "Knowledge Loss" risk. A high percentage of one-off authors
    # a "Swarm" of transient contributors (agents) who lack long-term architectural context are less likely to produce maintainable code.
    # Citation: Mockus, A. (2010). "Organizational Volatility and Code Quality."
    author_counts = df["author"].value_counts()
    one_off_authors = author_counts[author_counts == 1].count()
    total_authors = len(author_counts)
    fragmentation_ratio = (one_off_authors / total_authors) * 100
    
    # 3. EFFICIENCY (Semantic vs. Structural Impact)
    # Rationale: Differentiates between surgical fixes and "Agentic Brute-Forcing". 
    # High LOC churn per commit suggests rewriting rather than refactoring.
    # Citation: Hattori, R., & Lanza, M. (2008). "On the Nature of Commits."
    df["impact"] = df["insertions"] + df["deletions"]
    avg_impact = df["impact"].mean()
    
    # This was a set of keywords I found in my personal repos of letting the bots run wild with commits
    fix_keywords = ["fix", "repair", "update", "black", "bug", "patch", "more fixes"]
    df["is_fix"] = df["subject"].str.lower().apply(lambda s: any(kw in s for kw in fix_keywords))
    fix_ratio = (df["is_fix"].sum() / total_commits) * 100

    # DISPLAY RESULTS
    console.print(Panel.fit("[bold]Structural Entropy Profile (Treadmill Forensic Audit)[/bold]", border_style="yellow"))

    # Table 1: Hotspots & Wrestling
    hot_table = Table(title="Top 10 Architectural Hotspots & Wrestling Signals")
    hot_table.add_column("File Path", style="cyan")
    hot_table.add_column("Churn", justify="right")
    hot_table.add_column("Primary Author", style="magenta")
    hot_table.add_column("Avg Impact", justify="right")
    hot_table.add_column("Status", justify="center")
    
    for file, count in file_churn.head(10).items():
        # Get history for this specific file
        file_history = [c for c in history if file in c['files']]
        # Find primary author for this file
        primary_author = pd.Series([c['author'] for c in file_history]).value_counts().index[0]
        
        avg_imp, status = calculate_wrestling_score(file_history, primary_author)
        
        hot_table.add_row(file, str(count), primary_author, f"{avg_imp:.1f}", status)
        
    console.print(hot_table)

    # Table 2: Entropy Indicators
    entropy_table = Table(title="Repository Entropy Metrics")
    entropy_table.add_column("Dimension", style="green")
    entropy_table.add_column("Metric", justify="right")
    entropy_table.add_column("Status", style="bold")
    
    conc_status = "[red]VOLATILE[/red]" if concentration_ratio > 50 else "[yellow]UNSTABLE[/yellow]" if concentration_ratio > 30 else "[green]STABLE[/green]"
    frag_status = "[red]FRAGMENTED[/red]" if fragmentation_ratio > 50 else "[yellow]TRANSIENT[/yellow]" if fragmentation_ratio > 25 else "[green]COHESIVE[/green]"
    eff_status = "[red]BRUTE-FORCE[/red]" if avg_impact > 150 else "[yellow]HEAVY[/yellow]" if avg_impact > 50 else "[green]SURGICAL[/green]"

    entropy_table.add_row("Churn Concentration", f"{concentration_ratio:.1f}%", conc_status)
    entropy_table.add_row("Knowledge Fragmentation", f"{fragmentation_ratio:.1f}%", frag_status)
    entropy_table.add_row("Commit Impact Ratio", f"{avg_impact:.1f} LOC", eff_status)
    entropy_table.add_row("Maintenance Load", f"{fix_ratio:.1f}% Fixes", "")
    
    console.print(entropy_table)

    # NARRATIVE PROFILE
    profile = f"""
    [bold underline]Forensic Profile Summary[/bold underline]
    
    * [bold]Architectural Risk:[/bold] {concentration_ratio:.1f}% of all code churn is happening in just 5% of your files.
      (Citation: Tornhill, A. 2015 - High concentration is the primary predictor of bugs).
      
    * [bold]Agency Signature:[/bold] {fragmentation_ratio:.1f}% authors are one-off contributors.
      (Citation: Mockus, A. 2010 - Fragmentation leads to knowledge loss and shallow fixes).
      
    * [bold]Treadmill Diagnosis:[/bold] The {eff_status} impact ratio ({avg_impact:.1f} LOC) indicates 
      that developers are 'Wrestling' with the codebase—rewriting instead of refactoring.
    """
    console.print(Panel(profile, title="Structural Health Verdict", border_style="red"))

def main():
    typer.run(treadmill_analysis)

if __name__ == "__main__":
    main()
