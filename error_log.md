# RecallMate — Error Log

I keep this file for real errors only. Normal progress goes in
progress_log.md.

## Error 1 — PowerShell blocked my activation script

Date: December 8, 2026
Where: Activating my virtual environment

What I saw:
"running scripts is disabled on this system"

Why it happened:
PowerShell's execution policy was set to Restricted, so it refused to
run Activate.ps1 even though the file was fine.

What I did:
I ran `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.
I chose the Process scope on purpose, because it applies only to that
one terminal window and does not loosen security for my whole laptop.
Then I activated the environment again and it worked. [680]

Status: Fixed.
What I learned: The error was about PowerShell's policy, not about
Python or my virtual environment. Reading the exact message saved me
from reinstalling Python for no reason.

## Error 2 — pip could not reach PyPI

Date: December 8, 2026
Where: pip install streamlit

What I saw:
"Retrying after connection broken by NewConnectionError"

Why it happened:
pip could not open a connection to the package server. This is a network
level problem, not a problem with Streamlit itself.

What I tried:
- Ran the install again, in case the connection failure was temporary.
- Checked for proxy environment variables. None were set.
- Ran `python -m pip config debug`. The `false` entries I saw were normal
  configuration values, not errors.
- Confirmed my internet was working outside the terminal.

Status: Not resolved yet.
What I learned: A package that "fails to install" is often not broken.
The real cause can sit outside the code entirely, in the network layer.

## What I want to remember for next time

Copy the exact error text before searching for a fix.
Change one thing at a time, so I know what actually solved it.
Write the cause down, not just the command that fixed it.
Update: The error did not repeat on December 10. Cause not confirmed,
likely a temporary network problem.

## Error 3 — Streamlit installed outside my virtual environment

Date: December 10, 2026
Where: pip install streamlit --timeout 60

What I saw:
The install said it succeeded, but my prompt had no (venv) in front
of it. The PATH warning pointed to my global Python Scripts folder.

Why it happened:
I ran pip without activating the venv in this terminal session. The
activation I did earlier did not carry over.

What I am doing:
Activating the venv again and reinstalling Streamlit inside it.
Result: Activated the venv, reinstalled Streamlit, and ran pip show
streamlit. The Location points to RecallMate\venv\Lib\site-packages,
so it is now inside the project environment.
Status: Fixed.
What I learned: A successful install does not tell me where the
package went. I check for (venv) before every pip command.

### Error 4: Reflection box never appeared after a session ended

When the timer finished, I could see "Session complete. Take a short break." but the box to write what I studied was missing.

At first I couldn't tell why, because the message proved the session had ended. The problem was that I had put the reflection box inside the same block that ran the countdown, so it depended on the timer logic staying alive. Once the timer stopped running, that part of the page didn't get drawn the way I expected.

I fixed it by separating the two ideas. The countdown now only sets a "completed" flag when it finishes, and the message and reflection box are drawn outside the timer, based on that flag. Now the box shows up on its own after the session ends.

## Error 5: Save recall answer button showed no confirmation

When I clicked "Save recall answer", the message "Saved your recall answer." never appeared, even though there was no error in the terminal and my answers were still being written into recall_answers.json. After refreshing, the text box was empty again.

Cause: I had shown the saved message, then called st.rerun() right after it. The rerun rebuilds the page from scratch, so the message was erased before I could see it. The empty box after refresh was the same thing—the box is rebuilt fresh every time.

First attempt: I set a flag and tried to show the message after the rerun, but it still didn't display reliably.

Second attempt: I moved the text box and its button into an st.form with st.form_submit_button, so the input and button submit together and the message can show in the same run.

Status: Fixed. After switching to a form, the green "Saved your recall answer." message appeared correctly.

## Error 6 — Recall answers saved but not shown after refresh

**Problem:** I saved a recall answer and saw the "Saved your recall answer" message. After refreshing the page, my answer was gone from the screen and I was back on the "Give me something to recall" button.

**Check:** I opened `recall_answers.json` in VS Code. The topic and answer were both there, so the data was saved correctly.

**Cause:** The app loaded the saved answers into `st.session_state.recalls`, but I had no code to display that list. Also, `current_topic` resets to `None` on refresh, so nothing appeared.

**Fix:** I added a "Past recall answers" section that loops over `st.session_state.recalls` and shows each topic and answer.

**Lesson:** Saved and shown after refresh are two different things. A success message only proves the write worked, not that the data comes back. I need to test both.

**Status:** Fixed

