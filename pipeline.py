"""
Two-agent pipeline orchestrator.

This is the "manual chaining" version described in the assignment:
Agent 1's full output becomes Agent 2's full input, with no
framework in between. Deliberately dependency-light (no LangChain)
so the control flow is fully visible in ~40 lines -- swap in a
LangChain AgentExecutor / graph later if you need branching, tool
calls, or more than two agents; the agent modules themselves don't
change either way.

Usage:
    python pipeline.py "Topic goes here"
    python pipeline.py "Topic 1" "Topic 2" "Topic 3"
"""

import sys
import os
import re
from datetime import datetime, timezone

from agents.writer_agent import draft
from agents.editor_agent import review

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "outputs")


def slugify(topic: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", topic.lower()).strip("-")
    return slug[:60]


def run_pipeline(topic: str, save: bool = True) -> dict:
    print(f"\n[Agent 1 - Writer] Drafting: {topic!r}")
    raw_draft = draft(topic)
    print(f"[Agent 1 - Writer] Done ({len(raw_draft.split())} words)")

    print("[Agent 2 - Editor] Reviewing draft...")
    result = review(raw_draft)
    final_draft = result.get("final_draft", "")
    print(f"[Agent 2 - Editor] Done ({len(final_draft.split())} words, "
          f"{len(result.get('changes_made', []))} changes logged)")

    run = {
        "topic": topic,
        "raw_draft": raw_draft,
        "critique_notes": result.get("critique_notes", []),
        "changes_made": result.get("changes_made", []),
        "final_draft": final_draft,
    }

    if save:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        path = os.path.join(OUTPUT_DIR, f"{slugify(topic)}.md")
        with open(path, "w", encoding="utf-8") as f:
            f.write(render_run_markdown(run))
        print(f"Saved run to {path}")

    return run


def render_run_markdown(run: dict) -> str:
    changes = "\n".join(f"- {c}" for c in run["changes_made"]) or "- (none logged)"
    critique = "\n".join(f"- {c}" for c in run["critique_notes"]) or "- (none logged)"
    return f"""# Run: {run['topic']}
Generated: {datetime.now(timezone.utc).isoformat()}

## Agent 1 (Writer) -- raw draft
{run['raw_draft']}

---

## Agent 2 (Editor) -- critique notes
{critique}

## Agent 2 (Editor) -- changes made
{changes}

## Agent 2 (Editor) -- final draft
{run['final_draft']}
"""


if __name__ == "__main__":
    topics = sys.argv[1:] or [
        "How AI agents are changing software development in 2026",
        "The case for investing in urban green spaces",
    ]
    for t in topics:
        run_pipeline(t)
