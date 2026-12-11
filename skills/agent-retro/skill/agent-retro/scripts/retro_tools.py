#!/usr/bin/env python3
"""retro_tools.py -- deterministic helpers for the agent-retro skill.

Three subcommands, Python 3.8+ standard library only (matplotlib is optional, for the chart):

  chart  --counts counts.json --out retro-chart.png
         Draw the per-prompt line graph with three total boxes (or the totals-only figure).
         Exit 0 and write the PNG; exit 3 (no PNG written) if matplotlib is missing, and
         print the caption line so you can paste it into the doc as text.

  html   --md retro.md --out retro.html
         Convert the retro markdown to ONE self-contained HTML file. Local images are embedded
         as base64 data URIs. Never leaves a file reference behind.

  check  --md retro.md [--html retro.html] [--png retro-chart.png] [--counts counts.json]
         Lint the retro doc. Prints PASS/FAIL lines; exit 1 if anything fails.

counts.json (per-prompt known):
  {"duration": "about 2 hours",
   "prompts": [{"versions": 1, "actions": 1}, {"versions": 1, "actions": 2}, ...],
   "corrections": 6}
counts.json (per-prompt NOT known -- totals only, never invent a series):
  {"duration": "3 days", "totals": {"versions": 17, "actions": 18, "corrections": 6}}
"""
import argparse, base64, html, json, os, re, sys

SECTIONS = [
    "What went well",
    "What slowed us down",
    "Where the AI did too much",
    "The turning point",
    "Where your input shaped the outcome",
    "Lessons you learn for next time",
    "Lessons the AI will save for next time",
]
TURNING_FALLBACK = "No turning point is identifiable from the conversation."
BLUE, GREEN, RED = "#2563eb", "#16a34a", "#dc2626"


# ---------------------------------------------------------------- counts
def load_counts(path):
    with open(path, encoding="utf-8") as f:
        c = json.load(f)
    c["_flags"] = None
    c["_tp"] = c.get("turning_point")
    if "prompts" in c:
        v = [int(p["versions"]) for p in c["prompts"]]
        a = [int(p["actions"]) for p in c["prompts"]]
        flags = [bool(p.get("correction", False)) for p in c["prompts"]]
        corr = sum(flags) if any(flags) or "corrections" not in c else int(c["corrections"])
        c["_series"] = (v, a)
        c["_flags"] = flags if any(flags) else None
        c["_totals"] = {"versions": sum(v), "actions": sum(a), "corrections": corr}
        c["_n"] = len(v)
        if c["_flags"] is not None:
            run = best = 0
            for fl in flags:
                run = run + 1 if fl else 0
                best = max(best, run)
            c["_rate"] = round(100 * sum(flags) / len(flags))
            c["_longest_run"] = best
    elif "totals" in c:
        t = c["totals"]
        c["_series"] = None
        c["_totals"] = {k: int(t[k]) for k in ("versions", "actions", "corrections")}
        c["_n"] = int(c.get("prompt_count", 0)) or None
    else:
        sys.exit("counts.json needs either 'prompts' (+ optional 'corrections') or 'totals'")
    return c


def caption(c):
    t = c["_totals"]
    n = c["_n"]
    p = (f"{n} prompt{'s' if n != 1 else ''}, ") if n else ""
    def pl(n, w):
        return f"{n} {w}{'' if n == 1 else 's'}"
    out = (f"Figure: {pl(t['versions'], 'version')} offered, {pl(t['actions'], 'AI action')}, "
           f"{pl(t['corrections'], 'correction')}, {p}{c.get('duration', 'duration not recorded')}.")
    if c.get("_rate") is not None:
        out += f" Correction rate {c['_rate']}%, longest run of consecutive corrections {c['_longest_run']}."
    return out


# ---------------------------------------------------------------- chart
def cmd_chart(a):
    c = load_counts(a.counts)
    print(caption(c))
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.patches import FancyBboxPatch
    except Exception:
        print("NO_MATPLOTLIB: no PNG written. Put the caption line above in the doc as text and "
              "deliver no image (totals in text only).", file=sys.stderr)
        return 3
    dur = c.get("duration", "duration not recorded")
    series = c["_series"]
    t = c["_totals"]
    GREY = "#6b7280"
    fig = plt.figure(figsize=(12, 6.8), dpi=100)
    fig.patch.set_facecolor("white")
    title = "New versions and AI actions per prompt" if series else "Totals only -- no per-prompt graph"
    fig.text(0.05, 0.945, title, fontsize=22, weight="bold", va="center")
    sub = ("Decision-making volatility with my AI agent   \u2022   " if series else "") + f"One real task, in {dur}"
    fig.text(0.05, 0.895, sub, fontsize=13, color=BLUE, va="center")
    meta = c.get("meta")
    if meta:
        fig.text(0.05, 0.86, str(meta), fontsize=10.5, color=GREY, va="center")
    note = []
    if series:
        v, ac = series
        x = list(range(1, len(v) + 1))
        ax = fig.add_axes([0.07, 0.36, 0.88, 0.43])
        # Actions first (dashed, underneath), versions on top, so identical series stay visible.
        ax.plot(x, ac, color=GREEN, lw=3, ls="--", marker="o", ms=6, label="AI actions", zorder=2)
        ax.plot(x, v, color=BLUE, lw=3, marker="o", ms=6, label="New versions", zorder=3)
        ymax = max(max(v), max(ac)) + 2
        ax.set_ylim(-0.5, ymax)
        ax.set_yticks(range(0, ymax + 1, 1 if ymax <= 10 else 2))
        ax.set_xlim(0.6, len(v) + 0.4)
        ax.set_xticks(x if len(x) <= 20 else x[:: max(1, len(x) // 15)])
        ax.set_xlabel("Prompt number", color=GREY)
        ax.set_ylabel("per prompt", color=GREY)
        ax.grid(axis="y", color="#e5e7eb", lw=1)
        ax.set_axisbelow(True)
        for s in ("top", "right", "left"):
            ax.spines[s].set_visible(False)
        ax.spines["bottom"].set_color("#cbd5e1")
        ax.tick_params(length=0, colors="#374151")
        for i in range(len(x)):
            if v[i] == ac[i]:
                ax.annotate(str(v[i]), (x[i], v[i]), textcoords="offset points", xytext=(0, 15),
                            ha="center", fontsize=11, weight="bold", color=BLUE)
            else:
                hi, lo = (v, ac) if v[i] > ac[i] else (ac, v)
                chi, clo = (BLUE, GREEN) if v[i] > ac[i] else (GREEN, BLUE)
                ax.annotate(str(hi[i]), (x[i], hi[i]), textcoords="offset points", xytext=(0, 15),
                            ha="center", fontsize=11, weight="bold", color=chi)
                ax.annotate(str(lo[i]), (x[i], lo[i]), textcoords="offset points", xytext=(0, -20 if lo[i] > 0 else 15),
                            ha="center", fontsize=11, weight="bold", color=clo)
        for tx in ax.texts:
            tx.set_bbox(dict(boxstyle="round,pad=0.12", fc="white", ec="none"))
        flags = c.get("_flags")
        if flags:
            cx = [i + 1 for i, fl in enumerate(flags) if fl]
            cy = [ac[i] for i, fl in enumerate(flags) if fl]
            ax.scatter(cx, cy, s=330, facecolors="none", edgecolors=RED, linewidths=2.5, zorder=4)
            note.append("Red ring = prompt where a redo was asked for (correction).")
        tp = c.get("_tp")
        if tp:
            ax.axvline(tp, color=GREY, ls=":", lw=2, zorder=1)
            ax.text(tp, ymax - 0.12, f"  Turning point: prompt {tp}", color="#374151", fontsize=11, va="top")
            note.append("Dotted line = turning point.")
        ax.legend(loc="lower right", bbox_to_anchor=(1.0, 1.0), frameon=False, ncol=2, fontsize=11)
    else:
        fig.text(0.5, 0.60, "Per-prompt counts were not available for this retro.\nTotals only.",
                 ha="center", va="center", fontsize=16, color=GREY)
    cols = [("versions offered", t["versions"], BLUE),
            ("AI actions", t["actions"], GREEN),
            ("corrections", t["corrections"], RED)]
    for i, (lab, val, col) in enumerate(cols):
        cx0 = 0.05 + i * 0.31
        fig.text(cx0, 0.215, str(val), fontsize=40, weight="bold", color=col, va="center")
        fig.text(cx0, 0.135, lab, fontsize=13, color=GREY, va="center")
    note.insert(0, "AI actions = new versions offered + checks run.")
    fig.text(0.05, 0.05, "   \u2022   ".join(note), fontsize=10, color=GREY, va="center")
    fig.savefig(a.out, facecolor="white")
    print(f"wrote {a.out} (1200x680)")
    return 0


# ---------------------------------------------------------------- html
def inline(s, md_dir, embed_errors):
    def img(m):
        alt, src = m.group(1), m.group(2)
        if src.startswith("data:"):
            return f'<img alt="{html.escape(alt)}" src="{src}">'
        p = src if os.path.isabs(src) else os.path.join(md_dir, src)
        if not os.path.exists(p):
            embed_errors.append(src)
            return f"[missing image: {html.escape(src)}]"
        with open(p, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        mime = "image/png" if p.lower().endswith(".png") else "image/jpeg"
        return f'<img alt="{html.escape(alt)}" src="data:{mime};base64,{b64}">'
    parts = re.split(r"(!\[[^\]]*\]\([^)]+\))", s)
    out = []
    for part in parts:
        m = re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", part)
        if m:
            out.append(img(m))
            continue
        e = html.escape(part)
        e = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", e)
        e = re.sub(r"(?<!\*)\*(?!\s)(.+?)(?<!\s)\*(?!\*)", r"<em>\1</em>", e)
        e = re.sub(r"`([^`]+)`", r"<code>\1</code>", e)
        out.append(e)
    return "".join(out)


def md_to_html(text, md_dir, errors):
    lines = text.splitlines()
    body, para, in_list = [], [], False

    def flush_para():
        nonlocal para
        if para:
            body.append("<p>" + inline(" ".join(para), md_dir, errors) + "</p>")
            para = []

    def close_list():
        nonlocal in_list
        if in_list:
            body.append("</ul>")
            in_list = False

    title = "Retro"
    for ln in lines:
        if not ln.strip():
            flush_para(); close_list(); continue
        m = re.match(r"^(#{1,3})\s+(.*)$", ln)
        if m:
            flush_para(); close_list()
            lvl = len(m.group(1))
            if lvl == 1:
                title = m.group(2)
            body.append(f"<h{lvl}>{inline(m.group(2), md_dir, errors)}</h{lvl}>")
            continue
        m = re.match(r"^\s*[\*\-]\s+(.*)$", ln)
        if m:
            flush_para()
            if not in_list:
                body.append("<ul>"); in_list = True
            body.append("<li>" + inline(m.group(1), md_dir, errors) + "</li>")
            continue
        if re.match(r"^!\[.*\]\(.*\)\s*$", ln.strip()):
            flush_para(); close_list()
            body.append("<p>" + inline(ln.strip(), md_dir, errors) + "</p>")
            continue
        para.append(ln.strip())
    flush_para(); close_list()
    return title, "\n".join(body)


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
:root{{--bg:#fff;--fg:#1f2328;--muted:#5b636b;--line:#e3e6ea}}
@media (prefers-color-scheme:dark){{:root{{--bg:#16181c;--fg:#e8eaed;--muted:#9aa3ad;--line:#2d3138}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
main{{max-width:720px;margin:0 auto;padding:20px 18px 48px}}
h1{{font-size:1.7rem;line-height:1.25}} h2{{font-size:1.15rem;margin-top:1.8em;padding-bottom:.25em;border-bottom:1px solid var(--line)}}
img{{max-width:100%;height:auto;border:1px solid var(--line);border-radius:8px;background:#fff}}
ul{{padding-left:1.2em}} code{{font-size:.92em}}
</style></head><body><main>
{body}
</main></body></html>
"""


def cmd_html(a):
    with open(a.md, encoding="utf-8") as f:
        text = f.read()
    errors = []
    title, body = md_to_html(text, os.path.dirname(os.path.abspath(a.md)), errors)
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(PAGE.format(title=html.escape(title), body=body))
    if errors:
        print("FAIL: image(s) not found, not embedded: " + ", ".join(errors), file=sys.stderr)
        return 1
    n = body.count("data:image/")
    print(f"wrote {a.out} ({n} embedded image{'s' if n != 1 else ''})")
    return 0


# ---------------------------------------------------------------- check
SECRET_PATTERNS = [
    (r"hooks\.slack\.com/services/\S+", "Slack webhook URL"),
    (r"\bsk-[A-Za-z0-9_\-]{10,}", "API key (sk-...)"),
    (r"\bAKIA[0-9A-Z]{12,}", "AWS access key"),
    (r"(?i)\b(bearer)\s+[A-Za-z0-9._\-]{16,}", "bearer token"),
    (r"(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*\S{6,}", "credential assignment"),
    (r"https?://[^\s)]*[?&](token|key|secret)=[^\s)&]+", "URL with token"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
]
FIRST_PERSON = re.compile(r"\b(I|I'm|I've|I'll|I'd|my|me|mine|myself)\b")
QUOTED = re.compile(r'"[^"]*"|\u201c[^\u201d]*\u201d')


def unquoted(line):
    """Drop quoted passages (the user's own words) and the sanctioned phrase before the first-person test."""
    return QUOTED.sub("", line).replace("Topic labels are my own.", "")


def split_sections(text):
    secs, cur, buf = {}, None, []
    order = []
    for ln in text.splitlines():
        m = re.match(r"^##\s+(.*?)\s*$", ln)
        if m:
            if cur is not None:
                secs[cur] = "\n".join(buf)
            cur, buf = m.group(1), []
            order.append(cur)
        elif cur is not None:
            buf.append(ln)
    if cur is not None:
        secs[cur] = "\n".join(buf)
    return order, secs


def cmd_check(a):
    fails = []

    def ok(name):
        print(f"PASS  {name}")

    def bad(name, why):
        print(f"FAIL  {name}: {why}")
        fails.append(name)

    with open(a.md, encoding="utf-8") as f:
        text = f.read()
    order, secs = split_sections(text)

    if order == SECTIONS:
        ok("seven sections present, in order")
    else:
        bad("sections", f"expected {SECTIONS}, found {order}")

    status = re.search(r"^\*Status: (unconfirmed|confirmed|not saved)[^*]*\*\s*$", text, re.M)
    if status:
        ok(f"status line present ({status.group(1)})")
    else:
        bad("status line", "missing a line like '*Status: unconfirmed -- lessons proposed, not yet confirmed.*'")
    pointer = "These are proposed, not yet confirmed"
    last = secs.get(SECTIONS[-1], "")
    if status and status.group(1) != "unconfirmed" and pointer in text:
        bad("pointer line", "status is not \"unconfirmed\" but the 'proposed, not yet confirmed' pointer is still there")
    elif status and "no lessons proposed" in status.group(0) and pointer in last:
        bad("pointer line", "no-lessons status but the pointer line is present")

    tp = secs.get("The turning point", "").strip()
    if not tp:
        bad("turning point", "section empty")
    else:
        ok("turning point section has content")

    for s in SECTIONS[:3]:
        body = secs.get(s, "")
        bullets = [l for l in body.splitlines() if re.match(r"^\s*[\*\-]\s+", l)]
        for b in bullets:
            if b.strip().lower().startswith(("* see ", "- see ")):
                continue
            if not re.search(r"\d", b) or not re.search(r"(?i)source", b):
                bad(f"evidence in '{s}'", "a bullet lacks a number or a 'Source:' -> " + b.strip()[:80])
                break
        else:
            ok(f"evidence in '{s}'")

    narr_hits = []
    for s in SECTIONS[:-1]:
        for ln in secs.get(s, "").splitlines():
            if FIRST_PERSON.search(unquoted(ln)):
                narr_hits.append(f"[{s}] {ln.strip()[:70]}")
    head = text.split("\n## ", 1)[0]
    for ln in head.splitlines():
        if FIRST_PERSON.search(unquoted(ln)):
            narr_hits.append(f"[intro] {ln.strip()[:70]}")
    if narr_hits:
        bad("no first-person agent narration in the doc", "; ".join(narr_hits[:3]))
    else:
        ok("no first-person agent narration in the doc")

    leak = []
    for path in [a.md, a.html]:
        if path and os.path.exists(path):
            with open(path, encoding="utf-8", errors="ignore") as f:
                t = f.read()
            t = re.sub(r"data:image/[a-z]+;base64,[A-Za-z0-9+/=]+", "", t)
            for pat, label in SECRET_PATTERNS:
                if re.search(pat, t):
                    leak.append(f"{label} in {os.path.basename(path)}")
    if leak:
        bad("no secrets in output", "; ".join(leak))
    else:
        ok("no secrets in output")

    if a.png is not None or a.html:
        png_ref = re.search(r"!\[[^\]]*\]\(([^)]+\.png)\)", text)
        if png_ref:
            p = png_ref.group(1)
            p = p if os.path.isabs(p) else os.path.join(os.path.dirname(os.path.abspath(a.md)), p)
            if os.path.exists(p):
                ok("md image reference resolves to a file")
            else:
                bad("md image reference", f"{p} does not exist")
        else:
            if re.search(r"(?i)totals in text only|no plotting tool|no matplotlib", text):
                ok("no image, and the doc says so")
            else:
                bad("md image reference", "no PNG referenced and no 'totals in text only' note")
    if a.html:
        with open(a.html, encoding="utf-8") as f:
            h = f.read()
        srcs = re.findall(r'<img[^>]+src="([^"]+)"', h)
        if png_ref and not any(s.startswith("data:image/png;base64,") for s in srcs):
            bad("html embeds image", "no data:image/png;base64 image tag found")
        elif any(not s.startswith("data:") for s in srcs):
            bad("html embeds image", "an <img> points to a file instead of a data URI")
        else:
            ok("html image is embedded as a data URI (or there is no image)")

    if a.counts:
        c = load_counts(a.counts)
        t = c["_totals"]
        want = (rf"{t['versions']} versions? offered, {t['actions']} AI actions?, "
                rf"{t['corrections']} corrections?")
        if re.search(want, text):
            ok("doc caption totals match counts.json")
        else:
            bad("caption totals", "expected a line like 'Figure: V versions offered, A AI actions, C corrections, ...' with the counts.json totals (singular \"1 correction\" is fine)")

    print("\nRESULT:", "FAIL (%d)" % len(fails) if fails else "PASS")
    return 1 if fails else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("chart"); c.add_argument("--counts", required=True); c.add_argument("--out", required=True)
    h = sub.add_parser("html"); h.add_argument("--md", required=True); h.add_argument("--out", required=True)
    k = sub.add_parser("check"); k.add_argument("--md", required=True); k.add_argument("--html")
    k.add_argument("--png"); k.add_argument("--counts")
    a = ap.parse_args()
    return {"chart": cmd_chart, "html": cmd_html, "check": cmd_check}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
