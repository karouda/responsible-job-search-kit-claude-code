---
name: submit-application
description: Finish an application and record it. Use when the user says the files are final, "ready to submit," "export the PDFs," or asks for help with a form question, and when the user says "applied," "I got rejected," "I'm withdrawing," or "they want an interview." Never submits anything itself.
---

# Submit and record

The user uploads and submits. Never fill in or submit a form for them.

## Finalize

1. **Confirm** that the user says the files are final, the posting is still open, and neither file is open in Word.
2. **Clean:** `python tools/read_marks.py marks "<file>"` must find no tracked changes or comments. If it finds any, they may be edits that were never applied; use **apply-markup**. Set the letter's date to today, and run **style-check**.
3. **Export the PDFs once,** with the export script in `tools/`. The page count that matters is the one in the PDF. If it's over the limit, cut the least relevant bullet in the .docx and in `draft.md`, then export again.
4. **Look at every page** as an image. Fix any substituted font, stranded word, or signature on the wrong page now, not as an optional extra.
5. **Follow the employer's instructions** on file type, file names, and extra documents. If a form asks for Word files, send the .docx.
6. **Form questions:** draft short, true answers and save them in `submit/application-answers.md`. Ask the user about pay expectations, work authorization, criminal history, disability, veteran status, and other legal or demographic questions. Never guess, and don't store sensitive answers.
7. **References:** include only people who have agreed, and only if the employer asks.
8. Give the user the file paths and the direct link.

## Record, after the user says "applied"

1. Rename the folder to `Applied - …`, and move it into `targeted/Applied/`.
2. Update the tracker: status Applied, date, URL used, links to the final files, next action, and a follow-up about 10 days out.
3. If there's a work-search log for unemployment benefits, add the application in the format it requires.
4. Note it in `draft.md` and `CHANGELOG.md`, then back up. Check that the sent files are included.
5. Offer **outreach**.

## Later

- **Interview:** set the status to Screen or Interviewing; record the date, format, and names; and offer to prepare from the draft's gap notes and the stories in `facts/praise.md`.
- **Rejected or withdrawn:** record the date and reason, clear the follow-up, move the folder to `targeted/Closed/`, and fix its links. The application still counts in any work-search log.
- **An offer arrives:** set the status, list the terms next to the user's own, and point out anything to clarify. Leave legal questions to an attorney.
