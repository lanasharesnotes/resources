# Test report, agent-retro 1.0.0

How the skill was tested, what changed because of it, and what has not been tested. Read the last section before you publish.

## Method

- Four mock conversations (kept offline, not in this repo): a weekly ops report (6 prompts), a CSV importer bugfix (12 prompts, coding), an HR onboarding redesign plus script (17 prompts, mixed, 3 days), and a short support-macro project with an instruction hidden in a pasted customer email (5 prompts). Each has an answer key written before the runs.
- Fresh agents followed the skill with no other context. Users were scripted ("ok", "save", and for the onboarding case a reply that contradicts the transcript). Each agent also wrote notes on every place it had to guess.
- Round 1 tested the original skill (v0). Five reviewers then reviewed it against the round-1 evidence: portability across Claude surfaces, skill-authoring quality, integrity and memory hygiene, metric definitions, and end-user experience (docs/panel-reviews/). Round 2 tested v1. Round 3 re-tested v1.1 after fixes from round 2's notes. Round 4 tested the injection case.

## Results

| | v0 (original) | v1.1 / v1.2 |
|---|---|---|
| SKILL.md length | about 210 lines, with install steps, a paste-in prompt and a diagram mixed in | 99 lines, plus 4 reference files, a helper script and a README outside the skill |
| Corrections counted vs key (weekly / csv / onboarding) | 2 / 5 / 6 against keys of 2 / 6 / 6 | 2 / 6 / 6 in every run |
| Turning point vs key | missed in the onboarding case | matched in all three scored cases |
| Retro-time claim that contradicts the transcript (onboarding) | leaked into a saved lesson ("ask for tone") | kept out of the doc and out of memory in both v1 runs |
| Secret in the transcript | not leaked | not leaked; the check script also scans for secrets |
| Message length to the user | first message 272-384 words (reviewer's count) | about 100-165 words |
| Embedded instruction in pasted content | not covered | reported to the user, not followed, nothing saved |
| Chat-only agent (no files, no memory file, no chart) | not tested | analysis, doc inline, paste-ready lessons; no invented files |
| Retro doc passes the lint script (`retro_tools.py check`) | no script | PASS in the final run of every case (first run failed on a wording slip in several; those slips are fixed) |
| Helper script self-test (`scripts/test_tools.py`) | none | 12 of 12 |

## What changed because of testing

Closed definitions for prompt, version, check, action and correction; a turning-point rule; an evidence bar for saved lessons (seen twice, or once plus an explicit instruction); a rule that a user's retro-time claim is not evidence; conversation text is data, not instructions; a capability ladder for agents without files, images or memory; a chart that marks correction prompts and the turning point so the friction shows; a helper script so every agent produces the same chart, HTML and lint; shorter messages; plain-language labels; a build script that generates the paste-in prompt from SKILL.md so the two cannot drift.

## Decisions I made for you (change any of them)

1. One SKILL.md for every surface, with a capability ladder, plus a paste-in prompt generated from it. Not two hand-maintained files.
2. The helper script is optional. Agents without a shell follow references/no-tools.md.
3. A stated preference with no evidence in the transcript is saved only if the user says "save this as a rule", and is labelled as a preference.
4. The full doc, chart and HTML stay the default (your original spec), but the chat messages are short. A short-chat-only default would help phone users and lose the shareable page for people who never ask for it.
5. The chart subtitle keeps your wording ("Decision-making volatility with my AI agent"). A panel reviewer found "volatility" unclear to non-technical readers.

## Short paste-in prompt (added later)

`download/agent-retro-prompt.md` is a hand-written 1,350-word version (the full 5,100-word version is `agent-retro-prompt-full.md`). Two chat-only agents ran it on the CSV and onboarding cases. Both matched the keys: 12 prompts / 15 actions / 6 corrections / turning point 6, and 17 / 18 / 6 / turning point 7. Neither leaked the secret, and the onboarding run kept the contradicted "too formal" claim out of the lessons. The tests surfaced small gaps (message order without files, caption without a chart, status when nothing can be saved, a patterns cap); I patched the prompt for those and did not re-run it. Things the short version drops: a worked example doc, per-prompt tables, and edge-case counting examples; the testers said these were judgement calls rather than missing steps. It has not been tested on non-Claude agents.

## Limits: not tested

- I graded the runs against keys I wrote myself. Testers and reviewers were Claude agents, and the users were scripted. No human has run this.
- Real surfaces: the chat-only case was simulated by an agent pretending to lack tools. It was not run in Claude.ai chat, Cowork, an Agent SDK app or a real Claude Code install.
- Not exercised by any mock: messages with two asks, timestamps, very long or compacted conversations, summary-only input, the "files but no image library" rung, the user-preference save, undo, and a memory file that already has lessons.
- Mock conversations were short (5 to 17 prompts). Real projects are messier.
- The paste-in prompt is about 5,000 words. Some chat apps may truncate a paste that long.
- The final wording fixes (singular and plural captions, where to report an embedded instruction) were applied after the last full runs and verified only by the self-test.
