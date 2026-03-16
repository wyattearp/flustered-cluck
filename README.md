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

----

## Results
I've only experimented with `claude-code` (which I suspect is mostly agentically handled) and `curl` which has a pretty deft view of AI slop being added to their code base [^3].
To check myself, I additionally attempted to verify this approach on some local repos I had actual access to, these instead used the source base version and then clustering to allow us to understand if this approach even makes sense (again, I'm still not sure - but hey - data).

> **NOTE**: I did my tests running `embeddinggemma:300m` and `qwen3.5:35b` for everything here

### Review of `claude-code`

Commands used:
```
uv run collect-repo-issues anthropics/claude-code --limit 3000
uv run flustered-cluck cluster-issues research/issues_anthropics_claude-code_20260315T144532.json --n-clusters 10
uv run dashboard research/clustered_issues_anthropics_claude-code_20260315T144532_20260315T201727.json
uv run verify clustered_issues_anthropics_claude-code_20260315T144532_20260315T201727.json --embedding-file issues_anthropics_claude-code_20260315T144532.json.embeddinggemma_300m.npy

━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓                                                                       
┃ Cluster ┃ Proposed Label                 ┃ Count ┃ Representative Examples                                                                                          ┃                                                                       
┡━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩                                                                       
│    0    │ Customer Support               │    23 │ • #31343: 📞@#$!%{‘Air Serbia polish infolinia polska’} 📞@#$!%Jak się skontaktować z Air Serbia?📞@#$!%         │                                                                       
│         │                                │       │                                                                                                                  │                                                                       
│         │                                │       │ • #33521: 《:: [Lufthansa Telefon || Infolinia 24h] ::》Jak skontaktować się z Lufthansą?                        │                                                                       
│         │                                │       │                                                                                                                  │                                                                       
│         │                                │       │ • #33518: <@##@$!【Telefon-LOT-Infolinia】>#@$!Jak skontaktować się z LOT w Polsce?#@$!                          │                                                                       
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤                                                                       
│    1    │ Bug Reports                    │   509 │ • #34713: [BUG] False "Hook Error" labels cause Claude to prematurely end turns (exit 0, no stderr, valid JSON)  │                                                                       
│         │                                │       │                                                                                                                  │                                                                       
│         │                                │       │ • #33969: [BUG] Per-Turn Tool Call Limit Regression Breaks Agentic MCP/SSH Workflows in Claude Desktop           │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34706: Агент потратил токены впустую: удалил нужные товары и игнорировал инструкции пользователя              │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    2    │ Terminal Bugs                  │   320 │ • #33767: [BUG] Terminal scrollback cleared mid-session without compaction (v2.1.74, iTerm2)                     │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #18299: [BUG] After the recent updates Claude Code jumps and loses track of scroll position in Terminal window │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34702: Add color/theme customization for CLI UI elements                                                      │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    3    │ Windows Bugs                   │   414 │ • #34715: [BUG] claude --ide fails on WSL2 as JetBrains Rider appears twice in IDE list                          │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34710: Windows: sessions lost on restart due to cross-drive EXDEV rename failure                              │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #24964: [BUG] Cowork: Folder picker rejects folders outside home directory, symlinks/junctions also blocked    │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    4    │ Networking Bugs                │   255 │ • #34698: [Bug] Local MCP servers not accessible when agent launched via --agent CLI flag                        │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34696: Auto-load and auto-restart MCP servers without manual restart                                          │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34690: [BUG] Allow network egress - All domains' setting not reflected in session proxy JWT                   │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    5    │ User Experience                │   148 │ • #27957: Add option to disable 'Command contains quoted characters in flag names' warning                       │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #11380: [BUG] Claude continually asks for permission, even after selecting yes, always allow.                  │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34692: PreToolUse/PostToolUse hooks do not fire for subagent (Agent tool) tool calls                          │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    6    │ API Errors                     │   164 │ • #34714: [Bug] Anthropic API Error: Output blocked by content filtering policy                                  │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34697: [Bug] Session name lost when executing plan with "clear context and bypass permissions"                │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34681: [Bug] Multiple concurrent sessions cause performance degradation and crashes requiring system reset    │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    7    │ Voice Integration              │    78 │ • #34656: Feature request: Multimodal output — voice synthesis for explanations, text for code                   │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34532: Voice mode state not preserved correctly across sessions                                               │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34676: [BUG] PTT spacebar fails on startup until voice toggled off/on                                         │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    8    │ Bugs                           │   569 │ • #34712: [BUG]  NON PERSISTENCE OF MEMORY IN CLAUDE CODE CLI AND LESS IN CLAUDE.AI                              │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34708: Chat stream display corruption: lost responses and stacked messages in long/multi-session usage        │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #27179: [Bug] Rate limit error despite low API usage when using Opus 4.6 (1m)                                  │
├─────────┼────────────────────────────────┼───────┼──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│    9    │ Feature Requests               │   520 │ • #34716: [FEATURE]                                                                                              │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34711: [Feature Request] Add 'has attachment' filter to session search                                        │
│         │                                │       │                                                                                                                  │
│         │                                │       │ • #34709: [FEATURE] Expose current effort level (including "max") in statusLine JSON input                       │
└─────────┴────────────────────────────────┴───────┴──────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘

Clustered data saved to 'clustered_issues_anthropics_claude-code_20260315T144532_20260315T201727.json'

╭────────────────────────────────────────────────────────────────────────────────────────╮
│ Flustered Cluck Strategic Dashboard                                                    │
│ Snapshot: clustered_issues_anthropics_claude-code_20260315T144532_20260315T201727.json │
│ Total Issues: 3000                                                                     │
╰────────────────────────────────────────────────────────────────────────────────────────╯
       Synthetic Noise Analysis (Confidence Weighted)             Architectural Friction (Human-Weighted)    
┏━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━┓ ┏━━━━━━━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━┓
┃ Cluster Label   ┃ Avg Bot Score ┃ Human Weight ┃ Bot Risk ┃ ┃ Feature Area ┃ Raw Count ┃ Strategic Weight ┃
┡━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━┩ ┡━━━━━━━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━┩
│ Bug Reports     │          14.1 │         0.86 │ Low      │ │ Core/Other   │      1679 │           1553.4 │
├─────────────────┼───────────────┼──────────────┼──────────┤ │ Git/VCS      │       509 │            437.3 │
│ Windows Bugs    │          14.0 │         0.86 │ Low      │ │ Environment  │       414 │            356.1 │
├─────────────────┼───────────────┼──────────────┼──────────┤ │ UI/UX        │       320 │            293.0 │
│ Networking Bugs │          12.9 │         0.87 │ Low      │ │ Voice/Media  │        78 │             71.7 │
├─────────────────┼───────────────┼──────────────┼──────────┤ └──────────────┴───────────┴──────────────────┘
│ Bugs            │          10.3 │         0.90 │ Low      │                                                
├─────────────────┼───────────────┼──────────────┼──────────┤                                                
│ User Experience │           9.9 │         0.90 │ Low      │                                                
└─────────────────┴───────────────┴──────────────┴──────────┘                                                
                               Systemic Issue Timeline (Velocity & Trend)                                
┏━━━━━━━━━━━━━━━━━━━┳━━━━━━━┳━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┓
┃ Cluster Label     ┃ Count ┃ Strategic Weight ┃                   Trend (Sparkline)                    ┃
┡━━━━━━━━━━━━━━━━━━━╇━━━━━━━╇━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┩
│ API Errors        │   164 │             0.98 │                                         ▃▂ ▃▇█         │
│ Feature Requests  │   520 │             0.97 │                                        ▃▂ ▃▃█          │
│ Customer Support  │    23 │             0.92 │                      ▅  █   ▅ ▅ ▅                      │
│ Voice Integration │    78 │             0.92 │                                 █                      │
│ Terminal Bugs     │   320 │             0.92 │                                              ▂▂ ▃▅█    │
│ User Experience   │   148 │             0.90 │                                     ▄▃█                │
│ Bugs              │   569 │             0.90 │                                     ▃  ▃▄█             │
│ Networking Bugs   │   255 │             0.87 │                                      ▃▂ ▄▄█            │
│ Windows Bugs      │   414 │             0.86 │                                                 ▃▂ ▃▄█ │
│ Bug Reports       │   509 │             0.86 │                                             ▂▃▂ ▃▃█    │
└───────────────────┴───────┴──────────────────┴────────────────────────────────────────────────────────┘

Loading embeddings from issues_anthropics_claude-code_20260315T144532.json.embeddinggemma_300m.npy
╭───────────────────────────────────────────────────────╮
│ Verification Mode: ISSUE Mode - 'Going Fast' Analysis │
╰───────────────────────────────────────────────────────╯
                                                Detected Issue Echoes (The Treadmill)                                                 
┏━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━┓
┃ Cluster           ┃ Original                                        ┃ Echo (Recent)                                   ┃ Similarity ┃
┡━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━┩
│ Feature Requests  │ [FEATURE] Add the ability to manage mult...     │ Feature Request: Multi-Account Profile S...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] No indication of WHICH file fo...     │ Read tool output should show file paths ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature Request: Expose account usage li...     │ Expose rate limit / usage quota info in ...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ /insights: Inflated stats and recency bi...     │ /insights report only captures a fractio...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] /insights report over-indexes ...     │ /insights report only captures a fractio...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature: Lazy MCP tool group loading to ...     │ Feature Request: On-demand plugin loadin...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ /insights report only captures a fractio...     │ [FEATURE] Insights feature only focused ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature Request: Allow renaming conversa...     │ [FEATURE]  EDIT SESSION TITLES (VSCode E...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Add effort_level and mode to status line...     │ Expose reasoning effort level in statusl...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Add context window usage to ag...     │ [FEATURE] PostToolUse hook for agent-bas...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE]  Allow customizing the animate...     │ [FEATURE] Customizable thinking status m...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] track cost on multiple session...     │ [FEATURE] Add SessionExit hook event (e....     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE]  EDIT SESSION TITLES (VSCode E...     │ [FEATURE] Session rename + context posit...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Support .mcp.json to live in ....     │ [FEATURE] Workspace/org-level MCP config...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: Add delete option for s...     │ [FEATURE] Unarchive Claude Code sessions...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Session rename + context posit...     │ Feature Request: Add "Rename Session" co...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Expose rate limit utilization ...     │ Statusline usage data unavailable with m...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature Request: Add ListTasks tool for ...     │ Add 'list running background tasks' tool...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose plan usage percentage in statusli...     │ Expose plan usage limits in status line ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature Request: Add "Rename Session" co...     │ [FEATURE] Right-click context menu to re...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: real-time clock awarene...     │ Give Claude a sense of temporal continui...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: option to hide/minimize...     │ Add global setting to suppress verbose d...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: show timestamps on chat...     │ Feature request: per-message timestamps ...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ /insights: add project-level and date-ra...     │ /insights should support project-level f...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Customizable thinking status m...     │ [FEATURE] Please allow us to default the...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose reasoning effort level in statusl...     │ Expose reasoning effort level in statusl...     │       0.97 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Configurable context compaction threshol...     │ [FEATURE] Per-model configurable autocom...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] VS Code Extension: Support que...     │ VSCode: Long-press send button to show c...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose reasoning effort level in statusl...     │ Include effort level in statusLine hook ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: --session-name CLI flag...     │ [FEATURE] Feature request: Allow naming/...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Statusline usage data unavailable with m...     │ Add rate limit utilization to status lin...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Include effort level in statusLine hook ...     │ Expose effort level in statusLine JSON i...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Per-subagent effortLevel in ag...     │ [FEATURE] Support ``effortLevel`` in *co...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Cross-machine session resume —...     │ [Feature Request] Cross-platform project...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Give Claude a sense of temporal continui...     │ Feature Request: Include timestamps in c...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose context window usage to the model...     │ Feature Request: Expose context window u...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: expose /usage stats (se...     │ Add rate limit utilization to status lin...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature: Inject context usage as system-...     │ Feature request: Pre-compaction hook and...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Date/Time Injection into promp...     │ Feature Request: Include timestamps in c...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: per-message timestamps ...     │ Feature Request: Include timestamps in c...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature: add 'silent' option for async h...     │ [Feature] Setting to suppress async hook...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Please allow us to default the...     │ [FEATURE] Add setting to disable varied ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose effort level in statusLine JSON i...     │ Feature request: Add reasoning effort le...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE] Native .agents/ folder support...     │ Feature request: support AGENTS.md as a ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Allow configurable memory directory (e.g...     │ [Feature Request] Support project-local ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose API rate-limit response headers t...     │ Add rate limit utilization to status lin...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose plan usage limits in status line ...     │ Add rate limit utilization to status lin...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE]  A "context 80% full" indicato...     │ Add --max-context flag to cap context wi...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Add rate limit utilization to status lin...     │ Feature: Add plan usage percentage to st...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [Feature Request] Persist prompt color a...     │ [Feature Request] Add defaultSessionColo...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature: Add plan usage percentage to st...     │ Add account usage percentage to statusli...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature Request: Allow model to specify ...     │ Feature request: Pre-compaction hook and...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ No programmatic way to check usage - /us...     │ Feature request: expose /usage quota dat...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ [FEATURE]  : show timestamps on chat mes...     │ [FEATURE] Timestamp for claude code mess...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: Add reasoning effort le...     │ Add effort level to statusLine JSON data...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Expose effort level in status line data ...     │ Statusline input missing effortLevel fie...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature request: Pre-compaction hook and...     │ [FEATURE]...                                    │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Add rate limit utilization to statusLine...     │ Add account usage percentage to statusli...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature Request: Expose enterprise spend...     │ [FEATURE] Expose enterprise spending lim...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Statusline input missing effortLevel fie...     │ Add effort level to statusLine JSON data...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Add account usage percentage to statusli...     │ Feature request: expose /usage quota dat...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Feature: Color-coded agent display in mu...     │ [FEATURE] Color-coded agent display in m...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Feature Requests  │ Add effort level to statusLine JSON data...     │ [FEATURE] Expose current effort level (i...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ LSP plugin lspServers config not being p...     │ [BUG] LSP plugin system not connecting t...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] LSP plugin system not connecting t...     │ LSP plugins not registering servers - LS...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ LSP plugins not registering servers - LS...     │ Enable LSP tool to connect to installed ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Enable LSP tool to connect to installed ...     │ [Bug] TypeScript LSP Plugin Not Register...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Background agents fail on Termux - hardc...     │ Task agent fails on Termux: EACCES permi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Skills in ~/.claude/skills/ not being di...     │ Skill discovery inconsistently detects p...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Extension fails with "cygpath -u" ...     │ [BUG] Visual Studio Code extension - $PA...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Visual Studio Code extension - $PA...     │ [BUG] Shell snapshot overwrites PATH, br...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] paths: frontmatter in user-level r...     │ [Bug] Path-based rules in ~/.claude/rule...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Shell snapshot overwrites PATH, br...     │ [BUG] Shell Snapshots Don't Capture `typ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [Bug] File operations write to repo root...     │ [BUG] Tool guidance to use absolute path...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Plugin marketplace add fails to clone re...     │ Marketplace plugin cloning should defaul...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Interactive mode freezes on second launc...     │ Claude Code hangs indefinitely on startu...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [Feature Request] Support selecting base...     │ [BUG] claude --worktree (-w) does not cr...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Plugin install silently fails when folde...     │ Plugin installation creates symlinks in ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Skill discovery inconsistently detects p...     │ [BUG] Skills not loading from ~/.claude/...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Hook executor doesn't set CLAUDE_PLUGIN_...     │ [BUG] Marketplace plugins with hooks cau...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] cygpath command fails on Windows w...     │ [BUG] Working directory resolves Windows...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Cowork: Folder picker rejects fold...     │ [BUG] Working directory resolves Windows...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Skills not loading from ~/.claude/...     │ [BUG] Project skills not discovered when...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Cowork Windows — sandbox-helper fa...     │ [Desktop/Windows] VirtioFS Plan9 mount g...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] claude --worktree (-w) does not cr...     │ [BUG] `claude --worktree` hangs forever ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Cowork shows "Virtualization is no...     │ Cowork "Virtualization is not available"...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] `claude --worktree` hangs forever ...     │ [BUG] `claude --worktree` overwrites the...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] `claude --worktree` overwrites the...     │ [BUG] Git Worktree is totaly broken...          │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Plugin UI reports wrong scope, cau...     │ Plugin installed at project scope cannot...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [Desktop/Windows] VirtioFS Plan9 mount g...     │ Claude Desktop v1.1.5749: cowork VM fail...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Git Worktree is totaly broken...          │ [BUG] mainBranch setting in .claude/sett...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ claude plugin update doesn't fast-forwar...     │ Plugin cache not refreshed on update/rei...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Shell snapshot captures base64-encoded f...     │ [BUG] Shell snapshot corruption on Windo...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [Bug] --worktree flag causes CLI to hang...     │ [BUG] `--worktree` flag: Claude freezes ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Cowork: Plugin marketplace fails t...     │ Cowork VM download fails with EXDEV: cro...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Add ExitWorktree tool to complement Ente...     │ EnterWorktree branches from session CWD ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Cowork VM fails to build bundle on Windo...     │ Cowork VM download fails with EXDEV: cro...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Improve onboarding: explain configuratio...     │ [FEATURE] Support `.claude/CLAUDE.md` as...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] WorktreeCreate / Remove hooks not ...     │ [BUG] Accessing `/hooks` menu in worktre...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] mainBranch setting in .claude/sett...     │ EnterWorktree creates branch from wrong ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] TypeScript LSP plugin non-function...     │ [BUG] LSP tool passes `rootUri: null` du...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Error: Git is required but was not...     │ Git not detected in Claude Code desktop ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ EnterWorktree creates branch from wrong ...     │ EnterWorktree branches from session CWD ...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Plugin installed at project scope cannot...     │ Plugin install blocks re-installation fo...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] permissions.additionalDirectories ...     │ [BUG] Skills from `additionalDirectories...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [Bug] Plugin manifest validation error: ...     │ Plugin install copies marketplace-only f...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] VS Code extension ignores CLAUDE_C...     │ [BUG] Claude Code 2.1.69 freezes on star...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Cowork VM download fails with EXDEV: cro...     │ [BUG] Cowork ENOSPC / EXDEV on Windows M...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ EEXIST: file already exists, mkdir when ...     │ [BUG] Edit and Write tools fail with EEX...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Claude Code 2.1.69 freezes on star...     │ EEXIST: file already exists, mkdir - sta...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ EEXIST: file already exists, mkdir - sta...     │ [BUG] Edit and Write tools fail with EEX...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Windows: claude.exe calls `code --...     │ [BUG] VS Code extension fails to detect ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] VS Code extension fails to detect ...     │ Git not detected in Claude Code desktop ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Edit and Write tools fail with EEX...     │ [BUG] EEXIST: file already exists, mkdir...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Windows: EEXIST crash on startup - mkdir...     │ [BUG] Windows EEXIST error on startup: F...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ VS Code extension cannot find sessions o...     │ VS Code extension: Session list fails to...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] LSP tool passes `rootUri: null` du...     │ [BUG] LSP tool passes `rootUri: null` du...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] LSP tool passes `rootUri: null` du...     │ [BUG] typescript-lsp plugin fails to spa...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Cowork "Virtualization is not available"...     │ [BUG]Cowork "Virtualization not availabl...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ TypeScript LSP plugin fails on Windows: ...     │ [BUG] typescript-lsp plugin fails to spa...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] /heapdump fails with EEXIST on Win...     │ /heapdump fails on Windows: EEXIST error...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Agent tool isolation: "worktree" h...     │ Agent worktrees created in /tmp cause da...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Claude Code plugin marketplace fails to ...     │ [BUG] The official `claude-plugins-offic...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [FEATURE] @ autocomplete should fall bac...     │ @ autocomplete should include untracked ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ /heapdump fails on Windows: EEXIST error...     │ C:/Program Files/Git/heapdump fails with...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Marketplace schema error: plugins[56] (s...     │ [BUG] The official `claude-plugins-offic...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Bug: Spaces in ${CLAUDE_PLUGIN_ROOT} bre...     │ [BUG] $CLAUDE_PROJECT_DIR is empty/unset...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Project-level skills in .claude/skills/ ...     │ Custom skill in .claude/skills/ recogniz...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] The official `claude-plugins-offic...     │ /plugin marketplace fails to load in v2....     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Plugin cache writes output directories i...     │ Plugin cache creates infinite recursive ...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] $CLAUDE_PROJECT_DIR is empty/unset...     │ Project .claude/settings.json hooks not ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ Agent worktrees created in /tmp cause da...     │ Worktrees should share the same project ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] Accessing `/hooks` menu in worktre...     │ [BUG] Worktree cleanup prompt isn't used...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ /plugin marketplace fails to load in v2....     │ Plugin marketplace schema validation err...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Windows Bugs      │ [BUG] /ide reports my JetBrains IDE, but...     │ [BUG] claude --ide fails on WSL2 as JetB...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [Bug] "Always allow" settings not persis...     │ [BUG] Claude continually asks for permis...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] Claude Code Sandbox Bypass Securit...     │ Security: dangerouslyDisableSandbox bypa...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Permission dialog: add mid-granularity l...     │ Permissions matching is fundamentally br...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] Permission prompt incorrectly trig...     │ [MODEL] Should not encourage shell comma...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Permission prompts not visible on iOS re...     │ Remote Control: mobile app shows permiss...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Subagents prompt for permission on every...     │ [BUG] Background subagents silently auto...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] VSCode extension does not enforce ...     │ [BUG] Bypass permissions not working in ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Remote Control: mobile app shows permiss...     │ [BUG] [Discovery] Title: [Discovery] byp...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] Accept all edits not working with ...     │ [BUG]...                                        │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Permission prompt UX: add session-scoped...     │ [FEATURE] Add "Yes, always allow" option...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Add setting to disable multi-line comman...     │ Allow configuring or disabling the multi...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] Bash comments break permissions...        │ [BUG] Annoying prompts "Command contains...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Permissions matching is fundamentally br...     │ [MODEL] Should not encourage shell comma...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] sandbox.filesystem.allowWrite path...     │ [BUG] sandbox.filesystem.allowWrite not ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [MODEL] Should not encourage shell comma...     │ Security heuristics override explicit pe...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] Background subagents silently auto...     │ Background subagents don't prompt for to...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [FEATURE] Add "Yes, always allow" option...     │ [FEATURE] Add `audit` permission level —...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [FEATURE] Support permissions scopes for...     │ Feature: skill-scoped permissions (allow...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] ExitPlanMode "Yes, clear context a...     │ Plan mode: 'Clear context and bypass per...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ CLI binary appears as '2.1.62' (version ...     │ Claude Code shows as version number in m...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] Bash(ls:*) allow rule still prompt...     │ [BUG]  When Bash(mkdir:*) is listed in  ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] sandbox.filesystem.allowWrite not ...     │ [BUG] Write and Bash(cp) executed withou...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ VSCode extension wraps Bash commands wit...     │ [BUG] VSCode Extension: Bash commands ex...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG] Permission prompt captures keystro...     │ [BUG] VSCode Extension: Bash commands ex...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG]...                                        │ [BUG]  allowedTools restrictions not enf...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Security heuristics override explicit pe...     │ Bash permission glob matching breaks whe...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Bash permission glob matching breaks whe...     │ [BUG] Write and Bash(cp) executed withou...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ Feature: skill-scoped permissions (allow...     │ [FEATURE] Add a git-aware permission mod...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [FEATURE] Add a git-aware permission mod...     │ Feature: Project-scoped trust boundary f...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ User Experience   │ [BUG]  allowedTools restrictions not enf...     │ [BUG] Write and Bash(cp) executed withou...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] OAuth token revoked error persists...     │ [Bug] Anthropic paid API key not recogni...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ You're out of extra usage · resets Feb 4...     │ Redacted thinking error in claud code...        │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Plan mode exit and permission bypa...     │ Hi Team,...                                     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Anthropic API Error: 400 Bad Reque...     │ [Bug] Claude Code hangs on startup after...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ Hi Team,...                                     │ Bug Report...                                   │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ Bug Report...                                   │ [Bug Report] Unable to determine issue f...     │       0.96 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug Report] Unable to determine issue f...     │ [Bug] Anthropic API Error: Text content ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Anthropic API Error: Text content ...     │ [Bug] Anthropic API Error: Text content ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Anthropic API Error: Conversation ...     │ [Bug] Session chat history lost unexpect...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ I don't have a bug report to analyze. Pl...     │ [Bug] Runaway background scripts consumi...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Model performance degradation in O...     │ [Bug] Anthropic API Error: Rate limit re...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Claude fails to remember read-only...     │ [Bug] Mobile approval doesn't respect by...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Session chat history lost unexpect...     │ [Bug] Runaway background scripts consumi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Excessive API token usage consumpt...     │ [Bug] Anthropic API Error: Image process...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Mobile approval doesn't respect by...     │ [Bug] Plan mode auto-executes without us...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Runaway background scripts consumi...     │ [Bug] Buffered message overwrites stashe...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Buffered message overwrites stashe...     │ [Bug] Messages fail to send to team-lead...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Usage limits overcounted due to pr...     │ [Bug] Prompt caching consuming usage lim...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ Bug Report...                                   │ [Bug] Statusline not displayed in new pr...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Prompt caching consuming usage lim...     │ [Bug] Anthropic API Error: Image process...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Anthropic API Error: Image process...     │ [Bug] Plan mode auto-executes without us...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Plan mode auto-executes without us...     │ [Bug] Remote control functionality unava...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Anthropic API Error: Rate limit re...     │ [Bug] Compacting failed with no error de...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Statusline not displayed in new pr...     │ [Bug] Messages fail to send to team-lead...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Remote control functionality unava...     │ Unable to generate issue title - no bug ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Compacting failed with no error de...     │ Unable to generate issue title - no bug ...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] AskUserQuestion in slash commands ...     │ [Bug Report] Unable to process - no issu...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ Claude terminal red...                          │ [Bug Report] Unable to process - no issu...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Feature Request] Allow customizable ter...     │ [Feature Request] Update terminal title ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ Unable to generate issue title - no bug ...     │ [Bug] Claude Code reading .env files des...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Claude Code reading .env files des...     │ [Bug Report] Unable to process - no issu...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug Report] Unable to process - no issu...     │ [Bug Report] Unable to process - no bug ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Messages fail to send to team-lead...     │ [Bug] Remote sessions not connecting bet...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Excessive permission prompts on fi...     │ [Bug] GitLab permission prompt repeats d...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ Delete...                                       │ Delete...                                       │       0.99 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ Closed - filed in error...                      │ -...                                            │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug Report] Unable to process - no bug ...     │ [Bug] Severe performance degradation cau...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Agent makes assumptions without ga...     │ [Bug] No issue details provided...              │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] ESC key restarts Claude with previ...     │ [Bug] Fresh context accept continues in ...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Fresh context accept continues in ...     │ [Bug] Plan mode persists after clearing ...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] API Request Timeout: 15s limit cau...     │ [Bug] OAuth login timeout after 15000ms...      │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] OAuth login timeout after 15000ms...      │ [Bug] No issue details provided...              │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Voice mode not functioning...             │ [Bug] Voice Mode: "Voice not reachable d...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Plan mode persists after clearing ...     │ [Bug] Accept Edits mode not activating a...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Accept Edits mode not activating a...     │ [Bug] Plan mode incorrectly interprets a...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Plan mode incorrectly interprets a...     │ [Bug] No issue details provided...              │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Anthropic API Error: Rate limit ex...     │ [Bug] API Error: Rate limit reached on M...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Anthropic API Error: HTTP 500 Inte...     │ [Bug] Anthropic API Error: Rate limit re...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] No issue details provided...              │ [Bug] API Error: Rate limit reached on M...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] API Error: Rate limit reached on M...     │ [Bug] Background agents unable to access...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [BUG] Claude Code constantly failing on ...     │ [BUG] Crash: Failed to find wrapped line...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ API Errors        │ [Bug] Agent unsafe shell execution allow...     │ [Bug] Session name lost when executing p...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] VSCode Extension - Error: Claude C...     │ [BUG] When context remaining is less tha...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Desktop Windows leaves orph...     │ Claude Desktop hangs on quit (Cmd+Q) - r...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Hundreds of lines of modified file...     │ [BUG] Instantly hitting usage limits wit...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Claude ignores explicit instructio...     │ Claude Not Reading Claude.md...                 │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code - "Output blocked by c...     │ [BUG] Session Stops Silently Mid-Turn wi...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code vscode extension on Wi...     │ [BUG] VSCode extension ignores ANTHROPIC...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] 403 The security token included in...     │ Bedrock: ANTHROPIC_MODEL ignored, cross-...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ claude --resume crashes on killed sessio...     │ [BUG] Session Stops Silently Mid-Turn wi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] VSCode extension ignores ANTHROPIC...     │ [FEATURE] Error message when local model...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [FEATURE] Error message when local model...     │ [BUG] API Error 400: context_management:...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] /rewind creates in-file branches n...     │ [BUG] 2.1.27 session resume logic is loo...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Image base64 size (8.4 MB) exceeds...     │ [BUG] Critical Memory Leak in 2.1.8+: 8-...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Phantom 'Generating...' state - UI...     │ [BUG] Session Stops Silently Mid-Turn wi...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Session Stops Silently Mid-Turn wi...     │ [BUG] API Error 400: context_management:...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Bedrock: ANTHROPIC_MODEL ignored, cross-...     │ [BUG] Bedrock Guardrails cannot be appli...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] VSCode Extension 2.1.20 - Critical...     │ [BUG] Critical Memory Leak in 2.1.8+: 8-...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Critical Memory Leak in 2.1.8+: 8-...     │ Bug: Memory leak causing OOM kill on Lin...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code hangs silently with co...     │ [BUG] settings.json Proxy Configuration ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Bug: Memory leak causing OOM kill on Lin...     │ Memory leak in active sessions with many...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] API Error 400: context_management:...     │ [BUG] Error: Error during compaction: Er...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] "ReferenceError: Bun is not define...     │ [BUG] Bun v1.3.5 crashes with 'cast caus...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] mTLS client certificates broken in...     │ [BUG] settings.json Proxy Configuration ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] VSCode ext - "Fork conversation fr...     │ Claude code extension bugs...                   │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Error: Error during compaction: Er...     │ [BUG] "Error compacting conversation" ca...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] 2.1.27 session resume logic is loo...     │ Conversation history missing on resume (...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ JANUARY 20th: Claude Code Web/Mobile: "R...     │ [MODEL] Claude repeatedly ignored CLAUDE...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG]   [Cowork] VM fails to start - mis...     │ [BUG] Cowork Windows - HcnCreateEndpoint...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Claude ignores --model flag in pro...     │ [BUG]  Github Issue Prompt Too Long...          │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Memory leak in active sessions with many...     │ High CPU usage and memory leak in long-r...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] OPUS 4.5 outperformed by Sonnet ...     │ [MODEL] Claude repeatedly ignored CLAUDE...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Bun v1.3.5 crashes with 'cast caus...     │ Bun segfault crash after extended sessio...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] data loss through bad default sett...     │ [MODEL] Claude repeatedly ignored CLAUDE...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] Claude repeatedly ignored CLAUDE...     │ Claude Code ignoring user directives and...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Bug: Post-compact context remains at ~65...     │ [BUG] Compaction death spiral - 211 comp...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] "Error compacting conversation" ca...     │ [BUG] Claude UI auto compacts chat after...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Rate limit 429 errors despite dash...     │ [BUG] API Error: Rate limit reached inco...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ 400 error: empty text content block when...     │ [Bug] Anthropic API Error: Text content ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Usage meter spike from 1% to 74% w...     │ Claude Code spontaneously quits with bun...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ High CPU usage and memory leak in long-r...     │ Bug: Claude Code 2.1.32 regression - all...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Anthropic API Error: Text content ...     │ [Bug] Anthropic API Error: Text content ...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Native binary leaks ~7MB .node files to ...     │ [BUG] Task .output files in /private/tmp...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ /insights reports incorrect metrics and ...     │ Feedback on /insights report accuracy...        │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG]  Github Issue Prompt Too Long...          │ [BUG] API Error: Claude's response excee...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] Claude Code repeatedly ignores u...     │ [MODEL] Claude claims to write plan file...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] /context command reports 200K max ...     │ [BUG]  Opus 4.6 with [1m] context window...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Bug: Claude Code 2.1.32 regression - all...     │ [BUG] Memory leak: multiple Claude proce...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG]  Opus 4.6 with [1m] context window...     │ [BUG] [1M] Sonnet 1M context window disa...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Code spontaneously quits with bun...     │ [Bug] Multiple concurrent Claude Code te...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Agent team lost when lead's context gets...     │ InboxPoller delivers queued messages wit...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Rate limit consumed faster than ex...     │ [BUG] API Error: Rate limit reached inco...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ cleanupPeriodDays: 0 silently disables a...     │ Conversation history missing on resume (...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Model emits end_turn while paralle...     │ [BUG] Claude Code hangs indefinitely whe...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ InboxPoller delivers queued messages wit...     │ [BUG] Compaction death spiral - 211 comp...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] API Error: Claude's response excee...     │ Cache read tokens consume 99.93% of usag...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Cache read tokens consume 99.93% of usag...     │ TaskOutput burst polling causes unrecove...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Compaction death spiral - 211 comp...     │ TaskOutput burst polling causes unrecove...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Teammates spawned in Delegate Mode...     │ [BUG] Team feature hardcodes claude as s...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ TaskOutput burst polling causes unrecove...     │ [BUG] VSCode extension stores user messa...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Code freezes during API call ("Be...     │ [BUG] Claude Code hangs indefinitely whe...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Bug: Teammates do NOT load skills ...     │ [BUG] Team feature hardcodes claude as s...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Memory leak in windows...                 │ [BUG] Memory leak: multiple Claude proce...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Cowork Windows - Cannot connect to...     │ Claude Desktop Installer Hijacks Claude ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ OOM crash corrupts session data: custom ...     │ [BUG] Memory leak: multiple Claude proce...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Critical: Opus 4.6 Configuration Regress...     │ Opus 4.6 comprehensive regression: loops...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Desktop Installer Hijacks Claude ...     │ [BUG] Native Windows binary fails on eve...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Code consistently disregards its ...     │ Opus 4.6 comprehensive regression: loops...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Cowork Windows - HcnCreateEndpoint...     │ [BUG] Cowork: RPC error -1 virtiofs/Plan...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] API Error: Rate limit reached inco...     │ [Bug] Rate Limit Error persists after in...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ You've hit your limit · resets Feb 20, 5...     │ [BUG] API Error: Rate limit reached desp...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] VSCode extension stores user messa...     │ [BUG] Claude Code hangs indefinitely whe...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Memory leak: multiple Claude proce...     │ [BUG] Task .output files in /private/tmp...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code hangs indefinitely whe...     │ [BUG] Desktop app crashes on hook_callba...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] [URGENT!!!] Claude Code is hanging...     │ [BUG] [1M] Sonnet 1M context window disa...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug Report] Weekly token usage limit dr...     │ Effort level cannot be inspected or reli...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] [1M] Sonnet 1M context window disa...     │ Unclear how 1M context billing works on ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Cowork: RPC error -1 virtiofs/Plan...     │ [BUG] Cowork: "Failed to start Claude's ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] -c: line 1: unexpected EOF while l...     │ [BUG] Native Windows binary fails on eve...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Task .output files in /private/tmp...     │ [BUG] Memory regression in v2.1.62: Clau...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Effort level cannot be inspected or reli...     │ Unclear how 1M context billing works on ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] High baseline CPU/RAM on idle — v2...     │ [BUG] Task tool subagent freezes on Wind...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Native Windows binary fails on eve...     │ [BUG] Feature flag tengu_claudeai_mcp_co...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Cowork: "Failed to start Claude's ...     │ [BUG] [Desktop App] Cowork VM completely...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] [Desktop App] Cowork VM completely...     │ [BUG] Cowork VM fails to start on Window...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Desktop app crashes on hook_callba...     │ [BUG] Tried to Download Claude Desktop f...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Opus 4.6 comprehensive regression: loops...     │ [BUG] Cross-Session Compounding Degradat...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Task tool subagent freezes on Wind...     │ [BUG] claude.exe triggers Windows BSOD v...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Tried to Download Claude Desktop f...     │ [BUG] Claude creating file limit filesys...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Unclear how 1M context billing works on ...     │ Opus 4.6 (1M context) hits 'API Error: R...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Rate Limit Error persists after in...     │ Opus 4.6 (1M context) hits 'API Error: R...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [FEATURE] Max plan usage limits silently...     │ Usage limits hit significantly faster si...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Feature flag tengu_claudeai_mcp_co...     │ [BUG] Claude Code hangs on startup / aut...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Opus 4.6 (1M context) hits 'API Error: R...     │ [BUG] API Error: Rate limit reached desp...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code v2.1.58 deleted entire...     │ [BUG] Claude Code hangs on startup / aut...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ teammateMode "tmux" silently falls back ...     │ TmuxBackend: teammate spawn permanently ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Race condition: .claude.json corrupted b...     │ Concurrent processes corrupt ~/.claude.j...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Concurrent processes corrupt ~/.claude.j...     │ Parallel agents corrupt Settings.json...        │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Subagent task output file written ...     │ Task output file grows unbounded — singl...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude creating file limit filesys...     │ [BUG] Claude Desktop VMs leak ~6,200 fil...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Memory regression in v2.1.62: Clau...     │ [BUG] Cross-Session Compounding Degradat...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] API Error: Rate limit reached desp...     │ [BUG] [CRITICAL] [BILLING] Paid Pro acco...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Cross-Session Compounding Degradat...     │ [Bug] Claude never proactively surfaces ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ QC subagents default to self-validating ...     │ Model confirmation bias in iterative adv...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Cowork VM fails to start on Window...     │ [BUG] Cowork: Plan9 mount failed: bad ad...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] WEB UI Plan Usage...                      │ [BUG] Settings effortLevel "max" is sile...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Cowork: Plan9 mount failed: bad ad...     │ [BUG] [BUG] Cowork "Virtualization is no...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG]  illegal hardware instruction - bu...     │ [BUG] No minimum CPU requirements check...      │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Auto-compact triggers based on cumulativ...     │ Opus 4.6 (1M context): autocompact trigg...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Code Config...                           │ [BUG]...                                        │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] No minimum CPU requirements check...      │ [BUG]...                                        │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ TmuxBackend: teammate spawn permanently ...     │ [BUG] Agent Teams teammates lose [1m] co...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Desktop - Code mode - macOS...     │ [BUG]...                                        │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Settings effortLevel "max" is sile...     │ /effort slash command shown in status ba...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] 2.1.68 Sends effort parameter when...     │ [BUG] Teams not using the ANTHROPIC_MODE...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code hangs on startup / aut...     │ [BUG] VSCode Extension crashes on Window...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ OAuth usage API (/api/oauth/usage) retur...     │ [BUG] OAuth tokens 500 on Sonnet/Opus vi...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Task output file grows unbounded — singl...     │ Background Bash command reading other ag...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] VSCode Extension crashes on Window...     │ [BUG]...                                        │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ /insights command crashes with TypeError...     │ [BUG] /insights command throws TypeError...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] PreToolUse hooks fail silently — m...     │ [BUG] Claude Doesn't Reliably Follow Mul...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Subagents with `memory` field neve...     │ [BUG] Claude Code continually ignores CL...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] No Cross-File Indexing...                 │ [BUG] ERROR  Expected null or instance o...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG]...                                        │ [BUG] Claude Desktop Code/Cowork mode re...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Opus 4.6 quality regression: production ...     │ [MODEL] Opus 4.6 does not read prompts p...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Code tab crashes on Windows 11 Hom...     │ [BUG] [BUG] Cowork "Virtualization is no...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [FEATURE] PostToolUse hooks: allow `upda...     │ [MODEL] System prompt "Output efficiency...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] Opus 4.6 does not read prompts p...     │ [MODEL] System prompt "Output efficiency...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Background Bash command reading other ag...     │ Task .output files in tmpdir grow unboun...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Claude never proactively surfaces ...     │ [MODEL] System prompt "Output efficiency...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] System prompt "Output efficiency...     │ [Bug] Claude prioritizes apologetic ackn...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code memory leak causing re...     │ [BUG] Memory Leak: ArrayBuffer accumulat...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Claude prioritizes apologetic ackn...     │ [BUG] Per-Turn Tool Call Limit Regressio...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Desktop Code/Cowork mode re...     │ [BUG] API Error: Rate limit reached on C...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Memory Leak: ArrayBuffer accumulat...     │ [BUG] Huge memory leak, fresh session ra...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Native memory leak: RSS reaches 1.3GB in...     │ Memory leak: ArrayBuffers grow ~980 MB/h...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ /effort slash command shown in status ba...     │ [BUG] /effort reads stale state — always...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ v2.1.72 standalone Linux binary crashes ...     │ Running baseline Bun build despite CPU s...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL]...                                      │ [BUG] High memory usage (50.4GB)...             │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Doesn't Reliably Follow Mul...     │ [MODEL] Model fails to follow explicit s...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Compact prompt should preserve historica...     │ Opus 4.6 (1M context): autocompact trigg...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Huge memory leak, fresh session ra...     │ Memory leak: ArrayBuffers grow ~980 MB/h...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Slash commands `/remote-control`, ...     │ [BUG] slash command /btw shown in   tips...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Memory leak: ArrayBuffers grow ~980 MB/h...     │ [BUG] High memory usage (50.4GB)...             │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Native memory leak ~30GB/hour crashes se...     │ [BUG] High memory usage (50.4GB)...             │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] High memory usage (50.4GB)...             │ [BUG] Memory leak: ArrayBuffer accumulat...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Memory leak: ArrayBuffer accumulat...     │ Memory leak: Bun/WebKit Malloc unbounded...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] Model fails to follow explicit s...     │ [MODEL] CLAUDE.md rules for destructive ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] CLAUDE.md rules for destructive ...     │ Agent destroyed 2 days of uncommitted wo...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Memory leak: Bun/WebKit Malloc unbounded...     │ [BUG] Memory leak in Claude Code v2.1.72...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] High memory consumption when CC is...     │ [BUG] Memory leak in Claude Code v2.1.72...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Memory leak in Claude Code v2.1.72...     │ Memory leak: 4.2 GB RSS after 3.5 minute...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ defaultModel setting in settings.json no...     │ Model config in settings.json silently i...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Memory leak: 4.2 GB RSS after 3.5 minute...     │ High memory growth rate in native memory...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ CLAUDE.md hard rules and persistent memo...     │ [Critical] Max Plan subscriber: Opus 4.6...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ High memory growth rate in native memory...     │ Claude Code crashes with OOM (2.6GB+) — ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Memory Leak in Claude Code CLI...         │ Memory leak: claude process reaches 18GB...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [FEATURE]  Hook event or callback when c...     │ Expose context window usage to hooks via...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Memory leak: claude process reaches 18GB...     │ Claude Code crashes with OOM (2.6GB+) — ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code fabricated test result...     │ Rules in .claude/rules/ and CLAUDE.md ar...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Agent destroyed 2 days of uncommitted wo...     │ Rules in .claude/rules/ and CLAUDE.md ar...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Edit/Write tools permanently stuck...     │ [BUG] Claude Code's Write tool stores fi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Model repeatedly fails to follow user-de...     │ [BUG] Claude Code continually ignores CL...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Code crashes with OOM (2.6GB+) — ...     │ OOM kill: Claude Code memory grows to 10...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Session resume causes 7.4GB ArrayBuffer ...     │ Memory leak: arrayBuffers growing at ~21...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Context limit reached at ~200K tok...     │ [BUG] Model opusplan still using 200K co...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Opus 4.6: Model ignores loaded context, ...     │ [Critical] Max Plan subscriber: Opus 4.6...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code continually ignores CL...     │ [BUG] Claude Code commits without permis...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Compaction trigger threshold (150K) does...     │ Opus 4.6 (1M context): autocompact trigg...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Automatically answered a prompt an...     │ [BUG] Claude Code commits without permis...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Bug: Claude Code silently deletes user f...     │ [BUG] Claude Code's Write tool stores fi...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG]  Memory leak in v2.1.71: ArrayBuff...     │ Memory leak: arrayBuffers growing at ~21...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Opus 4.6 violates explicit SCOPE ...     │ [Claude Opus 4.6 (1M context)] Claude de...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Memory leak: arrayBuffers growing at ~21...     │ [BUG] Memory leak: 7.5GB ArrayBuffer acc...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [FEATURE] Restore Opus 4.6 (200k) as a m...     │ [FEATURE]...                                    │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG]  Skill `model:` frontmatter trigge...     │ [BUG] Model opusplan still using 200K co...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Memory leak: 7.5GB ArrayBuffer acc...     │ Memory leak: 4.6GB arrayBuffers after 62...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Claude Code destroyed user's uncommitted...     │ [BUG] Claude Code commits without permis...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code runtime deletes projec...     │ [BUG] Claude Code's Write tool stores fi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Opus 4.6 (1M context): autocompact trigg...     │ Expose context window usage to hooks via...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Expose context window usage to hooks via...     │ context_window.used_percentage in status...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Session terminated unexpectedly, losing ...     │ [BUG] Claude Code's Write tool stores fi...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ Memory leak: 4.6GB arrayBuffers after 62...     │ [BUG]  Memory overflow: 184,763 MB/hour ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] OAuth tokens 500 on Sonnet/Opus vi...     │ [BUG] /effort reads stale state — always...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code(terminal) v2.1.76 fail...     │ [BUG] Claude Code's Write tool stores fi...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [FEATURE]...                                    │ Feature Request: Persistent Memory Acros...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Stop button fails to halt runaway ...     │ No way to cancel/stop spawned agent team...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Claude Code commits without permis...     │ [Claude Opus 4.6 (1M context)] Claude de...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Model opusplan still using 200K co...     │ [BUG] /effort reads stale state — always...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Claude Opus 4.6 (1M context)] Claude de...     │ [MODEL] Claude Code ignores explicit ins...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [MODEL] Claude Code ignores explicit ins...     │ [BUG] Claude Code's Write tool stores fi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Flat ``.md-files`` in ``/.claude/s...     │ [BUG] Claude Code's Write tool stores fi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [Bug] Planning mode times out during Ask...     │ AskUserQuestion unavailable in all sub-a...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bug Reports       │ [BUG] Image poisoining...                       │ Image processing failure silently passes...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode — "No speech detected" despit...     │ Voice push-to-talk requires double /voic...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [Bug] Voice mode WebSocket connection bl...     │ Voice mode: WebSocket blocked by Cloudfl...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: add toggle/continuous listen...     │ [FEATURE] Toggle behavior for voice mode...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] Voice mode doesn't detect Spanish...      │ [BUG] Voice mode does not recognize Russ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] Voice recording requires the nativ...     │ Voice mode on Windows: native audio-capt...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: holding Space sends literal ...     │ /voice mode: "Hold Space to record" does...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [FEATURE] Support voice mode in WSL2 wit...     │ Voice mode incorrectly blocked on WSL ev...     │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [FEATURE] Toggle behavior for voice mode...     │ Feature Request: Toggle-to-talk voice mo...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Add language configuration for /voice co...     │ Voice mode: add language configuration (...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode on Windows: native audio-capt...     │ [BUG]  audio-capture/x64-win32/audio-cap...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG]  audio-capture/x64-win32/audio-cap...     │ Voice command fails on Windows CLI: nati...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode doesn't initialize on session...     │ [BUG] Voice mode doesn't activate on ses...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice push-to-talk requires double /voic...     │ [BUG] Voice mode doesn't activate on ses...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Allow rebinding push-to-talk key in voic...     │ Feature Request: Toggle-to-talk voice mo...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice command fails on Windows CLI: nati...     │ /voice fails on Windows: no SoX fallback...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode not available — feature flag ...     │ [BUG] voiceEnabled: true requires double...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: Space push-to-talk flickers ...     │ Voice mode Space push-to-talk doesn't wo...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] Voice mode doesn't activate on ses...     │ [BUG] Voice mode keybinding unresponsive...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ /voice fails on Windows: no SoX fallback...     │ [BUG] Voice recording not working on Win...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] Voice recording not working on Win...     │ [BUG] Voice mode keybinding unresponsive...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] Voice mode keybinding unresponsive...     │ Voice mode requires /voice toggle off/on...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ voiceEnabled setting in settings.json do...     │ Voice mode requires /voice toggle off/on...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Feature Request: Toggle-to-talk voice mo...     │ Voice command: toggle on/off instead of ...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: Hold Space not detected in G...     │ /voice mode: "Hold Space to record" does...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode requires /voice toggle off/on...     │ /voice mode: "Hold Space to record" does...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ /voice mode: "Hold Space to record" does...     │ Voice mode: hold-space-to-talk stops res...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: WebSocket blocked by Cloudfl...     │ Voice mode fails with 'Voice connection ...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ /voice command advertised in startup ban...     │ /voice command shows 'Unknown skill: voi...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [DOCS] Voice mode (/voice) has no docume...     │ [DOCS] /voice command missing from built...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ /voice command shows 'Unknown skill: voi...     │ [BUG] voice mode not available...               │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] voice mode not available...               │ [BUG] voiceEnabled: true requires double...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: voiceEnabled: true in settin...     │ [BUG] voiceEnabled: true requires double...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] voiceEnabled: true in settings.jso...     │ [BUG] voiceEnabled: true requires double...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ [BUG] voiceEnabled: true requires double...     │ voiceEnabled setting doesn't activate vo...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: hold-space-to-talk stops res...     │ voiceEnabled setting doesn't activate vo...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ voiceEnabled setting doesn't activate vo...     │ Voice mode Space push-to-talk doesn't wo...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode Space push-to-talk doesn't wo...     │ voiceEnabled: true in settings doesn't i...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Voice Integration │ Voice mode: holding spacebar inserts spa...     │ voiceEnabled: true in settings doesn't i...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] File locking on windows...                │ [BUG] Infinite loop trying to write file...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG] Claude.exe starts process, but no ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]  Context limit reached in under 1 ...     │ [Bug] Context limit exhaustion within ~1...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Windows 10/11 PowerShell/CMD claud...     │ [BUG] Windows: Input field unresponsive ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] claude code with vs code extension...     │ [BUG] Claude.exe starts process, but no ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Named sessions not appearing in /r...     │ claude --resume doesn't show all session...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] claude.ai and Claude Code show dif...     │ [BUG] Same account, different usage stat...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Windows: Input field unresponsive ...     │ [BUG] Claude code 2.1.32 chat typing is ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Claude Code excessive limits usage in re...     │ [BUG] Same account, different usage stat...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug Report] invalid_request_error","mes...     │ API Error 400: text content blocks must ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ API Error 400: text content blocks must ...     │ API Error 400: text content blocks must ...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Unable to return back to team lead...     │ Team-mode session becomes unresponsive a...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude code 2.1.32 chat typing is ...     │ [BUG] CLI freezing completely in long co...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] /resume command not displaying rec...     │ claude --resume doesn't show all session...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Bug with image upload on cc for vs...     │ [BUG] Image upload fails with API Error ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] CLAUDE.md instructions to not crea...     │ [BUG] MEMORY.md is not loaded into syste...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Flaky VS Code IDE integration — se...     │ [BUG] It's hanging again in vscode as of...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Hit Current Session Limit wrong re...     │ [BUG] Limit message providing weekly lim...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Session Disappeared After Logout /...     │ claude --resume doesn't show all session...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ claude --resume doesn't show all session...     │ Session missing from resume list despite...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Image paste from clipboard (Cmd+V)...     │ [BUG] Giving claude code a file path get...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Rate limit error despite low API u...     │ Opus 4.6 1M context model unusable on Ma...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Unable to connect to API (ECONNRES...     │ [BUG]  - Intermittent ECONNRESET / "unde...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] StatusLine not showing correct val...     │ [BUG] Status line not refreshed after /n...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] "Failed to load session" — Consist...     │ [BUG] Claude Code stays frozen when load...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Anthropic API Error: Rate limit re...     │ [Bug] Anthropic API Error: Rate limit re...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Conversation history is lost in VS...     │ [BUG] Claude.ai chat history loss...            │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Session history lost after updating to v...     │ Claude Desktop update loses Code session...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Session usage counters reset      ...     │ [BUG] usage limit / session management b...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Hey claude, I bought a subscriptio...     │ [BUG] All extra usage money disappeared ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] VSCode: sessions-index.json severe...     │ VSCode extension silently drops recent s...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Opus[1m] not available even though...     │ [BUG] Opus 4.6 with 1M context is not av...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] It's hanging again in vscode as of...     │ [BUG] The Claude Code Extension for VS C...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Claude Desktop update loses Code session...     │ [BUG] Claude Code desktop app session li...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] #14593 is still a bug...                  │ [BUG]...                                        │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]  - Intermittent ECONNRESET / "unde...     │ [BUG] IN VS CODE CLAUDE EXTENSION GETTIN...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] The Claude Code Extension for VS C...     │ [BUG] IN VS CODE CLAUDE EXTENSION GETTIN...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Read tool on malformed image file ...     │ Read tool: oversized images cause unreco...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] ExitPlanMode skips approval prompt...     │ [Bug] ExitPlanMode skips approval dialog...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Session becomes permanently broken with ...     │ Read tool: oversized images cause unreco...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Anthropic API Error: Rate limit re...     │ [BUG] /usage and /status return 429 rate...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Failed to load session - Claude Code Des...     │ Claude Desktop: disclaimer helper blocke...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ You've hit your limit · resets 8am (Asia...     │ [Bug] Anthropic API Error: Rate limit re...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ h...                                            │ ML...                                           │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] ExitPlanMode skips approval dialog...     │ [BUG] Accepting ExitPlanMode with 'clear...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Status line token count not refreshed af...     │ Custom statusline not refreshed after /c...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Session missing from resume list despite...     │ /resume loads wrong session when continu...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] When a conversation gets large eno...     │ [BUG] Compact failed meaning that there ...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Claude Code download failed in Cla...     │ [BUG] "Claude Desktop Failed to Launch: ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Read tool: oversized images cause unreco...     │ Resumed sessions with many large images ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude Code kicks in /extra-usage ...     │ [BUG] Require consent when switching to ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] cannot expand extra message in Ask...     │ [BUG] AskUserQuestion tool returns empty...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG]...                                        │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Compact failed meaning that there ...     │ [BUG] Claude Code forgets persistent mem...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Login flow for VS code extension f...     │ [BUG] After claude auth logout , next lo...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG]...                                        │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ AskUserQuestion returns empty success wh...     │ [BUG] AskUserQuestion tool returns empty...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ /resume loads wrong session when continu...     │ [BUG] [Root Cause Analysis Included] Ses...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Not able to browse plugin...              │ [BUG] Windows: Cowork plugin marketplace...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Status line model display updates global...     │ Status line model display syncs across p...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] IN VS CODE CLAUDE EXTENSION GETTIN...     │ [BUG] [BUG] All new claude CLI processes...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG] Claude Code stays frozen when load...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude Code interactive TUI immedi...     │ [BUG] Interactive TUI hangs on startup; ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] "Your account does not have access...     │ [BUG] Claude Max 20x subscription not re...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude Desktop fails to launch whe...     │ [BUG] Claude Code desktop stuck on "Clau...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] 2.1.69 TUI hangs on Windows due to...     │ [BUG] Claude Code stays frozen when load...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude Code stays frozen when load...     │ [BUG] Interactive TUI hangs on startup; ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] /usage and /status return 429 rate...     │ [BUG] API Error: Rate limit reached on f...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Interactive TUI hangs on startup; ...     │ [BUG] [Windows] Interactive TUI freezes ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Anthropic API Error: Rate Limit Re...     │ [BUG] [BUG] All new claude CLI processes...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ claude --resume hangs uninterruptibly wh...     │ [BUG] claude --continue hangs in directo...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] "Tool loaded." confirmation render...     │ [Bug] "Tool loaded." output from ToolSea...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG]...                                        │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Max 20x: ~5x increase in usage con...     │ [BUG] Max x20 plan — 5-hour quota consum...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude Code desktop stuck on "Clau...     │ [BUG] Claude Code desktop app session li...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] [BUG] All new claude CLI processes...     │ [Bug] Anthropic API Error: Rate limit re...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude unable to run any bash comm...     │ [BUG]...                                        │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG] Regression in 2.1.72 (VS Code, Bed...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] OAuth URL printed in the console o...     │ [BUG] API Error 401 - OAuth error...            │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Dotted background removed from Cod...     │ [BUG] Dotted background removed from Cod...     │       0.98 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Cowork VM fails with HCS 0x800707d...     │ [BUG]...                                        │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Claude Code repeatedly requests pl...     │ [Bug] Claude Code intermittently fails t...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] The /btw command is not working...        │ /btw command blocks instead of answering...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG] CoworkVMService Running but App Re...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Regression in 2.1.72 (VS Code, Bed...     │ [BUG] [VSCode Extension 2.1.72] Bedrock ...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] API Error 401 - OAuth error...            │ [BUG]...                                        │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG] OAuth authentication failure - hou...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Accepting ExitPlanMode with 'clear...     │ [BUG] If default perm mode == plan mode ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] OAuth authentication failure - hou...     │ BUG] Claude Code hangs on launch — OAuth...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] CoworkVMService Running but App Re...     │ [BUG] Cowork "Virtualization is not avai...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Cowork "Virtualization is not avai...     │ [BUG]...                                        │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Anthropic API Error: Rate limit re...     │ [Bug] Anthropic API Error: Rate limit re...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] ArrayBuffers spiked to 13.2 GB on ...     │ [BUG] Rapid Accumulation of Claude Code ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ /btw command blocks instead of answering...     │ /btw command fails with "Unknown skill: ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] /btw slash command suggested in ti...     │ Bug  - /btw is suggested by not supporte...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Rapid Accumulation of Claude Code ...     │ [BUG]...                                        │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Infinite loop in plan acceptance f...     │ [Bug] Plan mode fails to exit with auto-...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG]  (Windows 10 Pro x64, Hyper-V full...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Anthropic API Error: Rate limit re...     │ [Bug] Anthropic API Error: Rate limit pe...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Regression v2.1.74: ~3% quota cons...     │ [BUG] Max x20 plan — 5-hour quota consum...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Auto Mode sends unsupported "afk-m...     │ [Bug] Claude Code Extension v2.1.45 send...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Plan mode ExitPlanMode repeatedly reject...     │ Plan mode creates endless loop when Exit...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Anthropic API Error: Rate limit pe...     │ [Bug] Anthropic API Error: Rate limit re...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Mac OS App, blank screen after giv...     │ [BUG] Title: [BUG] Blank screen on launc...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ High memory usage on short session + hea...     │ [BUG]...                                        │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Authentication issue with Visual S...     │ [BUG] OAuth access token not auto-refres...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG] No Bash output - Claude Code v2.1....     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] OAuth refresh token not auto-refre...     │ [BUG] OAuth access token not auto-refres...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]...                                        │ [BUG] CRAZYE MEMORY LEAK. Can't use Clau...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Resumed sessions with many large images ...     │ Session becomes permanently unrecoverabl...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Cowork: yukonSilver not supported ...     │ [BUG] Cowork and Code don't work in Wind...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] "Claude Code Desktop on macOS alwa...     │ [BUG] Claude Code Desktop fails with "Fa...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] issue #33120 - API Error: Rate lim...     │ [BUG] API Error: Rate limit reached on f...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Compacting conversation started at...     │ [BUG] Compaction, File upload issue....         │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Past Conversations empty on Window...     │ [BUG] VSCode: sessions started with slas...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Misspelled slash command as first ...     │ [BUG] VSCode: sessions started with slas...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]  (Windows 10 Pro x64, Hyper-V full...     │ [BUG] Virtualization is not available...        │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude Code Desktop fails with "Fa...     │ [BUG]  Claude Code tab "Failed to load s...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] OAuth access token not auto-refres...     │ [BUG] VS Code Extension OAuth broken on ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Opus 4.6 with 1M context is not av...     │ Opus 4.6 with 1M context unavailable for...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] The extension 'Claude Code for VS ...     │ [BUG] Claude code VS Code extension erro...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [Bug] Anthropic API Error: Rate limit re...     │ [BUG] API Error: Rate limit reached on f...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Opus 4.6 returns "Rate limit reach...     │ [BUG] API Error: Rate limit reached on f...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] VSCode session history labels chan...     │ [BUG] VSCode: sessions started with slas...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG]  Claude Code tab "Failed to load s...     │ [BUG] Claude Desktop: "failed to launch"...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] CRAZYE MEMORY LEAK. Can't use Clau...     │ [BUG] Memory leak on Ubuntu...                  │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] API Error: Rate limit reached on f...     │ [BUG] API Rate limit even if I just star...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ Credit balance is too low...                    │ Credit balance is too low...                    │       1.00 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Virtualization is not available...        │ [BUG] Cowork and Code don't work in Wind...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Opus 4.6 (1M context) model varian...     │ [BUG] API Rate limit even if I just star...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] Claude code VS Code extension erro...     │ [BUG] Claude Code for VS Code extension ...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Bugs              │ [BUG] VS Code Extension OAuth broken on ...     │ VS Code extension login sets subscriptio...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Windows: Claude startup welcome/he...     │ Welcome screen not showing on Windows (M...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [Feature] Support semantic prompt zones ...     │ [Feature Request] Emit OSC prompt marker...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Shift enter sends new message, ins...     │ Shift+Return no longer creates newline i...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Terminal tab title shows static 'claude ...     │ Allow customizing or disabling terminal ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ statusLine hook output: leading whitespa...     │ Status line: support left/right alignmen...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ VS Code diff preview tab regression in v...     │ [BUG] File edit diff tab no longer opens...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Allow customizing or disabling terminal ...     │ Allow plugins/users to customize termina...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Arabic (RTL) text is rendered reve...     │ [BUG] RTL (Right-to-Left) text rendering...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] RTL (Right-to-Left) text rendering...     │ [BUG]  RTL text (Hebrew/Arabic) broken i...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG]  RTL text (Hebrew/Arabic) broken i...     │ RTL (Hebrew/Arabic) text renders backwar...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ RTL (Hebrew/Arabic) text renders backwar...     │ [BUG] RTL (Hebrew) text renders reversed...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] RTL (Hebrew) text renders reversed...     │ [BUG] RTL (Persian/Farsi) text rendering...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] RTL (Persian/Farsi) text rendering...     │ [BUG] Arabic (RTL) text appears reversed...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Arabic (RTL) text appears reversed...     │ [BUG] RTL text direction broken in chat ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Hebrew (RTL) text displays incorre...     │ [BUG] RTL text direction broken in chat ...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Text output adds leading spaces and embe...     │ [BUG] Claude CLI adds special chars when...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] RTL text direction broken in chat ...     │ [BUG] RTL text direction not supported i...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] RTL text direction not supported i...     │ [BUG] "Kurdish (RTL) text displays LTR i...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Ctrl+L should preserve terminal scrollba...     │ [FEATURE] Ctrl+l for clearing the view i...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] "Kurdish (RTL) text displays LTR i...     │ [BUG] Arabic (RTL) text is reversed/mirr...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Arabic (RTL) text is reversed/mirr...     │ RTL text (Persian/Kurdish/Arabic) displa...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ RTL text (Persian/Kurdish/Arabic) displa...     │ [BUG] RTL (Hebrew/Arabic) text renders r...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] RTL (Hebrew/Arabic) text renders r...     │ [BUG] Arabic text appears reversed/mirro...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ 3 VS Code windows open on every Claude C...     │ [BUG] Windows: CLI spawns 3 empty VSCode...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Windows: CLI spawns 3 empty VSCode...     │ Starting Claude Code in VSCode integrate...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Starting Claude Code in VSCode integrate...     │ CLI started in VS Code integrated termin...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ CLI started in VS Code integrated termin...     │ [BUG]  Running claude code in VS Code in...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG]  Running claude code in VS Code in...     │ [Bug] Windows: 3 blank VS Code windows s...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [Bug] Windows: 3 blank VS Code windows s...     │ VS Code: 3 blank windows open when launc...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Support cmux as a terminal backend for a...     │ Support cmux as a terminal backend for a...     │       0.98 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Shift+Return no longer creates newline i...     │ Shift+Enter no longer inserts newline in...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Shift+Enter no longer inserts newline in...     │ [BUG] newline in vscode extension with s...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] newline in vscode extension with s...     │ [BUG]  Shift+Enter no longer inserts new...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG]  Shift+Enter no longer inserts new...     │ [BUG] Shift+Ent no longer working in 2.1...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Shift+Ent no longer working in 2.1...     │ [Bug] Shift+Enter no longer triggers new...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Differential view in Edit tool sto...     │ [BUG] File edit diff tab no longer opens...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [Bug] CLI freezes on text paste input...        │ Terminal freezes on paste in Cursor inte...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Image paste (Ctrl+V) stopped working in ...     │ Alt+V image paste stopped working on Win...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ VS Code: 3 blank windows open when launc...     │ Claude CLI opens empty VSCode windows wh...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ /config dialog immediately dismissed wit...     │ [BUG] /config dialog immediately dismiss...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Option+Delete (word delete) stopped work...     │ Support Option+Delete / Ctrl+Delete for ...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [Bug] Scroll position jumps when Claude ...     │ [BUG] Terminal scrollback cleared mid-se...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Terminal scrollback cleared mid-se...     │ [BUG] Forces scroll to top when outputti...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Forces scroll to top when outputti...     │ [BUG] SCROLL INTO-TOP ALWAYS ON CLAUDE-C...     │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Feature: Keyboard shortcut to toggle IDE...     │ [FEATURE] Keyboard shortcut to toggle ID...     │       0.98 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] SCROLL INTO-TOP ALWAYS ON CLAUDE-C...     │ [BUG]  CLI crazy scrolling...                   │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ [BUG] Arabic RTL text still renders reve...     │ [BUG] Arabic text appears reversed/mirro...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Allow plugins/users to customize termina...     │ Feature request: option to disable termi...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Terminal Bugs     │ Terminal freezes on paste in Cursor inte...     │ [BUG] Terminal freeze on paste in Cursor...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [Bug] Claude in Chrome fails when Claude...     │ [BUG] MCP tools fail with "Browser exten...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ VS Code Extension: MCP server claude-vsc...     │ [BUG] VSCode extension failing to connec...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome issue...                                 │ Claude in Chrome: browser extension not ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] MCP tools fail with "Browser exten...     │ Claude in Chrome extension not connectin...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome extension not connectin...     │ [Windows] Chrome integration broken - MC...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [Windows] Chrome integration broken - MC...     │ Chrome Extension: EADDRINUSE - Native Ho...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] VSCode extension failing to connec...     │ [BUG] Chrome MCP tools never load in VS ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome Extension: EADDRINUSE - Native Ho...     │ Claude in Chrome MCP - Browser extension...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Chrome native host crashes with Bu...     │ [BUG] Chrome native host crashes with EA...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome extension connection drops when r...     │ Claude in Chrome extension not connectin...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome MCP - Browser extension...     │ Claude in Chrome: browser extension not ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome: browser extension not ...     │ Claude in Chrome extension not connectin...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ MCP server not receiving environment var...     │ MCP server not receiving environment var...     │       1.00 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] MCP tools not available in VS Code...     │ [BUG] Chrome MCP tools never load in VS ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ getSocketPaths() missing Windows named p...     │ [BUG] Chrome native host crashes with EA...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Chrome native host crashes with EA...     │ Claude in Chrome: native host crashes on...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome extension not connectin...     │ [BUG] Chrome MCP tools never load in VS ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome: native host crashes on...     │ [BUG] Chrome MCP tools never load in VS ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] " Claude in Chrome extensio...            │ Claude in Chrome: 'Browser extension is ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Chrome MCP tools never load in VS ...     │ Windows: Chrome extension never connects...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Windows: Chrome extension never connects...     │ [BUG] Claude-in-Chrome: Browser extensio...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Claude-in-Chrome: Browser extensio...     │ Claude in Chrome: 'Browser extension is ...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome: 'Browser extension is ...     │ Chrome extension native messaging works ...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome extension native messaging works ...     │ [BUG] Claude in Chrome extension cannot ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] MCP OAuth tokens without expires_i...     │ MCP OAuth token refresh not persisting f...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] MCP Streamable HTTP client does no...     │ [BUG] Claude.ai MCP Client: Non-determin...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ MCP OAuth token refresh not persisting f...     │ MCP OAuth tokens not auto-refreshing des...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ /remote-control (/rc) not recognized as ...     │ [Bug] Remote Control unavailable despite...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control session not visible in se...     │ Remote Control: session not connecting f...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude API" displayed instead of "Max" p...     │ Remote Control returns "not yet availabl...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control: session not connecting f...     │ [Bug] Code tab only displays GitHub conn...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control returns "not yet availabl...     │ [Bug] Remote Control unavailable despite...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [Bug] Remote Control unavailable despite...     │ Claude Code shows "Claude API" instead o...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Remote control (/rc) not supported...     │ [BUG] /remote-control (or /rc) raise err...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [Bug] Remote Control unavailable on Max ...     │ Remote Control not enabled for Max 20x s...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control not enabled for Max 20x s...     │ [Feature Request] Enable Remote Control ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Claude in Chrome: Tab groups don't...     │ [BUG] Claude in Chrome MCP returns stale...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [Feature Request] Enable Remote Control ...     │ [Feature Request] Remote Control early a...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] claude remote-control...                  │ remote-control: "node: bad option: --sdk...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Remote Control not enabled for Max...     │ Claude Code shows "Claude API" instead o...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Add automatic MCP server health check on...     │ [FEATURE] Required MCP servers — block s...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [Bug] Chrome extension browser tool show...     │ Chrome integration regression: "Invalid ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ remote-control: "node: bad option: --sdk...     │ remote-control: session spawn fails on W...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ HTTP MCP servers with OAuth: tools not r...     │ HTTP MCP server tools not exposed to mod...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude Code shows "Claude API" instead o...     │ Remote Control not enabled on Max plan: ...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [Bug] Remote Control feature disabled: t...     │ Remote Control not enabled on Max plan a...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ remote-control: session spawn fails on W...     │ Remote Control fails: node: bad option: ...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control fails: node: bad option: ...     │ [BUG] Remote Control fails with 'bad opt...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ "Enable Remote Control for all sessions"...     │ [BUG] Remote Control: session permanentl...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG][BUG] Claude in Chrome (Cowork) MCP...     │ Chrome integration regression: "Invalid ...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ OAuth login fails in headless/container ...     │ Claude Code ignores ANTHROPIC_API_KEY wh...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Remote Control fails with "Bridge ...     │ [BUG] remote-control fails: bridge spawn...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome MCP never connects desp...     │ Claude-in-Chrome: extension not connecte...     │       0.96 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote-control bridge spawn missing cli....     │ [BUG] remote-control fails: bridge spawn...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Remote Control fails with 'bad opt...     │ claude remote-control fails with bad opt...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ claude remote-control fails with bad opt...     │ [BUG]...                                        │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG]...                                        │ [BUG] Remote-control fails with bad opti...     │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Remote-control fails with bad opti...     │ [BUG] /remote-control (or /rc) raise err...     │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome integration regression: "Invalid ...     │ Claude in Chrome: Bridge WebSocket rejec...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Google Drive connector shows conne...     │ Google Drive claude.ai connector not loa...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Team member agents on Windows cann...     │ [BUG]  Claude in Chrome: "Browser extens...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] /remote-control (or /rc) raise err...     │ [BUG] Session failed: bad option: --sdk-...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Session failed: bad option: --sdk-...     │ [BUG] remote-control fails: bridge spawn...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome: Bridge WebSocket rejec...     │ Chrome extension bridge "Invalid token o...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ chrome-devtools MCP ignores user-specifi...     │ Chrome MCP server never auto-initializes...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude-in-Chrome: extension not connecte...     │ [BUG] Claude in Chrome MCP fails to conn...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome extension bridge "Invalid token o...     │ [BUG] Chrome extension bridge "Invalid t...     │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Chrome extension bridge "Invalid t...     │ [BUG]  Claude in Chrome: "Browser extens...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control not enabled on Max plan: ...     │ Remote Control not enabled on Max plan a...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Remote Connection / Mobile App...         │ [BUG] Remote Control: automatic reconnec...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ remote-control environments expire every...     │ remote-control: Environment expires serv...     │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Claude in Chrome MCP fails to conn...     │ [BUG]  Claude in Chrome: "Browser extens...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG]  Claude in Chrome: "Browser extens...     │ Claude in Chrome: extension not connecte...     │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control not enabled on Max plan a...     │ Remote Control not available on Max plan...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control: Multiple stability and u...     │ [BUG] Remote Control: automatic reconnec...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome: extension not connecte...     │ [BUG] Claude Chrome extension renders bl...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote-control: Sending image from mobil...     │ Remote control: image base64 data arrive...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] /remote-control or /rc do not appe...     │ Remote Control not available on Max plan...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] MCP server with SSE/HTTP transport...     │ [BUG] MCP HTTP transport polls resources...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Remote Control: automatic reconnec...     │ Remote Control disconnects during active...     │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome extension connects then immediate...     │ Claude-in-Chrome: connection fails when ...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control not available on Max plan...     │ [BUG] Remote Control "not yet enabled" o...     │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Support configurable Chrome binary path ...     │ Claude-in-Chrome: connection fails when ...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Chrome extension reconnect fails d...     │ Claude in Chrome: bridge feature flag bl...     │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome: bridge feature flag bl...     │ Chrome MCP server never auto-initializes...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Chrome MCP server never auto-initializes...     │ Claude-in-Chrome: connection fails when ...     │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Remote Control disconnects during active...     │ [BUG] Remote Control: session permanentl...     │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ [BUG] Chrome native messaging host crash...     │ /chrome integration: chrome-native-host ...     │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude-in-Chrome: connection fails when ...     │ Claude in Chrome: CLI never connects to ...     │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Networking Bugs   │ Claude in Chrome: CLI never connects to ...     │ Claude in Chrome: extension never calls ...     │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞!@#$%*{{Lufthansa Infolinia Polska}}📞!@...   │ 📞!@#$%*{{British Airways Infolinia Polsk...    │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞!@#$%*{{British Airways Infolinia Polsk...    │ 📞!@#$%*{{Jak skontaktować się z American...    │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞!@#$%*{{Jak skontaktować się z Qatar Ai...    │ 📞!@#$%*{{Jak skontaktować się z American...    │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞!@#$%*{{Jak skontaktować się z American...    │ 📞@#$!%{‘lot polish infolinia polska’} 📞@...   │       0.93 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞@#$!%{‘lot polish infolinia polska’} 📞@...   │ 📞@#$!%{‘Qatar Airways polish infolinia p...    │       0.89 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞@#$!%{‘Qatar Airways polish infolinia p...    │ 📞@#$!%{‘Turkish Airlines polish infolini...    │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞@#$!%{‘Turkish Airlines polish infolini...    │ 📞@#$!%{‘United Airlines polish infolinia...    │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞@#$!%{‘United Airlines polish infolinia...    │ 📞@#$!%{‘American Airlines polish infolin...    │       0.97 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞@#$!%{‘American Airlines polish infolin...    │ 📞@#$!%{‘Air Arabia polish infolinia pols...    │       0.95 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞@#$!%{‘Air Arabia polish infolinia pols...    │ 📞@#$!%{‘Air Serbia polish infolinia pols...    │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 📞@#$!%{‘Air Serbia polish infolinia pols...    │ @#〈//v//Delta infolinia polska!@#\\v\\〉J...   │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 〈//v//@#Tap Air Portugal infolinia polsk...    │ @#〈//v//Delta infolinia polska!@#\\v\\〉J...   │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ @#〈//v//Delta infolinia polska!@#\\v\\〉J...   │ 〈//v//@#%Tap Air Portugal infolinia pols...    │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 〈//v//@#%Tap Air Portugal infolinia pols...    │ !@#$lot polish infolinia polska’!@#$}Jak...     │       0.86 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ !@#$lot polish infolinia polska’!@#$}Jak...     │ @#〈//v//Qatar Airways Infolinia Polska!@...    │       0.91 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ @#〈//v//Qatar Airways Infolinia Polska!@...    │ <@#【Telefon-Turkish-Airlines-Infolinii】>...   │       0.88 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ <@#【Telefon-Turkish-Airlines-Infolinii】>...   │ <@##@$!【Telefon-LOT-Infolinia】>#@$!Jak s...   │       0.92 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ <@##@$!【Telefon-LOT-Infolinia】>#@$!Jak s...   │ 《:: [Lufthansa Telefon || Infolinia 24h]...    │       0.94 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 《:: [Lufthansa Telefon || Infolinia 24h]...    │ 〈//v//@#📞@【Lot(+48)Polish(+48)Telefon】 I... │       0.87 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 〈//v//@#📞@Qatar Airways Infolinia 〈//v//...  │ 〈//v//@#📞@【Lot(+48)Polish(+48)Telefon】 I... │       0.85 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 〈//v//@#📞@【Lot(+48)Polish(+48)Telefon】 I... │ 〈//v//【Air France(+48)Polish(+48)Telefon...   │       0.90 │
├───────────────────┼─────────────────────────────────────────────────┼─────────────────────────────────────────────────┼────────────┤
│ Customer Support  │ 〈//v//【Air France(+48)Polish(+48)Telefon...   │ 〈//v//@【United Airlines(+48)Polish(+48)T...   │       0.89 │
└───────────────────┴─────────────────────────────────────────────────┴─────────────────────────────────────────────────┴────────────┘
╭──────────────────────────────────────────────────────────────────────────────────────────────────────────── Hypothesis Verdict ────────────────────────────────────────────────────────────────────────────────────────────────────────────╮
│                                                                                                                                                                                                                                            │
│     Final Verification Report (ISSUE)                                                                                                                                                                                                      │
│                                                                                                                                                                                                                                            │
│     • Temporal Echoes: 740 detected.                                                                                                                                                                                                       │
│       (Clusters of high-similarity work appearing in short windows.)                                                                                                                                                                       │
│                                                                                                                                                                                                                                            │
│     • Treadmill Probability: HIGH                                                                                                                                                                                                          │
│                                                                                                                                                                                                                                            │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯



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

