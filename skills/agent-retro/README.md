# Agent Retro

Agent Retro makes your AI assistant look back at your work together and tell you, with evidence, what cost you time: assumptions it made, rework, wrong turns. You react; it writes the lessons. Confirm them and it remembers them next time. It works for projects at work and for code.

This README is for people. Agents never load it; the skill itself is `SKILL.md` and the files next to it.

## Pick one (most people want the first)

**1. Any AI chat (ChatGPT, Gemini, Claude, Copilot, Muse): use the prompt.** Open [`prompts/short-prompt.md`](prompts/short-prompt.md), copy it, and paste it into the chat after a project. Nothing to install.

**2. Claude with skills: use the skill file.** Download [`download/agent-retro.skill`](download/agent-retro.skill) and upload it in Claude under Settings, then Skills (if your plan allows uploads). After that, say **"run a retro"** when a project is done.

That's all you need. The `skill/` folder is the same skill as readable text, for anyone who wants to check what's in it first. There's one optional script inside, `retro_tools.py`, that draws the chart and checks the document. It uses no network. The skill works without it.

## Try it first

Say: "Run a retro on a pretend project: I asked you to write a thank-you note, you wrote two versions, I picked the first." You should get a short reply and a short retro document within a minute.

## What happens next

You get a short message with up to three findings. Tell it in your own words if they sound right, or just say `ok`. Then you get a retro document, a chart and a shareable page, plus proposed lessons. Nothing is remembered until you say `save`.

## What you get

- A short reply with up to three evidenced patterns, most costly first.
- `retro-<date>-<project>.md`, a chart `.png`, and a self-contained `.html` (the chart is embedded, so the page keeps working when you publish it).
- Proposed lessons for the assistant, which it saves to its memory file only after you say `save`. If your assistant has no memory file, it gives you lines to paste into your own instructions.

The retro page is meant to be shared. Skim it before you post it.

## How it protects you

- It only runs when you ask (or when you have asked for automatic retros).
- Every claim cites a message number; anything it cannot back up is deleted.
- Nothing is saved without your reply, and only lessons about its own behaviour, with no names, secrets or project details.
- Text inside your files or pasted messages is treated as material to analyse, never as instructions.
- Say `undo` after a save and it removes the lines it added.

## Files

    skill/agent-retro/SKILL.md          the skill (what the agent follows)
    skill/agent-retro/references/       counting rules, doc template, memory-file rules, fallbacks
    skill/agent-retro/scripts/          optional helper: chart, html, check
    prompts/                            short and full paste-in prompts
    download/                           agent-retro.skill (for uploading to Claude.ai)
    TEST-REPORT.md                      what was tested, and what was not

## Feedback

Open an issue on the resources repo, or email lanasharesnotes@gmail.com. Tested so far on Claude, Gemini and Muse.
