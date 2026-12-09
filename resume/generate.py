#!/usr/bin/env python3
"""Copy the Experience section from experience.md into every resume that has
BEGIN/END experience markers, and write linkedin-experience.md.

Usage: ./generate.py          # update files in place
       ./generate.py --check  # exit 1 if any file is out of date

Standard library only, so it runs with the python3 that ships with macOS.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "experience.md"
LINKEDIN = HERE / "linkedin-experience.md"
BEGIN = "<!-- BEGIN experience: generated from experience.md, edit that file and run ./build.sh -->"
END = "<!-- END experience -->"
TAG = re.compile(r"^(- )?\[only:([^\]]*)\]\s*")
HEADER = re.compile(r"^\*\*(.+?)\*\* --- (.+?) \\hfill (.+?)(?: \\)?$")
MONTHS = {m: m[:3] for m in ["January", "February", "March", "April", "May", "June", "July",
                             "August", "September", "October", "November", "December"]}


def source_lines():
    text = re.sub(r"<!--.*?-->", "", SOURCE.read_text(), flags=re.S)
    return text.strip("\n").split("\n")


def select(variant):
    """Source lines for one output, with [only: ...] tags applied and removed."""
    out, role_ok = [], True
    for line in source_lines():
        m = TAG.match(line)
        names = m.group(2).split() if m else None
        if m:
            line = (m.group(1) or "") + line[m.end():]
        if line.startswith("**"):  # a role header starts a new role
            role_ok = names is None or variant in names
            keep = role_ok
        else:
            keep = role_ok and (names is None or variant in names)
        if keep:
            out.append(line)
    text = re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip("\n")
    return text


def plain(s):
    """Resume LaTeX-flavored markdown to LinkedIn plain text."""
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = s.replace("vs.\\ ", "vs. ").replace("\\&", "&").replace("\\%", "%").replace("\\$", "$")
    s = re.sub(r" --- (\w)", lambda m: ". " + m.group(1).upper(), s)
    return s.replace("---", "—").replace("--", "–")


def short_dates(d):
    d = re.sub(r"\b(" + "|".join(MONTHS) + r")\b", lambda m: MONTHS[m.group(1)], d)
    return d.replace(" -- ", " to ")


def linkedin():
    lines = select("linkedin").split("\n")
    roles, cur = [], None
    for line in lines:
        m = HEADER.match(line)
        if m:
            cur = {"company": plain(m.group(1)), "title": plain(m.group(2)),
                   "dates": [short_dates(m.group(3))], "bullets": []}
            roles.append(cur)
        elif line.startswith("\\mbox{}\\hfill"):
            cur["dates"].append(short_dates(line.split("\\hfill", 1)[1].strip()))
        elif line.startswith("- "):
            cur["bullets"].append("• " + plain(line[2:]))
    parts = ["# LinkedIn Experience boxes", "",
             "Generated from resume/experience.md by resume/generate.py. Don't edit this file;",
             "edit experience.md and run resume/build.sh. Paste each box into the role's",
             "Description field. Employment type isn't tracked here.", ""]
    for r in roles:
        desc = "\n".join(r["bullets"])
        parts += [f"## {r['company']}", "",
                  f"- Title: {r['title']}",
                  f"- Dates: {', and '.join(r['dates'])}",
                  f"- Description ({len(desc)} of 2000 characters):", "",
                  "```text", desc, "```", ""]
    return "\n".join(parts)


def main():
    check = "--check" in sys.argv[1:]
    stale = []
    for path in sorted(HERE.glob("resume*.md")):
        text = path.read_text()
        if BEGIN not in text:
            continue
        before, rest = text.split(BEGIN, 1)
        after = rest.split(END, 1)[1]
        new = before + BEGIN + "\n\n" + select(path.stem) + "\n\n" + END + after
        if new != text:
            stale.append(path.name)
            if not check:
                path.write_text(new)
    new_li = linkedin()
    if not LINKEDIN.exists() or LINKEDIN.read_text() != new_li:
        stale.append(LINKEDIN.name)
        if not check:
            LINKEDIN.write_text(new_li)
    if check and stale:
        print("Out of date (run resume/generate.py): " + ", ".join(stale), file=sys.stderr)
        sys.exit(1)
    if not check:
        print("Updated: " + (", ".join(stale) if stale else "nothing, all up to date"))


if __name__ == "__main__":
    main()
