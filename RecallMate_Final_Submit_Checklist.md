# RecallMate — Final Submit-Ready Checklist (Complete)

Built by me, Pratishtha Tripathi. This is everything that must be true before
I call this project finished. I have gone through it carefully, remembering
every step, so that nothing is forgotten.

Honest rule: I tick a box only after I have saved, refreshed the page, and
seen it still work. If it breaks, it goes into error_log.md and the box stays
empty.

Scope reminder: I am finishing up to "nice to have." Stretch features
(multiple subjects, streak, dark mode, reminders) are intentionally NOT part
of this project. A small, complete, honest app beats a big, broken one.

===========================================================================
PART 1 — FIX THE KNOWN BUGS (do these first)
===========================================================================

- [ ] Test "What to review today": rate a topic Again today and confirm it is
      due tomorrow, not today.
- [ ] Move "Past recall answers" out of the current-topic block so it always
      shows, even when no topic is picked.
- [ ] Remove the extra ")" in the date line so it prints cleanly:
      entry.get('date', 'earlier').
- [ ] Read the whole app.py once, slowly, for any other typo or broken label.

===========================================================================
PART 2 — HIGH VALUE FEATURES
===========================================================================

- [ ] Edit a saved recall answer (right now I can only delete).
- [ ] Ask for confirmation before deleting an answer.
- [ ] Empty-state messages: friendly text when there are no reflections, no
      answers, or nothing due today.
- [ ] Show a count: how many reflections and how many recall answers I have.

===========================================================================
PART 3 — NICE TO HAVE (only after Parts 1 and 2 are solid)
===========================================================================

- [ ] Strengths section: show topics I rated Good or Easy most.
- [ ] Search or filter past reflections by keyword.
- [ ] Add a tag/subject to each topic so I can group them.
- [ ] Export my data to a file (so my notes are not trapped in the app).
- [ ] Simple chart of my ratings over time.
- [ ] A session counter: how many focus sessions I have completed.

===========================================================================
PART 4 — TESTING (test like a stranger, not like the builder)
===========================================================================

- [ ] Fresh start: close the app, reopen, confirm all saved data returns.
- [ ] Run one real focus session from start to finish.
- [ ] Save a reflection, refresh, confirm it is still there.
- [ ] Do a recall attempt, rate it, refresh, confirm the rating is still there.
- [ ] Delete an answer, refresh, confirm it stays deleted.
- [ ] Check "Weakest topics" and "What to review today" match my real data.
- [ ] Click buttons in a weird order (no topic, empty answer) and make sure
      nothing crashes.
- [ ] Test a fresh data state (temporarily rename the json files) and confirm
      the app starts clean without crashing.

===========================================================================
PART 5 — GIT AND REPO HYGIENE
===========================================================================

- [ ] `git status` shows no personal data files (recall_answers.json and
      reflections.json must be ignored).
- [ ] .gitignore still lists venv/, __pycache__/, *.pyc, .env, and
      .streamlit/secrets.toml.
- [ ] requirements.txt lists exactly what the app needs (streamlit).
- [ ] Every file in the repo belongs there; delete any junk files.
- [ ] Latest changes committed with a clear, honest message.
- [ ] Everything pushed; the GitHub page matches my laptop.
- [ ] Open the repo on GitHub and confirm my personal data is NOT visible.

===========================================================================
PART 6 — DOCUMENTATION (the part people actually read)
===========================================================================

- [ ] README.md rewritten in my own words:
        - what RecallMate is (one honest paragraph)
        - why I built it (my real reason)
        - how to run it (exact copy-paste commands)
        - what works now and what is next (next = not done)
        - screenshot(s) embedded
- [ ] progress_log.md tells the full story from Day 1 to now, in my voice.
- [ ] error_log.md has every real error with its cause and fix, including
      Error 10 (the git history cleanup).
- [ ] Nothing anywhere says "AI-powered" (it is not).
- [ ] No invented feature is described as finished.

===========================================================================
PART 7 — MAKE IT SHOWABLE
===========================================================================

- [ ] Take 3-4 clean screenshots: timer running, a saved reflection, a rated
      recall answer, and the review list.
- [ ] Save them in a screenshots/ folder in the repo and link them in README.
- [ ] Write project_story.md: the problem, the hardest bug and what it taught
      me, and what I would build next. This is my application raw material.
- [ ] Show the app to one family member or friend for 5 minutes and fix the
      one thing that confused them.

===========================================================================
PART 7B — 2-MINUTE DEMO VIDEO
===========================================================================

- [ ] Plan the 2 minutes before recording (structure below).
- [ ] Record the screen while actually using the app, not slides.
- [ ] Show real, honestly saved data.
- [ ] Keep it under 2 minutes; short and clear beats long and slow.
- [ ] Upload it (YouTube unlisted or Google Drive) and put the link in the
      README and in my application notes.
- [ ] Watch it once: audio clear, nothing private on screen (close other
      windows, hide personal files).

Suggested 2-minute structure:
  0:00-0:15  Who I am and what RecallMate does, in one sentence.
  0:15-0:45  Start a focus session and show the timer running.
  0:45-1:15  Save a reflection, do a recall attempt, give it a rating.
  1:15-1:45  Show "Weakest topics" and "What to review today," and explain in
             one line how the ratings drive the review.
  1:45-2:00  What I learned building it and what I would add next.

Recording tips:
  - Free screen recorder: Windows Xbox Game Bar (Win+G) or OBS.
  - Record somewhere quiet; a phone mic is fine if the room is silent.
  - No need to show my face unless I want to.
  - Do a 20-second test clip first to check audio and screen size.
  - If I stumble, re-record the whole thing in one take.

===========================================================================
PART 8 — FINAL FREEZE
===========================================================================

- [ ] Final read of README, logs, and story; fix only small wording.
- [ ] No new features after this point.
- [ ] Final commit and push.
- [ ] One last fresh run to confirm it all works.
- [ ] Write one final progress_log entry: "where the project stands now."

===========================================================================
REMEMBER (be honest with myself)
===========================================================================

No project makes me "MIT ready," and no checklist guarantees admission. What
this gives me is something real: an app I built, use, fixed, and can explain
truthfully. Every sentence I write about it will be true. That honesty is the
whole point, and it is worth more than any exaggerated feature.
