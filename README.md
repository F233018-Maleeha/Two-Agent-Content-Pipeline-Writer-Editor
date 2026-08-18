# Two-Agent Content Pipeline: Writer → Editor

A minimal, dependency-light demonstration of **agentic / multi-agent orchestration**: two specialized AI agents chained together, where Agent 1's full output becomes Agent 2's full input.

> One prompt → one answer is the old pattern. This repo implements the newer pattern: a small team of narrowly-scoped agents, each with its own persona and responsibility, handing work off to the next.

## Architecture

```
   topic (string)
        │
        ▼
┌───────────────────┐
│  Agent 1: Writer   │   persona: "Sara", content strategist
│  drafts a          │   responsibility: structure + ideas only
│  first-draft       │   marks uncertain claims with [VERIFY]
└─────────┬──────────┘
          │  raw_draft (full text)
          ▼
┌───────────────────┐
│ Agent 2: Editor/   │   persona: "Ali", senior editor
│ Critic             │   responsibility: critique + rewrite
│ reviews & rewrites │   returns structured JSON: notes, changes, final draft
└─────────┬──────────┘
          │
          ▼
   final_draft + change log
```

his is a manual two-step chain, not a LangChain AgentExecutor — deliberately. For a fixed two-step pipeline, one Python function executing real live API requests to Gemini and Groq in sequence is the whole orchestration layer you need, and it's fully readable in pipeline.py (~40 lines). The agent modules (agents/writer_agent.py, agents/editor_agent.py) are decoupled from the orchestrator, so swapping this for a LangChain graph later — if you add branching, tool calls, or a third agent — doesn't require touching them.

## Why two agents instead of one better prompt

You could try to get one prompt to "write and also fact-check and also tighten the prose and also add counterpoints." In practice this reliably produces worse results than splitting it, for the same reason a human writer doesn't review their own copy in isolation forever: a model reviewing its own output shares the same blind spots that produced the output in the first place. Giving Agent 2 a distinct persona, a narrower job, and no visibility into the topic prompt — only the draft itself — forces it to make genuine, unscripted API calls to evaluate and react to the generated text as written rather than defend intent.

## Repo structure

```
.
├── agents/
│   ├── writer_agent.py     # Agent 1 — system prompt + draft()
│   └── editor_agent.py     # Agent 2 — system prompt + review()
├── config.py                # shared client, model config, call_agent()
├── pipeline.py               # orchestrator + CLI entrypoint
├── outputs/                  # saved run artifacts (draft, critique, final)
├── REPORT.md                 # comparison of raw vs. edited output, 2 topics
├── requirements.txt
└── .env.example
```

## Setup

```bash
git clone <this-repo>
cd two-agent-pipeline
pip install -r requirements.txt
cp .env.example .env        
```

## Run

```bash
# default: runs both demo topics used in REPORT.md
python pipeline.py

# or supply your own topic(s)
python pipeline.py "Why standing desks are overrated"
python pipeline.py "Topic one" "Topic two" "Topic three"
```

Each run prints progress from both agents to stdout and saves a full markdown record (raw draft, editor's critique notes, editor's change log, final draft) to `outputs/<topic-slug>.md`.

## Agent responsibilities at a glance

| | Agent 1 — Writer ("Sara") | Agent 2 — Editor/Critic ("Ali") |
|---|---|---|
| Sees | topic only | Agent 1's full draft only (not the topic) |
| Job | structure, ideas, examples, first pass | critique, fact-hedge, tighten, rewrite |
| Explicitly told NOT to do | polish, fact-check, self-edit | invent new content from scratch |
| Output | plain markdown draft | structured JSON: critique notes, changes made, final draft |

## Sample runs

Two full runs (raw draft → critique → final) are saved in [`outputs/`](outputs/) and compared in [`REPORT.md`](REPORT.md):

1. *How AI agents are changing software development in 2026*
2. *The case for investing in urban green spaces*

## Notes on this implementation

- Structured JSON output from the Editor (rather than free text) is a deliberate choice — it lets the pipeline programmatically show *what* changed instead of just printing a second wall of text next to the first.
- The Writer is explicitly instructed to mark uncertain claims with `[VERIFY]`. This gives the Editor a concrete, mechanical thing to check on every run instead of relying on it to notice unsupported claims unprompted.
- `call_agent()` in `config.py` is the single point where both agents make their API call — model name, max tokens, and API key handling live in one place so each agent module stays focused on its prompt and persona, not plumbing.

## Author

Maleeha Saleem