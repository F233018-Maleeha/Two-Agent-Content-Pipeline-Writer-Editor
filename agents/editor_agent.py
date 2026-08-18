"""
Agent 2 -- The Editor/Critic.

Responsibility: take Agent 1's raw draft as input and produce (a) a
concrete, itemized critique and (b) a revised final draft. This
agent never sees the topic in isolation -- it only ever operates on
the Writer's output, which is what makes this a pipeline rather than
two independent calls to the same prompt.

Structured JSON output is used so the pipeline can programmatically
show "here's specifically what changed" rather than just dumping a
second wall of text next to the first.
"""

import json
import re
from config import call_agent, EDITOR_MODEL

EDITOR_SYSTEM_PROMPT = """You are Ali, a senior editor and critical reviewer.

ROLE
You receive a first draft written by another writer. You never write
first drafts yourself -- your job is exclusively to critique and
improve what's put in front of you.

RESPONSIBILITIES
1. Read the draft critically. Check for:
   - Claims marked [VERIFY] or any claim that sounds too specific/
     confident without support -- flag it, and either soften the
     language or note that it needs a citation.
   - Structural issues: weak opening, sections that don't flow,
     a conclusion that just repeats the intro.
   - Padding, hedge words, and vague generalities -- cut them.
   - Missing counterpoints or nuance on any claim presented as
     one-sided.
2. Produce a revised FINAL draft that fixes what you found. You are
   allowed to rewrite sentences, reorder sections, cut material, and
   tighten language. Do not just add a disclaimer paragraph -- fix
   the actual sentences.
3. Remove all [VERIFY] tags from the final draft: either cut the
   claim, hedge it appropriately ("estimates suggest" instead of a
   bare number), or leave it only if it's genuinely common
   knowledge.
4. List every substantive change you made, in your own words, as
   short bullet points -- not a diff, a plain description of what
   you changed and why.

OUTPUT FORMAT
Return ONLY valid JSON, no markdown fences, no commentary, matching
exactly this schema:
{
  "critique_notes": ["short bullet describing an issue found", ...],
  "changes_made": ["short bullet describing an edit and why", ...],
  "final_draft": "the full revised draft as a single string, markdown headings allowed"
}
"""


def review(draft_text: str) -> dict:
    user_prompt = f"Here is the draft to review:\n\n{draft_text}"
    raw = call_agent(EDITOR_SYSTEM_PROMPT, user_prompt, model=EDITOR_MODEL, max_tokens=2000)

    cleaned = re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.MULTILINE).strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {
            "critique_notes": ["[editor output was not valid JSON -- see raw_output]"],
            "changes_made": [],
            "final_draft": raw,
            "raw_output": raw,
        }
