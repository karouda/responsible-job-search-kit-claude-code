---
name: style-check
description: Check a resume, cover letter, message, or other application writing for grammar, punctuation, and style, first with a script and then with a careful read. Use when the user says "proofread this," "grammar check," or "style check," and before finishing any resume or letter.
---

# Style check

The authority is whatever `CLAUDE.md` names: the user's handbook, or the project's `style.md`. If it conflicts with the script, the authority wins; change the script.

## 1. Run the script

```
python .claude/skills/style-check/style_check.py "<file>" ["<file>" ...]
```

It reads .md, .txt, and .docx files. Findings marked **(check)** are guesses, so confirm each one. Use `--current-job` if the user is still employed, since bullets for a current job can be in the present tense. Use `--no-serial` if the project's style leaves out the serial comma.

## 2. Read for what a script can't catch

- Bullets are parallel: each opens with the same kind of verb and has the same shape.
- One tense within the summary and within each job.
- No run-on sentences or comma splices.
- Capitals: job titles only before a name or in a heading; product and organization names as their owners write them.
- Compound modifiers are hyphenated before a noun.
- No clichés, no wordiness, and no jargon that someone in hiring wouldn't know.
- Credentials, licenses, and technical terms are written the way the field writes them.
- The letter has the date, recipient, greeting, and closing in the project's format.
- The same fact isn't repeated in the summary, the skills, and a bullet without a reason.

On rendered pages, also check that the skim line fits on one line, no paragraph ends with one stranded word, and no number is split from its unit.

## 3. Report and fix

Lead with the number of real problems. For each, give the place, the rule, the current text, and the fix. Fix them only when the user asks or when another skill called this one. Never change a fact, number, or date to fix grammar; reword around it. Run the script again afterward.
