# RecallMate — Error Log

I keep this file for real errors only. Normal progress goes in progress_log.md.

## Error 1 — PowerShell blocked my activation script

Date: December 8, 2026
Where: Activating my virtual environment

What I saw:
"running scripts is disabled on this system"

Why it happened:
PowerShell's execution policy was set to Restricted, so it refused to run Activate.ps1 even though the file was fine.

What I did:
I ran `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`.
I chose the Process scope on purpose, because it applies only to that one terminal window and does not loosen security for my whole laptop.
Then I activated the environment again and it worked.

Status: Fixed.
What I learned: The error was about PowerShell's policy, not about Python or my virtual environment. Reading the exact message saved me from reinstalling Python for no reason.

## Error 2 — pip could not reach PyPI

Date: December 8, 2026
Where: pip install streamlit

What I saw:
"Retrying after connection broken by NewConnectionError"

Why it happened:
pip could not open a connection to the package server. This is a network level problem, not a problem with Streamlit itself.

What I tried:
- Ran the install again, in case the connection failure was temporary.
- Checked for proxy environment variables. None were set.
- Ran `python -m pip config debug`. The `false` entries I saw were normal configuration values, not errors.
- Confirmed my internet was working outside the terminal.

Status: Resolved. The error did not repeat on December 10. Cause not confirmed, likely a temporary network problem.
What I learned: A package that "fails to install" is often not broken. The real cause can sit outside the code entirely, in the network layer.

## Error 3 — Streamlit installed outside my virtual environment

Date: December 10, 2026
Where: pip install streamlit --timeout 60

What I saw:
The install said it succeeded, but my prompt had no (venv) in front of it. The PATH warning pointed to my global Python Scripts folder.

Why it happened:
I ran pip without activating the venv in this terminal session. The activation I did earlier did not carry over.

What I did:
I activated the venv again and reinstalled Streamlit inside it.
Result: I ran pip show streamlit. The Location points to RecallMate\venv\Lib\site-packages, so it is now inside the project environment.

Status: Fixed.
What I learned: A successful install does not tell me where the package went. I check for (venv) before every pip command.

## Error 4 — Reflection box never appeared after a session ended

Date: December 10, 2026
Where: The reflection box after the focus timer

What I saw:
When the timer finished, I could see "Session complete. Take a short break." but the box to write what I studied was missing.

Why it happened:
At first I could not tell why, because the message proved the session had ended. The problem was that I had put the reflection box inside the same block that ran the countdown, so it depended on the timer logic staying alive. Once the timer stopped running, that part of the page did not get drawn the way I expected.

What I did:
I separated the two ideas. The countdown now only sets a "completed" flag when it finishes, and the message and reflection box are drawn outside the timer, based on that flag. Now the box shows up on its own after the session ends.

Status: Fixed.
What I learned: A message appearing does not prove the whole section ran. Anything tied to a loop stops when the loop stops.

## Error 5 — Save recall answer button showed no confirmation

Date: December 10, 2026
Where: The recall answer save button

What I saw:
When I clicked "Save recall answer", the message "Saved your recall answer." never appeared, even though there was no error in the terminal and my answers were still being written into recall_answers.json. After refreshing, the text box was empty again.

Why it happened:
I had shown the saved message, then called st.rerun() right after it. The rerun rebuilds the page from scratch, so the message was erased before I could see it. The empty box after refresh was the same thing, because the box is rebuilt fresh every time.

What I tried:
First attempt: I set a flag and tried to show the message after the rerun, but it still did not display reliably.
Second attempt: I moved the text box and its button into an st.form with st.form_submit_button, so the input and button submit together and the message can show in the same run.

Status: Fixed. After switching to a form, the green "Saved your recall answer." message appeared correctly.
What I learned: st.rerun() clears anything shown before it, so a message has to be drawn in the same run that follows the rerun.

## Error 6 — Recall answers saved but not shown after refresh

Date: December 10, 2026
Where: Past recall answers after a page refresh

What I saw:
I saved a recall answer and saw the "Saved your recall answer" message. After refreshing the page, my answer was gone from the screen and I was back on the "Give me something to recall" button.

What I checked:
I opened recall_answers.json in VS Code. The topic and answer were both there, so the data was saved correctly.

Why it happened:
The app loaded the saved answers into st.session_state.recalls, but I had no code to display that list. Also, current_topic resets to None on refresh, so nothing appeared.

What I did:
I added a "Past recall answers" section that loops over st.session_state.recalls and shows each topic and answer.

Status: Fixed.
What I learned: Saved and shown after refresh are two different things. A success message only proves the write worked, not that the data comes back. I need to test both.

## Error 7 — GitHub rejected my first push because of my email

Date: December 13, 2026
Where: My first git push to GitHub

What I saw:
GitHub refused the push with error GH007. The message said the push would expose a private email address.

Why it happened:
The email saved in my Git config was my real Gmail address, and I had "Keep my email addresses private" turned on in my GitHub settings. GitHub blocks any commit that would reveal that address, so my very first push was stopped before it reached the repository. My commit was fine; the problem was the identity written inside it.

What I did:
I used the private noreply email GitHub gives me, set it as my Git email, rewrote the author of the commit with an amend, and pushed again. This time it went through.

Status: Fixed.
What I learned: A commit carries an author email with it, so privacy settings can block a push even when the code is perfect. I should set my Git email once, at the start, instead of fixing it after a failed push.

## Error 8 — A typo left me stuck inside a rebase

Date: December 13, 2026
Where: Fixing my commit after the GH007 error

What I saw:
My rebase stopped halfway and would not move forward. When I read the message, I saw I had typed `--ammend` instead of `--amend`. Later I also typed `git rebase continue` without the two dashes, and Git kept showing me the same instructions.

Why it happened:
Git is strict about spelling and about the `--` before long options. A small typo does not always throw a new error; sometimes it just leaves me where I was, which looks like nothing happened.

What I did:
I stopped trying new commands and ran `git rebase --abort` to get back to a clean state. Then I confirmed my config had the noreply email and ran the amend with the correct spelling. After that, `git log` showed the right email on the commit.

Status: Fixed.
What I learned: When a command does not seem to do anything, I should read the message above it instead of running another command. And a fix is not proven until I check it, which for me means `git log`.

## Error 9 — Every rating saved as "Again"

Date: December 13, 2026
Where: The self-rating feature on recall answers

What I saw:
I added four rating choices (Again, Hard, Good, Easy) as radio buttons inside a form. Whatever I picked, the saved answer always showed "Again", both in the list and in recall_answers.json.

Why it happened:
The radio sat inside a form that clears itself after submit. When I pressed submit, the form reset the radio to its first option before the value was read, so "Again" was saved every time.

What I did:
I removed the radio and put four separate buttons in a row, one for each rating. Each button saves the answer with its own rating on the click itself, so there is nothing left to reset.

Status: Fixed. I tested "Good" and "Easy" and both saved correctly.
What I learned: A form that clears on submit can reset a value before I read it. When the saved result and what I chose disagree, the bug is usually in when the value is read, not in the saving.

## Error 10 — Personal data got into git history

Date: December 13, 2026
Where: Cleaning recall_answers.json and reflections.json from my public repo

What happened:
My recall_answers.json and reflections.json had already been committed and pushed to GitHub in an earlier commit. When I later added them to .gitignore, that only stopped new commits. The files were still in the old history and stayed public on GitHub.

Why .gitignore did not fix it:
.gitignore only ignores files that git is not already tracking. A file that is already tracked keeps being tracked. To check this, I ran:
`git log --oneline -- recall_answers.json`
It showed the commit that added the file.

How I fixed it:
I used git filter-branch to remove both files from every commit in the history:
`git filter-branch --force --index-filter "git rm --cached --ignore-unmatch recall_answers.json reflections.json" --prune-empty --tag-name-filter cat -- --all`
Then I force-pushed so GitHub matched my cleaned local history:
`git push origin --force --all`

A second mistake inside the fix:
filter-branch refused to run at first because I had unstaged changes. I stashed them with `git stash`, but when I later ran `git stash pop`, it failed with "not a stash-like commit". This is because filter-branch with --all also rewrote the stash, breaking it.

How I recovered my data:
filter-branch keeps a backup of the old history under refs/original. I saw it with:
`git for-each-ref refs/original`
Then I restored the exact stashed versions of my files from that backup:
`git checkout 13c28bbc -- recall_answers.json reflections.json`
And removed them from git tracking while keeping them on disk:
`git rm --cached recall_answers.json reflections.json`

Status: Fixed.
What I learned: .gitignore is not a cleanup tool for files already in history. And before rewriting history, keep a separate copy of any personal data I care about, because the rewrite can affect things like the stash too.

## Error 11 — README code block was never closed

Date: December 14, 2026
Where: Reviewing README.md before committing

What I saw:
On the rendered page, the line "After that, the app opens in the browser at http://localhost:8501" was showing up inside the grey code box, as if it were a terminal command.

Why it happened:
I opened a code block with three backticks before the bash commands, but never closed it with three more after streamlit run app.py. Markdown kept treating everything below as code until it found another set of backticks.

What I did:
I added three backticks on their own line right after streamlit run app.py. Then I checked the result in VS Code's Markdown preview (Ctrl + Shift + V) instead of trusting the raw text.

Status: Fixed.
What I learned: Markdown does not guess where code ends. A missing closing fence swallows the rest of the page with no warning at all. The source looked fine to me; only the preview showed the damage.

## Error 12 — AttributeError: confirm_delete missing

Date: December 15, 2026
Where: Adding delete confirmation to recall answers

What happened:
After I added delete confirmation, the app crashed with `AttributeError: st.session_state has no attribute "confirm_delete"`.

Why it happened:
I read st.session_state.confirm_delete in the code, but I never created it when the app starts.

What I did:
I added a startup check that sets confirm_delete to None if it does not exist yet, the same way as my other session values.

Status: Fixed.
What I learned: Every session_state value must be created before it is read.

## Error 13 — IndentationError and Cancel button not showing

Where: Updating the delete confirmation code

What happened:
After I updated app.py, I got an IndentationError. After fixing it, the Cancel button was not visible.

Why it happened:
Some lines were not aligned with the if blocks around them.

What I did:
I aligned the lines so they sit at the same level as the matching blocks.

Status: Fixed.
What I learned: In Python, spacing is part of the code. A line at the wrong level belongs to a different block, and the page changes without any error message.

## Error 14 — The search filter seemed not to work

Where: The new search box above Past reflections

What happened:
I added a search box for past reflections, but typing "pers" did not change the list. My note said "Persistence Test", so I thought the lower case letters were failing to match.

Why it happened:
The case was never the problem, because I applied .lower() to both the search text and every reflection. The real cause was that Streamlit's text_input does not update on each keypress. It passes the value only when Enter is pressed or the box loses focus, so the list stayed old while I was still typing.

What I did:
Nothing in the filter logic needed fixing. I kept the filter case-insensitive, and changed the label to "Filter reflections. Leave blank to show all" so the interaction is obvious. Pressing Enter now filters correctly, and clearing the box brings every note back.

Status: Fixed.
What I learned: A Streamlit text box is not a live search bar. Enter is part of how it works, so the interface has to say so instead of leaving the user to guess.

## Error 15 — The answer box kept the old answer after saving

Where: The recall answer box, after picking a rating

What happened:
I wrote an answer, picked a rating, and it saved correctly. But the same text stayed in the box, so when the next topic came up I had to backspace the whole old answer before I could start.

Why it happened:
Streamlit remembers what is typed in a text box and keeps showing it. Saving my answer to the file did not tell the box to forget the old text.

What I did:
I added a flag called clear_recall_box and a fixed key for the box. After every save, and whenever I ask for a new topic, the flag is set to True. At the top of the page, before the box is drawn, the app empties the box and resets the flag. I clear it at the top because Streamlit only allows a widget's value to change before that widget is created.

My first attempt changed the box's key after every save instead. That looked correct but the old text still stayed, so I dropped it and went with clearing the value directly.

Status: Fixed.

What I learned: Changing a widget's key is not the same as clearing its value. If I want an empty box, I should set the value myself, before the box is drawn.

## Error 16 — pytest command was not recognised

Date: December 18, 2026
Where: Running test_recall_logic.py

What I saw:
The terminal did not recognise the `pytest` command, so the tests did not run.

Why it happened:
I had installed pytest earlier, but not inside this project's virtual environment. The terminal was using the venv, where pytest was not available, so it did not recognise the command.

What I did:
I activated the project's virtual environment and installed pytest inside it with `pip install pytest`. Then I ran `pytest test_recall_logic.py` again, and the tests ran and passed.

Status: Fixed.
What I learned: A package being installed somewhere on my laptop does not mean it is available in the environment I am using. pytest has to be installed inside the same venv where the tests run.

## What I want to remember for next time

Copy the exact error text before searching for a fix.
Change one thing at a time, so I know what actually solved it.
Write the cause down, not just the command that fixed it.
Read the message above the command before running another one.
