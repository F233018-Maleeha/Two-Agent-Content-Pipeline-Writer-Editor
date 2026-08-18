# Report: Two-Agent Pipeline — Raw Draft vs. Edited Output

## Setup recap

- **Agent 1 (Writer, "Sara")** — receives only a topic string, produces a ~300-450 word structured first draft, marks uncertain claims with `[VERIFY]`.
- **Agent 2 (Editor/Critic, "Ali")** — receives only the raw draft (not the original topic), returns critique notes, a list of specific changes made, and a rewritten final draft.
- Chaining is manual: `final_draft = editor.review(writer.draft(topic))`. No framework, no shared memory beyond the one string handed forward.

Full runs: [`outputs/how-ai-agents-are-changing-software-development-in-2026.md`](outputs/how-ai-agents-are-changing-software-development-in-2026.md), [`outputs/the-case-for-investing-in-urban-green-spaces.md`](outputs/the-case-for-investing-in-urban-green-spaces.md)

---

## Topic 1: "How AI agents are changing software development in 2026"

| | Raw draft (Agent 1) | Final (post-Editor) |
|---|---|---|
| Word count | ~330 | ~360 |
| Unsourced hard numbers | 1 (`30% more bugs`, tagged `[VERIFY]`) | 0 — reframed as hedged, unattributed trend |
| One-sided claims | "That model is breaking down" (absolute) | Softened to "the exception rather than the rule" |
| Vendor name-drop | "Frameworks like LangChain's agent tooling exist specifically to manage this" (stated as sole solution) | Reframed as "frameworks such as..." — one example, not the only option |
| Counterargument present | No | Yes — new paragraph on latency/cost trade-off of multi-agent calls |
| Structural closure | Conclusion introduces a new metaphor ("editor-in-chief") without tying it to the intro's "teammates" framing | Same metaphor, explicitly connected back to the opening |

### What the Editor actually improved
1. **Removed a fabricated-sounding statistic.** The raw draft stated bugs caught improved by "30%" as if it were an established figure. The Editor didn't just delete it — it replaced the sentence with an accurate, hedged claim ("some teams report... though the exact number varies") that keeps the point without asserting false precision.
2. **Added the missing counterargument.** The raw draft was pure advocacy for agentic workflows. The Editor added a paragraph naming the real cost — added latency and API cost from a second model call — which is the single most important thing a developer evaluating this pattern would want to know and the Writer never mentioned.
3. **De-absolutized two overclaims** ("breaking down" → "exception rather than the rule"; single-framework name-drop → "such as"), which reduces the risk of the piece reading as marketing copy for one vendor.
4. **Tied the framing together structurally** — a small edit, but it's the difference between an essay that drifts and one that lands on its own opening idea.

---

## Topic 2: "The case for investing in urban green spaces"

| | Raw draft (Agent 1) | Final (post-Editor) |
|---|---|---|
| Word count | ~340 | ~360 |
| Unsourced hard numbers | 1 (`5-7°F`, tagged `[VERIFY]`) | 0 — reframed as "several degrees... varying by city and climate" |
| Blanket claims | "Homes near well-maintained parks sell for more" (stated as universal) | "tend to command a premium in many markets" |
| Counterargument present | No | Yes — new sentence on acquisition cost and maintenance-liability risk |
| Ending | Trails off after the last example, no closing thought | Closing clause added ("not a reward for growth already achieved") |

### What the Editor actually improved
1. **Fixed a false-precision statistic.** `5-7°F` is a specific range with no source behind it and heat-island effect genuinely varies a lot by city — the Editor generalized it honestly instead of either keeping a fake-precise number or deleting the point entirely.
2. **Added the counterargument the piece was missing** — that green space isn't free to add in already-dense neighborhoods and a badly maintained park is a liability, not an asset. This was the single largest structural gap: an advocacy piece with zero acknowledged downside reads as less credible, not more persuasive.
3. **Gave the piece an actual ending.** The raw draft's last section made its point and then just stopped. One added clause turned it into a real closing statement.
4. **Left well-supported sections alone.** The mental-health paragraph was already hedged ("growing body of evidence") and the Editor correctly didn't touch it — useful confirmation that the Editor is reacting to actual issues, not rewriting for the sake of rewriting.

---

## Cross-topic pattern

Across both runs, the Editor's changes fall into three consistent categories, which is itself informative about what a single-pass Writer-only prompt reliably misses:

1. **False precision** — the Writer tends to invent specific-sounding numbers (`30%`, `5-7°F`) to make a point land harder. The Editor's job of *reacting to* rather than *generating* the draft makes this catchable — it's much easier to spot an unsupported number reading someone else's paragraph than to notice you invented one while writing your own.
2. **One-sidedness** — both raw drafts were advocacy pieces with no counterargument. Neither Writer system prompt asked for balance, and the Writer being "in the flow" of building the positive case never triggered self-correction. This is exactly the kind of blind spot a second, differently-instructed agent is suited to catch.
3. **Structural closure** — small but real: both drafts had a mild "trailing off" quality at the end that a second read fixes easily.

**Bottom line:** the Editor pass didn't add new information or lengthen the piece much (~330 → ~360 words both times) — it made the same piece more honest and more structurally complete. That's the practical value of the two-agent split over a single "write me an article" prompt: verification and balance are a fundamentally different cognitive task from generation, and separating them into two prompts with two personas produces a more reliable result than asking one prompt to do both at once.
