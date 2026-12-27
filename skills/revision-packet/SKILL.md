---
name: revision-packet
description: Build the printable review copy of an application in Word so the user can mark it up. A quick copy holds only the resume or only the letter. A full packet holds a cover page, the posting, the letter, and the resume. Use when the user says "print the resume," "print the letter," "make the packet," "review packet," or "revision packet," or wants a fresh printout after edits.
---

# Revision packet

Makes a **review copy** from the clean files in `submit/`. It's regenerated every round. It's never edited as the record of a change, never copied over `submit/`, and never sent to an employer.

## 1. Pick the mode

- **Quick:** the user names one element ("print the letter").
- **Full:** the user asks for a packet, or it's the first printout of a new application.

## 2. Check the inputs

- The .docx files in `submit/`. If a `~$` lock file sits beside one, ask the user to save and close it.
- `posting.json`, for the posting page and the underlines.
- `cover.json`, for a full packet. Write it from the draft, the posting, and the tracker. Ask about anything unknown.

```json
{
  "posted": "date posted, or when it was found",
  "pay": "as posted, or \"not listed\"",
  "benefits": "standout benefits only",
  "arrangement": "on-site, hybrid, or remote; days, shift, and place",
  "employment": "full-time, part-time, contract, or seasonal",
  "match": ["three proofs, one sentence each"],
  "gaps": ["three gaps, each with an honest answer"]
}
```

## 3. Build

```
python tools/build_revision.py "<folder>" --mode full
python tools/build_revision.py "<folder>" --mode quick --element resume|letter|both
```

**Full packet:** each part starts on an odd page, for two-sided printing.

1. Cover page: employer, title, date generated, date posted, a blank for the date applied, pay, benefits, arrangement, employment type, match points, and gaps
2. The posting: two compact columns, one page if it fits, with pay and benefits highlighted
3. The cover letter, or the saved form answers if the employer doesn't take a letter
4. The resume, with phrases copied word for word from the posting underlined

**Both modes:** 1.5 line spacing in the letter and resume, employer and title in the header, and "Page N of M · generated <date and time>" in the footer.

The script also saves the exact `submit/` files it used to `.baseline/printed/` with the same time stamp. **apply-markup** needs them.

## 4. Look at it

Render the pages to images in `_check/` and look at them. Check the odd-page starts, the fonts, that the letter's signature sits with its closing, and that nothing is cut off. Fix problems before handing it over.

## 5. Print or open

Give the user the file, or open it in Word. Print only when the user says to. If the printer can't print both sides automatically, explain how.
