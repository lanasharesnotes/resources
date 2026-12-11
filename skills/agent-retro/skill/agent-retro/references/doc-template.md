# Retro document template

Read this when you write the doc (Step 4 in SKILL.md). The doc is written to the user: "you" means the user. The one exception is the last section, whose bullets are working rules addressed to you, the agent. The doc has no first-person agent narration ("I rewrote...", "I noticed...", "my try/except"): write "the try/except", "the AI".

Treat the doc and its HTML copy as public: they are meant to be shared. See "Privacy" below.

## File names

`retro-YYYY-MM-DD-<project-slug>.md`, where the date is the day you write the retro. Use the same base name for the `.png` and `.html`. Letters, digits, hyphens only. Cite the conversation's own dates inside the doc (see Sources).

## Status line

Directly under the title, exactly one of these (the check script reads them):

- `*Status: unconfirmed -- lessons proposed, not yet confirmed.*`
- `*Status: unconfirmed -- no lessons proposed.*`
- `*Status: confirmed -- N lessons saved to <file name>.*`
- `*Status: not saved -- lessons given to you to paste; no memory file available.*`

Lifecycle: write the doc unconfirmed; after the user confirms and you save, change the line and delete the proposed-lessons line below. Dropped lessons are deleted from the doc. Do not add "already saved to..." notes elsewhere; bookkeeping belongs in your chat reply.

## Template

```markdown
# Retro: <project>

*Status: ...*

<One sentence: what the retro covers, the dates, and the length (prompts, duration). A case study of <project>.> <Limits, only if any: hidden turns, summary-only source, no live reaction, simulated reaction.>

![Per-prompt chart of versions and AI actions](<base name>.png)   <!-- leave this line out if you did not draw a chart; keep the alt text plain, do not copy the chart's subtitle into it -->

<Caption line with the totals in text, in this form: `Figure: V versions offered, A AI actions, C corrections, N prompts, <duration>.` (singular where the number is 1) Add one sentence on what counted as a check (or "No checks were reported."), and the correction rate and longest run if you have per-prompt counts. If `retro_tools.py chart` printed this line, paste it.>

## What went well
* **<What happened>.** One fact with a number. Source: conversation, <date>, prompt <n>.

## What slowed us down
* **<What slowed it down>.** One fact with a number. Source: ...

## Where the AI did too much
* **<Pattern>.** Counts, and one fix as a rule. Source: ...

## The turning point
<Prompt number, what changed, who had the insight. Or: No turning point is identifiable from the conversation.>

## Where your input shaped the outcome
* **<Decision or insight>.** What changed in the outcome.

## Lessons you learn for next time
* **<Rule as imperative>.** One line: why, for this project.

## Lessons the AI will save for next time
These are proposed, not yet confirmed -- see the status line at the top.
* <Working rule addressed to the agent.>
```

Drop the proposed-lessons line when the status is anything other than "unconfirmed -- lessons proposed". If nothing is worth saving, the last section is the single bullet `* Nothing to save this time.` and the status is "unconfirmed -- no lessons proposed" (the user has nothing to confirm; after the user acknowledges, leave the status as it is).

The chart's subtitle ("Decision-making volatility with my AI agent") is the one deliberate first-person phrase; it lives in the image, not in the prose.

Use the right singular or plural: "1 lesson", "1 prompt".

## Rules for the sections

- **Empty section:** write `None.` The turning point gets `No turning point is identifiable from the conversation.` Do not invent a bullet to fill a section.
- **Each fact in one section.** If a fact fits "What slowed us down" and "Where the AI did too much", keep it where it cost more and leave a one-line pointer in the other: `See 'Where the AI did too much' -- <fact with counts>.` A section holding only pointers is complete. Do not split one event into two bullets. If you cannot tell where it cost more, use "Where the AI did too much" when you overstepped, otherwise "What slowed us down".
- **Evidence.** Every bullet in the first three sections carries a number and a source. Pointer lines and `None.` are exempt.
- **Sources.** `Source: conversation, <date>, prompt <n>` using the dates in the conversation. If the conversation has no dates, use `Source: conversation, prompt <n>`. If you only have a summary: `Source: project summary (no transcript)`, or `Source: project summary, <section name> (no transcript)` when it has named sections. Never invent section names or dates. If you inferred a date for an unlabelled prompt, say so in the limits sentence.
- **Input that shaped the outcome.** Credit the user's decisions and judgment. State only what the conversation shows changed; if the effect is not visible, say what the user did and add once, for the section: "What changed in the final outcome is not evidenced in the conversation."
- **Productive projects.** If little went wrong, say so plainly in the doc ("This was a productive project -- no slowdowns, no lessons to save.") and do not invent problems. Definition in counting.md.
- **Turning point.** The moment after which stuck work moved or a repeating problem stopped. Name the prompt, what changed and who had the insight. If the work simply went one way throughout, or the only change was the user taking over at the end, use the fallback line.
- **Blame.** Every cost is a cost to the work. Put the fix on the agent side first. Something the user supplied late is "came up late", never "the user forgot".

## Worked example (a short, productive project)

```markdown
# Retro: Thank-you note

*Status: unconfirmed -- no lessons proposed.*

A case study of a thank-you note to a mentor: 1 prompt, 2026-12-09, about 10 minutes.

Figure: 2 versions offered, 2 AI actions, 0 corrections, 1 prompt, about 10 minutes.

## What went well
* **The note shipped in 10 minutes.** 2 versions, 0 corrections. Source: conversation, 2026-12-09, prompt 1.

## What slowed us down
None.

## Where the AI did too much
None.

## The turning point
No turning point is identifiable from the conversation.

## Where your input shaped the outcome
* **You picked the first version.** The note went out as written, with no edits.

## Lessons you learn for next time
None.

## Lessons the AI will save for next time
* Nothing to save this time.
```

## Privacy

Before writing, assume strangers will read the md and the HTML. Replace other people's names with roles ("a manager"), omit company and client names, credentials, URLs containing tokens, email addresses, phone numbers, salaries and internal figures. Quote the user for at most eight words at a time. HTML-escape everything; no scripts or external resources in the HTML. Library, tool and encoding names (pandas, cp1252) are fine in the doc as technical detail; keep them out of saved lessons. Run `scripts/retro_tools.py check` (or scan by hand) and tell the user in your reply: "The HTML is meant to be shareable; skim it before you post it."
