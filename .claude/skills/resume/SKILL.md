---
name: resume
description: Draft or revise a role-tailored resume variant in this repo (resume/resume-<XX>.md, built to /resume-<XX>.pdf on emilyhk.com). Use when Emily says '/resume', 'new resume draft', 'tailor my resume for <job link>', or asks to rework a resume summary or projects section.
---

# Skill: Resume Drafting

**Source of truth for every claim:** `~/ehk-os/career.md`, sections "Experience facts" and "Positioning". Read them first. Don't copy facts into this file.

## Files

| Path | What |
|---|---|
| `resume/resume.md` | Internal master. Any length. |
| `resume/resume-<XX>.md` | Role variants, one page each (`ls resume/*.md`). Company-specific ones (e.g. `resume-uber`) stay local: never commit them; gitignore their PDFs. |
| `resume/build.sh` | pandoc + xelatex. Builds `resume/<name>.md` to `<repo root>/<name>.pdf`, served at `emilyhk.com/<name>.pdf`. Prints page counts and warns when a variant runs past one page. |
| `resume.html` + nav link in `_layouts/default.html` | Both point at `/resume-ds.pdf`. GoatCounter can't count direct PDF hits or this layout-less redirect; tracked per-variant URLs are an open task (`~/ehk-os/tasks/site-tracked-resume-urls.md`). |

## Rules

1. **Truthfulness.** Every line must be backed by the Experience facts in `career.md`. Never add a skill or framework from a posting that she doesn't have; name the gap to her instead. Public numbers (e.g. Wrapped reach) need a source: web-search them, then record the figure and source in `career.md`. Her memory of a number can be off (she guessed Wrapped 2022 beat 2023; it didn't).
2. **The Summary is the main lever.** About 3 sentences, 60 to 80 words, 4 rendered lines at most. Use an implied subject, never "I". Order: identity, years and companies; then direction; then evidence. Name methods, not categories, and use posting keywords only where they're true.
3. **Projects change only for real work.** Ask whether a change applies to this variant only or to every variant.
4. **Length.** Variants fit one page; `resume.md` can run long. If a variant overflows, show her what spills and propose cuts. Don't cut without her OK.
5. **Show the PDF, never markdown.** Display it full width in the Claude app's Browser pane:
   - Serve the repo on localhost only: `preview_start` with a launch.json entry named `resume-pdf`, which runs `python3 -m http.server 8765 --bind 127.0.0.1 --directory <repo root>`. Add the entry to the session's start-folder `.claude/launch.json` if it's missing.
   - Navigate to `http://127.0.0.1:8765/resume-<XX>.pdf?v=<n>#navpanes=0&view=FitH`.
   - Bump `?v=` after each rebuild, because changing only the `#` part doesn't reload the viewer.
   - Don't use a `file://` tab: its sidebar can't be closed.
6. **Dashes.** The `---` separators (company --- title) are fine. Don't put em-dashes in sentences: they read as AI-written.
7. **Pace.** Ask questions one at a time. Let her batch text feedback, and rebuild once per batch.

## Workflow

1. **Pick the variant.** Adapt an existing one if it covers the role family; confirm any new `<XX>` suffix.
2. **Read the posting.** Try WebFetch first; for JavaScript-rendered job boards, use the browser pane's `get_page_text`. Tell her which must-haves the facts can't support.
3. **Draft, build, show.** Run `resume/build.sh resume-<XX>.md` (single file; with no argument it rebuilds everything), then show the PDF.
4. **Iterate** on her batched feedback.
5. **Wrap up. Every resume session ends with these three steps**; a Stop hook enforces it when a turn ends with DONE ✅:
   1. *Accuracy pass:* check every resume against the Experience facts, then fix and rebuild any that drifted.
   2. *Facts pass:* write whatever she confirmed or ruled out into `career.md` → Experience facts.
   3. *File revision:* fold workflow learnings into this skill and `build.sh`.
6. **Commit** with the `/commit` flow:
   - `git fetch` first: her emilyhk.com Claude project also pushes resume edits to `master`. If PDFs conflict, resolve the `.md` files, rebuild every PDF, and finish with a merge (never rebase or force-push without asking).
   - Show her the commit message only, not the file list, and push on her OK.
   - Never commit company-specific variants.
   - After a push, check the deploy (`gh run list -L1`), then confirm the live file with `curl -sI "https://emilyhk.com/resume-<XX>.pdf?v=$(date +%s)"`.

## Layout

- **Header:** the name, then phone | city | email, then linkedin | website | github. Each line is centered.
- **Default section order:** Summary, Projects, Experience, Education, Skills & Tools. A variant may reorder; Uber puts Experience first.
- **Links render blue:** keep `urlcolor: linkblue` and `\definecolor{linkblue}{HTML}{1A56B8}` in every variant's front matter.
- **ATS parsing (Oracle, Uber, 2026-12):** the parser put the whole "Company --- Title" line in the employer field and also pulled the title out separately. Emily fixes fields by hand, so keep the layout. Re-uploading the PDF mid-application re-ran the parser and wiped her manual corrections: finish the PDF before she starts filling in an ATS form.

| Write | For |
|---|---|
| `\&` | ampersand |
| `---` | separator dash |
| `\hfill` | right-aligned dates on a role line |
| `\hfill Aug 2022 -- March 2024 \` then `\mbox{}\hfill May 2016 -- May 2021` | a second tenure on its own line (`\mbox{}` keeps the `\hfill`) |
| trailing ` \` | line break between Projects entries (not after the last) |
| `vs.\ ` | stops LaTeX treating "vs." as a sentence end |
| `\mbox{AI-native}` | stops a bad hyphen break |
| `**[Title](https://…)**` | project titles as links; never a bare URL |
