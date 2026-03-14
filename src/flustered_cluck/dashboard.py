import os
import json
import typer
import re
import pandas as pd
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.columns import Columns
from rich.text import Text
from typing import List, Optional

console = Console()

def calculate_bot_score(issue):
    """Refined heuristic to detect potential AI agent noise."""
    score = 0
    body = issue.get('body', '') or ""
    title = issue.get('title', '') or ""
    
    # 1. Template Obedience (Case-Insensitive Regex)
    markers = [
        r"reproduction steps", r"expected behavior", r"actual behavior",
        r"environment information", r"steps to reproduce", r"system info",
        r"### description", r"### motivation", r"context window", r"model version"
    ]
    for marker in markers:
        if re.search(marker, body, re.IGNORECASE):
            score += 10
            
    # 2. Programmatic Redundancy (Looking for ANY duplicated words in brackets/colon)
    # Matches [BUG] [BUG] or BUG: BUG:
    if re.search(r'\[(\w+)\]\s*\[\1\]', title, re.IGNORECASE) or re.search(r'(\w+):\s*\1:', title, re.IGNORECASE):
        score += 25
        
    # 3. Mention of automation
    if re.search(r"automatically generated|automated issue|created via", body, re.IGNORECASE):
        score += 50
        
    # 4. High code density (Corrected math: 2 sets of ``` = 1 block)
    num_blocks = body.count('```') // 2
    if num_blocks >= 3:
        score += 15
    if num_blocks >= 6:
        score += 20 # Extra weight for very log-heavy reports
        
    return score

def get_feature_anchor(label):
    """Map clusters to architectural anchors."""
    label = label.lower()
    anchors = {
        "Agent Logic": ["logic", "hallucination", "reasoning", "model", "context", "alias", "prompt"],
        "Permissions": ["permission", "auth", "access", "restricted", "approve", "guardrail"],
        "Environment": ["windows", "mac", "linux", "installation", "setup", "mcp", "path", "binary", "extension"],
        "Git/VCS": ["git", "worktree", "branch", "commit", "repo", "merge", "diff"],
        "UI/UX": ["tui", "statusline", "display", "cli", "keybinding", "toggle", "terminal"],
        "Performance": ["memory", "leak", "cpu", "thermal", "crash", "oome", "slow", "resource"],
        "Voice/Media": ["voice", "audio", "speech", "websocket", "dictation"]
    }
    
    for anchor, keywords in anchors.items():
        if any(kw in label for kw in keywords):
            return anchor
    return "Core/Other"

def dashboard(
    files: List[str] = typer.Argument(..., help="One or more clustered_*.json files to analyze")
):
    all_snapshots = []
    
    for file in files:
        if not os.path.exists(file):
            console.print(f"[red]File not found: {file}[/red]")
            continue
            
        with open(file, "r") as f:
            data = json.load(f)
            # Try to extract timestamp from filename
            try:
                # Expecting format clustered_issues_YYYYMMDDTHHMMSS.json
                match = re.search(r'(\d{8}T\d{6})', file)
                if match:
                    dt = datetime.strptime(match.group(1), "%Y%m%dT%H%M%S")
                else:
                    dt = datetime.fromtimestamp(os.path.getmtime(file))
            except:
                dt = datetime.fromtimestamp(os.path.getmtime(file))
                
            all_snapshots.append({
                "date": dt,
                "issues": data,
                "filename": file
            })

    if not all_snapshots:
        return

    # Sort by date
    all_snapshots.sort(key=lambda x: x['date'])
    latest = all_snapshots[-1]
    
    # 1. BOT NOISE ANALYSIS
    bot_table = Table(title="Synthetic Noise Analysis (Top Bot-Heavy Clusters)", show_lines=True)
    bot_table.add_column("Cluster Label", style="cyan")
    bot_table.add_column("Avg Bot Score", justify="right")
    bot_table.add_column("Bot Risk", style="bold red")

    cluster_stats = {}
    for issue in latest['issues']:
        c_label = issue.get('cluster_label', 'Unknown')
        if c_label not in cluster_stats:
            cluster_stats[c_label] = {"scores": [], "count": 0}
        
        score = calculate_bot_score(issue)
        cluster_stats[c_label]["scores"].append(score)
        cluster_stats[c_label]["count"] += 1

    ranked_clusters = []
    for label, stats in cluster_stats.items():
        avg = sum(stats['scores']) / stats['count']
        risk = "High" if avg > 40 else "Medium" if avg > 20 else "Low"
        ranked_clusters.append((label, avg, risk, stats['count']))
    
    ranked_clusters.sort(key=lambda x: x[1], reverse=True)
    for label, avg, risk, count in ranked_clusters[:5]:
        bot_table.add_row(label, f"{avg:.1f}", risk)

    # 2. FEATURE ANCHOR DISTRIBUTION
    anchor_stats = {}
    for issue in latest['issues']:
        anchor = get_feature_anchor(issue.get('cluster_label', 'Unknown'))
        anchor_stats[anchor] = anchor_stats.get(anchor, 0) + 1

    anchor_table = Table(title="Architectural Friction Anchors")
    anchor_table.add_column("Feature Area", style="green")
    anchor_table.add_column("Issue Count", justify="right")
    anchor_table.add_column("% of Total", justify="right")
    
    total = len(latest['issues'])
    sorted_anchors = sorted(anchor_stats.items(), key=lambda x: x[1], reverse=True)
    for area, count in sorted_anchors:
        pct = (count / total) * 100
        anchor_table.add_row(area, str(count), f"{pct:.1f}%")

    # 3. ZOMBIE & TREND DETECTION
    trend_panel = None
    if len(all_snapshots) > 1:
        trend_table = Table(title="Systemic Velocity (Multi-Snapshot)")
        trend_table.add_column("Cluster Label", style="cyan")
        trend_table.add_column("Previous Count", justify="right")
        trend_table.add_column("Current Count", justify="right")
        trend_table.add_column("Velocity", style="bold")
        
        prev = all_snapshots[-2]
        prev_counts = {}
        for issue in prev['issues']:
            l = issue.get('cluster_label', 'Unknown')
            prev_counts[l] = prev_counts.get(l, 0) + 1
            
        curr_counts = {}
        for issue in latest['issues']:
            l = issue.get('cluster_label', 'Unknown')
            curr_counts[l] = curr_counts.get(l, 0) + 1
            
        for label, count in curr_counts.items():
            p_count = prev_counts.get(label, 0)
            diff = count - p_count
            velocity = f"+{diff}" if diff > 0 else str(diff)
            color = "red" if diff > 0 else "green" if diff < 0 else "white"
            trend_table.add_row(label, str(p_count), str(count), Text(velocity, style=color))
        trend_panel = trend_table

    # RENDER
    console.print(Panel.fit(f"[bold]Flustered Cluck Strategic Dashboard[/bold]\nSnapshot: {latest['filename']}\nTotal Issues: {len(latest['issues'])}", border_style="blue"))
    
    col1 = bot_table
    col2 = anchor_table
    
    console.print(Columns([col1, col2]))
    if trend_panel:
        console.print(trend_panel)

def main():
    typer.run(dashboard)

if __name__ == "__main__":
    main()
