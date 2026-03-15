# Flustered Cluck

I originally came across this thought when my friends kept saying that more and more recent updates of `claude-code` were continuing to have degraded performance over the past few weeks (2026-02-22 thru 2026-03-14).
The generalized hypothesis that I think we all *feel* as engineers is that **over-reliance on agentic software creation ("Going Fast") leads to systemic fragility.** ... but that's not how good engineering works.
There needs to be something that at least pretends to be a metric, the gut feel is a good guide - but it's not an absolute.
The challenge is that while `claude-code` does have an open source repo, it's really just issue tracking so there's no way to map closed/fixed issues based on just their releases page (issues just seem to "get closed whenever").
Now as an engineering practice, that sucks - but also, I get it - there's over 5,000 open issues, most of which have at least 3 duplicates on them so dealing with this *should* be possible but clearly isn't because the linkage to their actual code this isn't something that's tractable by those of us on the outside.

That being said, I did what any good engineer with literally no time on their hands has and went to an AI to do my bidding and this is the result.

`flustered-cluck` is an experiment Gemini and I cooked up to identify systemic failures in software projects. I'm not sure if it's right, but here we are.
It operates in two modes:

* Digging through GitHub Issues
* Digging through Git History

## Theory
Since we don't have access to the code or tracking, we instead rely on the issue and some LLM embeddings.
Keeping in mind that we're relying on LLMs to "guess" the answers here, we've already got some marks against us; however, we'll take that *gut feel* and see if it matches the LLM's output so we can have a level of confidence that we're at least on the right track.
There's basically two metrics we're going to try to track our *gut feel* on:

1. **Echoes** - Gemini named this "Temporal Echos" after a lot of back and forth of gemini asking me what the meat-space thought was a good way to measure this - essentially we're seeing "the same problem" appear multiple times across multiple issues. Claude-code's repo already kind of tracks this, but the intent here is to take a bigger view of the repo to see if there is a "thrash" on similar issues. This would potentially indicate that code supporting these issues is a "hotspot" of activity [^1].
2. **Post-Closure Activity** - Gemini named this "Ghost Activity" - but it's the same thing as seeing an issue as seeing team members mark something as "fixed" but then there's a whole bunch of traffic afterwards about how the fix probably doesn't address it.
Looking around the internet, there's actually another bit of research on this [^2] which aligns with the *gut feel* assessment of agentic codes doesn't have the same grasp of the the code base.

In the event that we have source, we can try a little more 'tactical' approach - this was more for my own sanity on some repos that I know are 99% agentic code bases (stuff gemini has written for me) and repos that haven't even seen an agent (old stuff that was all my bad coding).

## Results
I've only experimented with `claude-code` (which I suspect is mostly agentically handled) and `curl` which has a pretty deft view of AI slop being added to their code base [^3].
To check myself, I additionally attempted to verify this approach on some local repos I had actual access to, these instead used the source base version and then clustering to allow us to understand if this approach even makes sense (again, I'm still not sure - but hey - data).

> **NOTE**: I did my tests running `embeddinggemma:300m` and `qwen3.5:35b` for everything here

### Review of `claude-code`

Commands used:
```
uv run collect-repo-issues anthropics/claude-code --limit 3000
```

### Review of `curl`
```
uv run collect-repo-issues curl/curl --limit 3000
```

### Review of `flustered-cluck`
Of course, what would a tool be without running it on itself? Naturally, I had to add some more commits to be able to try and get the same number of clusters.

Commands used:
```
uv run collect-source . --output-file source_history_fc.json
uv run cluster-source . source_history_fc.json --n-clusters 10 # I don't have enough commits for 10 clusters
uv run verify clustered_diffs_source_history_fc_20260315T152703.json
uv run treadmill-code research/source_history_fc.json

Fetching diffs for 10 commits...
Processing Diffs: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 10/10 [00:00<00:00, 359.80it/s]
Cache size mismatch (7 vs 10). Regenerating...
Generating Embeddings: 100%|██████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████████| 10/10 [00:51<00:00,  5.18s/it]
Embeddings cached to research/source_history_fc.json.diff_aware.embeddinggemma_300m.npy
Clustering into 10 structural intent groups...
Labeling structural intent groups using mistral-small:24b...
                                   Structural Intent Clusters (Logic Workstreams)                                   
┏━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Cluster ┃ Structural Intent Label        ┃ Commits ┃ Representative Logic Changes                                ┃
┡━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│    0    │ Dependency Management          │       1 │ • adding in the lock file after a few test runs             │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    1    │ Incremental Development        │       1 │ • pass at a mostly full pipline                             │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    2    │ Text Correction                │       1 │ • spelling / grammar                                        │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    3    │ Documentation Update           │       1 │ • adding more details to readme                             │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    4    │ Temporary Storage              │       1 │ • stashing my notes                                         │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    5    │ Incremental Development        │       1 │ • more analyis passes - still not sure about this           │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    6    │ Incremental Development        │       1 │ • guess i need more commits to do this at the nubmer i want │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    7    │ Initial Setup                  │       1 │ • basics                                                    │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    8    │ Documentation Enhancement      │       1 │ • more notes on what i think                                │
├─────────┼────────────────────────────────┼─────────┼─────────────────────────────────────────────────────────────┤
│    9    │ Data Ingestion                 │       1 │ • first pass at clustering data                             │
└─────────┴────────────────────────────────┴─────────┴─────────────────────────────────────────────────────────────┘

Clustered structural history saved to 'clustered_diffs_source_history_fc_20260315T160543.json'

Loading embeddings from ./research/source_history_fc.json.diff_aware.embeddinggemma_300m.npy
╭────────────────────────────────────────────────────────╮
│ Verification Mode: SOURCE Mode - 'Going Fast' Analysis │
╰────────────────────────────────────────────────────────╯
                                         Detected Source Echoes (The Treadmill)                                          
┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Cluster                 ┃ Original                         ┃ Echo (Recent)                               ┃ Similarity ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Incremental Development │ pass at a mostly full pipline... │ more analyis passes - still not sure abo... │       0.89 │
└─────────────────────────┴──────────────────────────────────┴─────────────────────────────────────────────┴────────────┘
╭──────────────────────────────── Hypothesis Verdict ───────────────────────────────────────────────────────────────────╮
│                                                                                                                       │
│     Final Verification Report(SOURCE)   |                                                                             │
│                                                                                                                       │
│     • Temporal Echoes: 1 detected.                                                                                    │
│       (Clusters of high-similarity work appearing in short windows.)                                                  │
│                                                                                                                       │
│     • Treadmill Probability: MEDIUM                                                                                   │
│                                                                                                                       │
╰───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

╭───────────────────────────────────────────────────────╮
│ Structural Entropy Profile (Treadmill Forensic Audit) │
╰───────────────────────────────────────────────────────╯
                            Top 10 Architectural Hotspots & Wrestling Signals                             
┏━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━┓
┃ File Path                                  ┃ Churn ┃ Primary Author ┃ Avg Impact ┃       Status        ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━┩
│ README.md                                  │     6 │ Wyatt Neal     │      304.8 │     STABILIZING     │
│ pyproject.toml                             │     4 │ Wyatt Neal     │      473.2 │      WRESTLING      │
│ src/flustered_cluck/dashboard.py           │     3 │ Wyatt Neal     │      633.0 │     STABILIZING     │
│ src/flustered_cluck/cluster_issues.py      │     3 │ Wyatt Neal     │      616.7 │      WRESTLING      │
│ src/flustered_cluck/collect_repo_issues.py │     3 │ Wyatt Neal     │      616.7 │      WRESTLING      │
│ src/flustered_cluck/main.py                │     3 │ Wyatt Neal     │      616.7 │      WRESTLING      │
│ src/flustered_cluck/cluster_source.py      │     2 │ Wyatt Neal     │        0.0 │ Stable (Low Sample) │
│ src/flustered_cluck/collect_source.py      │     2 │ Wyatt Neal     │        0.0 │ Stable (Low Sample) │
│ src/flustered_cluck/treadmill_code.py      │     2 │ Wyatt Neal     │        0.0 │ Stable (Low Sample) │
│ src/flustered_cluck/verify.py              │     2 │ Wyatt Neal     │        0.0 │ Stable (Low Sample) │
└────────────────────────────────────────────┴───────┴────────────────┴────────────┴─────────────────────┘
              Repository Entropy Metrics              
┏━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┳━━━━━━━━━━━━━┓
┃ Dimension               ┃     Metric ┃ Status      ┃
┡━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━╇━━━━━━━━━━━━━┩
│ Churn Concentration     │      17.1% │ STABLE      │
│ Knowledge Fragmentation │       0.0% │ COHESIVE    │
│ Commit Impact Ratio     │  331.4 LOC │ BRUTE-FORCE │
│ Maintenance Load        │ 0.0% Fixes │             │
└─────────────────────────┴────────────┴─────────────┘

```


## Getting Started

### Prerequisites
* A GitHub Personal Access Token.
* An OpenAI-compatible API (e.g., **Ollama**)

### Quick Start: Black-Box (Issues)
```bash
uv run flustered-cluck collect anthropics/claude-code --limit 1000
uv run flustered-cluck cluster-issues issues.json --n-clusters 15
uv run flustered-cluck dashboard clustered_issues_*.json
uv run flustered-cluck verify clustered_issues_*.json
```

### Quick Start: White-Box (Source)
```bash
uv run flustered-cluck collect-source ./my-repo --limit 1000
uv run flustered-cluck treadmill-code source_history.json
uv run flustered-cluck cluster-source ./my-repo source_history.json --n-clusters 12
```

----

* [1]: Thornhill, A. (2015). "Your Code as a Crime Scene."
* [2]: Mockus, A. (2010). "Organizational volatility and its effects on software defects."
* [3]: [Death by a thousand slops](https://daniel.haxx.se/blog/2025/07/14/death-by-a-thousand-slops/)
