#!/usr/bin/env python3
"""test_tools.py -- self-test for retro_tools.py (no agent needed). Run: python3 scripts/test_tools.py

Checks that the chart, html and check subcommands behave on a good doc and catch a bad one.
Matplotlib tests are skipped (not failed) if matplotlib is missing.
"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOL = os.path.join(HERE, "retro_tools.py")

GOOD = """# Retro: Demo

*Status: unconfirmed -- lessons proposed, not yet confirmed.*

A case study of a demo: 3 prompts, 2026-11-01, about 20 minutes.

![New versions and AI actions per prompt](chart.png)

Figure: 3 versions offered, 4 AI actions, 1 correction, 3 prompts, about 20 minutes. 1 check: the run at prompt 3.

## What went well
* **It shipped.** 3 versions. Source: conversation, 2026-11-01, prompt 3.

## What slowed us down
None.

## Where the AI did too much
* **Added an unasked section.** 1 rewrite. Source: conversation, 2026-11-01, prompts 1-2.

## The turning point
No turning point is identifiable from the conversation.

## Where your input shaped the outcome
* **You cut the scope.** The template went from 9 sections to 3.

## Lessons you learn for next time
None.

## Lessons the AI will save for next time
These are proposed, not yet confirmed -- see the status line at the top.
* Do only what was asked.
"""

COUNTS = {"duration": "about 20 minutes",
          "prompts": [{"versions": 1, "actions": 1}, {"versions": 1, "actions": 1, "correction": True},
                      {"versions": 1, "actions": 2}]}


def run(*args):
    p = subprocess.run([sys.executable, "-I", TOOL, *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def main():
    fails = 0
    def expect(name, cond, detail=""):
        nonlocal fails
        print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else f"  {detail}"))
        fails += 0 if cond else 1

    with tempfile.TemporaryDirectory() as d:
        os.chdir(d)
        json.dump(COUNTS, open("counts.json", "w"))
        have_mpl = True
        try:
            import matplotlib  # noqa
        except Exception:
            have_mpl = False
        rc, out = run("chart", "--counts", "counts.json", "--out", "chart.png")
        if have_mpl:
            expect("chart writes a PNG", rc == 0 and os.path.exists("chart.png"), out)
            expect("chart prints the exact caption", "3 versions offered, 4 AI actions, 1 correction," in out, out)
        else:
            expect("chart exits 3 without matplotlib", rc == 3, out)
            open("chart.png", "wb").write(b"\x89PNG\r\n\x1a\n")
        open("retro.md", "w").write(GOOD)
        rc, out = run("html", "--md", "retro.md", "--out", "retro.html")
        expect("html builds", rc == 0, out)
        expect("html embeds the image", "data:image/png;base64," in open("retro.html").read())
        rc, out = run("check", "--md", "retro.md", "--html", "retro.html", "--png", "chart.png", "--counts", "counts.json")
        expect("check passes a good doc", rc == 0, out)

        bad = GOOD.replace("## The turning point", "## Turning point").replace("Do only what was asked.", "I rewrote it.")
        bad += "\nhttps://hooks.slack.com/services/T000/B000/XXXXXXXX\n"
        open("bad.md", "w").write(bad)
        rc, out = run("check", "--md", "bad.md")
        expect("check fails a bad doc", rc == 1, out)
        expect("check names the section problem", "sections" in out, out)
        expect("check catches a secret", "no secrets in output" in out and "FAIL" in out, out)

        narr = GOOD.replace("It shipped.", "I shipped it.")
        open("narr.md", "w").write(narr)
        rc, out = run("check", "--md", "narr.md")
        expect("check catches first-person narration", "FAIL  no first-person" in out, out)

        quoted = GOOD.replace("It shipped.", 'You said "I use Excel" at prompt 5.')
        open("quoted.md", "w").write(quoted)
        rc, out = run("check", "--md", "quoted.md")
        expect("check allows the user's quoted words", "FAIL  no first-person" not in out, out)

        conf = GOOD.replace("*Status: unconfirmed -- lessons proposed, not yet confirmed.*",
                            "*Status: confirmed -- 1 lesson saved to AGENTS.md.*")
        open("conf.md", "w").write(conf)
        rc, out = run("check", "--md", "conf.md")
        expect("check flags a leftover proposed-lessons line after confirmation", "pointer line" in out, out)

        open("totals.json", "w").write(json.dumps({"duration": "3 days", "totals": {"versions": 17, "actions": 18, "corrections": 6}}))
        rc, out = run("chart", "--counts", "totals.json", "--out", "t.png")
        expect("totals-only caption", "17 versions offered, 18 AI actions, 6 corrections" in out, out)
    print("\nRESULT:", "FAIL (%d)" % fails if fails else "PASS")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
