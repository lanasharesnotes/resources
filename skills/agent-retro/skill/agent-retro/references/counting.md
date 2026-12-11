# Counting rules

Read this in Step 1, before you count anything. The retro reports numbers (prompts, versions, actions, corrections), and two agents reading the same transcript should get the same ones. These rules are closed on purpose: where a rule is ambiguous, the closed formula wins over judgement. Count only what the transcript shows; do not infer tool use that is not reported.

## Definitions

- **Prompt.** One user message that asks for work or supplies input you need. Excluded: pure thanks or sign-offs ("great, thanks"), and every message from the retro request onward. One user message is one prompt, even if it holds two asks: prompt numbers must match message order, because they are the chart's x-axis and the "prompt N" citations.
- **Version.** One deliverable you presented as usable (file, draft, template, message, script, plan, estimate, analysis) whose content differs from the last one presented. Two deliverables in one reply = 2 versions. A revert, a content-removing edit and a revised number each count. An unchanged re-render, a prose explanation and a clarifying question do not. A fix made in the same reply as the check that found it is 1 version (the fixed one) plus 1 check.
- **Check.** One deliberate step that tests a deliverable or a claim, with its outcome reported: a run, a test suite, a search, a re-read to verify. Repeated runs of the same target within one reply = 1 check. Reading something to understand it is not a check.
- **Action.** Versions plus checks. Nothing else counts.
- **Correction.** A user message that explicitly rejects, reverses or reports failure of something you already delivered or claimed: "no", "not that", "still", "same error", "too long", "I didn't ask for that", "doesn't match", a pasted traceback, or a challenge to an unsupported claim ("where did X come from?"). A message that only adds or extends a requirement ("add", "also", "now do") is not a correction, even if it forces rework. At most 1 per message. If a message holds both a new requirement and an explicit rejection or failure report, count it. If it has no rejection or failure marker, do not count it, and name any borderline prompts in the doc's intro ("prompt 8 treated as a new requirement"). The first prompt can never be one.
- **Volatility.** Corrections divided by prompts, as a percentage, plus the longest run of consecutive correction prompts. "No volatility" means 0 corrections.
- **Productive project.** It shipped, there is no run of 2 or more consecutive correction prompts, and corrections are at most one third of prompts. For projects under 3 prompts: shipped with at most 1 correction. Say so plainly in the doc and do not invent problems.
- **Turning point.** Use the first rule that applies. (1) If there is a run of 2 or more consecutive correction prompts, it is the last prompt of the longest run, credited to whoever supplied the fix. (2) Otherwise, the earliest prompt where the user pasted an artifact (data, error text, a file) that replaced one of your guesses. (3) Otherwise: "No turning point is identifiable from the conversation." The user taking over at the end is the ending, not a turning point.

## Edge cases

- **Only a total is given** ("about 25 messages", no transcript): do not infer a prompt count. Say the prompt count is unknown or approximate, skip the per-prompt chart, and apply the "productive" test only on what you can verify (corrections, run length).
- **Per-prompt counts you cannot reconstruct:** never invent them. Use the totals-only figure and say why.
- **One prompt produced more than one file:** say so in the caption sentence ("6 files in 5 prompts; the last prompt produced 2 files"); do not change the totals.
- **Partly hidden conversation** (compaction, truncation): count only what you can see and say what was hidden.

## Dates and duration

- **Duration** is first to last user message in the project. Within one calendar day with timestamps: minutes (rounded to 5 under 2 hours), otherwise hours to the nearest half hour. If it spans midnight or has a gap over 4 hours: calendar days, counting the first and last day (Nov 23 to Nov 25 = 3 days). No timestamps: use a duration given in the conversation (a header or something the user said) and add "(as stated)" in the counts file's duration text; otherwise write "duration not recorded". Never estimate.
- **Source dates** are the date of the cited prompt, or the conversation's start date if only that is known. If you inferred a date for an unlabelled prompt, say so in the doc's intro. The file name date is the day you run the retro.

## Stating how you counted

In the doc's caption area, say in one sentence what counted as a check in this project (for example "3 checks: the runs at prompts 6, 11 and 12"). If only totals were provided, give them and say the breakdown was not provided.

<!-- scripted -->
## The counts file

When you use `scripts/retro_tools.py`, write the numbers to a small JSON file. One entry per prompt, in order:

```json
{"duration": "about 2 hours", "turning_point": 6,
 "prompts": [{"versions": 1, "actions": 1},
             {"versions": 1, "actions": 1, "correction": true}]}
```

Optional: add `"meta": "@handle • Dec 8, 2026"` for a small grey line under the chart subtitle (only if the user wants it).

If you did not mark individual prompts as corrections, give the total as `"corrections": 6` instead. If you only have totals: `{"duration": "3 days", "totals": {"versions": 17, "actions": 18, "corrections": 6}}`. `scripts/retro_tools.py` is described in SKILL.md.
<!-- /scripted -->
