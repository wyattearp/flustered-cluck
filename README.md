# Flustered Cluck

I originally came across this thought when my friends kept saying that more and more recent updates of `claude-code` were continuing to degraded performance over the past few weeks (2026-02-22 thru 026-03-14).
The generalized hypothesis that I think we all *feel* as engineers is that **over-reliance on agentic software creation ("Going Fast") leads to systemic fragility.** ... but that's not how good engineering works.
There needs to be something that's a metric, the gut feel is a good guide - but it's not an absolute.
The challenge is that while `claude-code` does have an open source repo, it's really just issue tracking so there's no way to map closed/fixed issues based on just their releases page (issues just seem to "get closed whenever").
Now as an engineering practice, that sucks - but also, I get it - there's over 5,000 open issues, most of which have at lease 3 duplicates on them so dealing with this *should* be possible but clearly isn't because the linkage to their actual code this isn't something that's tractable by those of us on the outside.

That being said, I did what any good engineer with literally no time on their hands has and went to an AI to do my bidding and this is the result.

`flustered-cluck` is an experiment Gemini and I cooked up to identify systemic failures in software projects.
It operates in two modes:

* Digging through GitHub Issues
* Digging through Git History

## The Toolkit

## Getting Started

### Prerequisites
* A GitHub Personal Access Token.
* An OpenAI-compatible API (e.g., **Ollama**)
  * I did my tests running `embeddinggemma:300m` and `mistral-small:24b` for everything here

### Quick Start: Black-Box (Issues)
```bash
uv run flustered-cluck collect anthropics/claude-code --limit 1000
uv run flustered-cluck cluster issues.json --n-clusters 15
uv run flustered-cluck dashboard clustered_issues_*.json
uv run flustered-cluck verify clustered_issues_*.json
```

### Quick Start: White-Box (Source)
```bash
uv run flustered-cluck collect-source ./my-repo --limit 1000
uv run flustered-cluck treadmill-code source_history.json
uv run flustered-cluck cluster-source ./my-repo source_history.json --n-clusters 12
```