# Fallbacks when your environment is limited

Read this if you answered "no" to any capability question in SKILL.md. The retro is still worth doing: the analysis, the patterns and the lessons need only conversation text. Tools only change how the results are delivered. Never claim a rung you did not reach.

## Ladder

| You can | Deliver |
|---|---|
| Write files, run Python with matplotlib, view images | Full set: `.md`, chart `.png`, self-contained `.html` (use `scripts/retro_tools.py`, or do it by hand as below). |
| Write files, but no image library or no way to view images | `.md` and `.html` with the totals as a text table and the caption line. No image. Before delivering, check that the per-prompt numbers you list add up to the totals. |
| Cannot write files | Print the whole retro doc inline as markdown, totals as a text table, and leave out the image line. Say: "I can't create files here, so the retro is below." Send the doc in one message and the numbered lessons in a second, short one. |
| No memory file | Print the confirmed lessons as a paste-ready `## Lessons learned` block (see memory-file.md). |
| No human to reply now | Write the doc with the unconfirmed status line, save nothing, and note "no live reaction" in the doc's intro. |

## Doing it without the script

**Chart.** Per-prompt line graph, two lines (new versions per prompt, AI actions per prompt) and three big total numbers with small labels, landscape, about 1200 x 680. Draw the actions line first (dashed, wider) and the versions line on top so identical lines stay visible. If you cannot draw it, deliver the totals as text only and say so in the doc; never describe or reference a graph you did not produce.

**HTML.** One file, no external resources, no scripts. Embed the chart as `<img src="data:image/png;base64,...">`, HTML-escape all text. A published page cannot reach a separate PNG, so a file reference breaks.

**If you can only see part of the conversation** (the session was compacted, truncated, or split across sessions): count only what you can see, say at the top of the doc what was hidden, and give totals only. Ask once for the missing part. If nobody can answer, proceed and say "No user was present to ask."

**If you only have a summary or notes, not the transcript:** say so at the top, work only from what was provided, cite "Source: project summary (no transcript)", and skip the per-prompt chart and the turning point.

**If the conversation is too long to read at once:** work in chunks, summarise each in 2-3 lines (decisions, rework, versions), then analyse the summaries. If you have search, use it to find the key moments (corrections, "no", "still", "again"). If you still cannot cover it, say so and ask the user to narrow the scope.

## Other chart or design skills

If your environment has another chart skill with its own size or colour rules, this skill's chart spec wins for the retro chart.
