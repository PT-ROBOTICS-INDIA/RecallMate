# RecallMate — Progress Log

Builder: Pratishtha Tripathi
Project: RecallMate — Study Focus & Recall Coach

## Day 1 — December 8, 2026

Today I set up the base of my project.

I confirmed my Python installation and it reported Python 3.15.0.
I created my project folder at C:\Users\prati\Documents\RecallMate.
I ran `python -m venv venv` to create a virtual environment, because I want RecallMate's packages separate from the rest of my laptop.

Activating it failed at first with the PowerShell "running scripts is disabled" error. I fixed it by setting the execution policy for the current process only, so nothing on my system changed permanently.
After that, `\venv\Scripts\Activate` worked and I could see (venv) in my prompt.

I then started installing Streamlit with `pip install streamlit`.
The install kept breaking with a NewConnectionError while reaching PyPI.
I checked whether a proxy was interfering and found none. I also ran `python -m pip config debug` and saw some `false` values, which I later understood are normal configuration values and not failures.
I have not installed Streamlit yet. This is where Day 1 ended.

### Where I am
Environment is ready. Package installation is blocked by a network issue.
My next action is to retry the install with a longer timeout.

## Day 2 — December 9, 2026 (Learning day)

I did not write any code today. I watched YouTube videos on Streamlit basics — how buttons, session_state and forms work — because the next day I needed to build the timer, reflections and recall answers. It helped me understand why session_state matters, otherwise everything resets on a refresh.

## Day 3 — December 10, 2026

Today I stopped coding for a while and looked at how I was documenting the project. I realised I had been mixing two different things: real errors, and normal progress. I decided to separate them. `error_log.md` will only hold actual errors, their cause and their fix. `progress_log.md` will hold what I built and what I decided.

### Setting up the environment
Streamlit finally installed. The earlier NewConnectionError did not repeat, so it was probably a temporary network problem. But I noticed the prompt had no (venv), and the Scripts path pointed to my global Python. So I reactivated the venv and reinstalled Streamlit inside it. `pip show streamlit` confirmed the Location is my project's venv. pip showed a notice about a newer version, and I decided not to upgrade in the middle of this step.

### Getting the app on screen
Today the project finally had a face. I wrote app.py with a title and one line of text, then ran streamlit run app.py. A Windows Firewall prompt asked about networks, and I allowed only private because the app only needs to run on my laptop. When the browser opened, I saw "RecallMate" and "Study Focus & Recall Coach" on the screen.

### Building the timer
Then the page started responding to me. I added a "Start a focus session" button, and a line appeared below it. No timer ran yet, but for the first time the app reacted to something I did. I built a real countdown next and tested it with one minute before changing it to 25 * 60. The first timer could count down but not stop, so I changed the code to remember when the session should end. I tested Stop, then Start again, and it began fresh. I also set the timer to five seconds once to see the finish message, then changed it back.

### Saving reflections
Once the timer felt solid, I built the recall part. When a session ends, the app now asks what I studied and saves the note under "Past reflections". My first attempt had a bug: the completion message showed but the writing box never did, because I had tied the box to the countdown logic. After I moved it outside and relied on a completed flag, it appeared. Then I saved reflections into reflections.json so they wouldn't vanish on refresh, and confirmed the note survived a full page reload.

### Recall practice
Next I wanted the app to actually make me recall something. I added a "Recall practice" button that picks a saved reflection at random and asks me to explain it from memory. Then I added a box to write my answer and a "Save recall answer" button, storing each answer in recall_answers.json. Getting the confirmation to show took several tries, which became Error 5 in my error log. Putting the box and button inside a form finally fixed it.

### Fixing what refresh hid
Once the recall answers were saving, I refreshed to check they would stay, and at first they didn't—the screen fell back to the bare button. But the answer was safely in recall_answers.json; I had just never written anything to display it. I added a "Past recall answers" section, and a refresh now keeps everything in place. This became Error 6 in my error log. What stayed with me is that saving and showing after a refresh are two separate steps, and a success message only proves the first one happened.

### Adding dates to recall answers

I wanted to know when I wrote each answer, so I added the date and time to new entries in "Past recall answers". Older answers don't have a saved date, so I show "earlier" instead of guessing. I saved a new answer, refreshed the page, and checked that its date and time were still visible.

### Deleting old recall answers

My recall list was growing and I had no way to remove an answer I no longer needed. I added a delete button under each saved answer. Deleting one removes it from the list and rewrites recall_answers.json straight away, so it doesn't come back after a refresh. I tested it by deleting an answer and reloading the page, and it stayed gone.

### Where I stopped

Today ended with the recall feature holding real data: answers save with a date, show after a refresh, and can be deleted. My next step is to add a self-rating (Again, Hard, Good, Easy) to each answer so I can see which topics I keep forgetting. I haven't tested that yet—it's the first thing I'll do next time.

## Day 4 — December 11, 2026 (Learning day)

Today I watched videos on Streamlit widgets — radio buttons versus normal buttons, and how st.form behaves. I did this because I needed to add a rating (Again, Hard, Good, Easy) to each recall answer and save it correctly.

## Day 5 — December 12, 2026 (Learning day)

Today I watched beginner videos on Git and GitHub — how to create a repo, commit and push. My next step was to put the project on GitHub, and it was my first time doing it.

## Day 6 — December 13, 2026

### Picking up where I stopped

Last time I ended with the recall answers working: they save with a date, show after a refresh, and can be deleted. I had also decided my next step was a self-rating (Again, Hard, Good, Easy) on each answer, so I could see which topics I keep forgetting. I had not started it yet.

Before going back to that, I wanted to put the project somewhere safe. So today I took a detour and put RecallMate on GitHub, and the self-rating is still waiting for me right where I left it.

### Putting RecallMate on GitHub

Today RecallMate left my laptop for the first time. I created a public GitHub repository, connected my project folder to it, and pushed my first commit. Until now the project only lived on my laptop, so seeing it online made it feel more real.

Before committing, I made a `.gitignore` file. My `venv` folder has thousands of files that only matter on my own computer, and I did not want them hiding my real code. I also added `.env` and `secrets.toml` to it, so that if I use an API key later, I cannot upload it by accident.

The push did not work the first time. GitHub rejected it because of my email privacy setting (Error 7), and then I got stuck in a rebase because of a typo. I wrote both of these in my error log. In the end the commit went through with GitHub's private noreply email.

### Carrying on from here

The GitHub detour is done, so I am going back to the exact spot I paused at. My next step is the self-rating for each recall answer, starting with just the four buttons and saving the choice. Once that saves and survives a refresh, I will use it to spot the topics I keep forgetting.

### Adding a self-rating to each answer

Today I picked up the step I had paused on. After I write a recall answer, the app now asks how well I recalled it, and gives me four choices: Again, Hard, Good, and Easy. The rating is saved with the answer in recall_answers.json, and it shows up next to the topic and date in "Past recall answers".

My first version used a row of radio options inside a form. It looked fine, but every answer was saved as "Again" no matter what I picked, because the form reset the choice to the first option the moment I submitted. I could see the wrong rating in the list and in the file, which is how I caught it. I replaced the radio with four separate buttons, one for each rating, so the value I click is the value that gets saved.

Now each answer carries its rating, and older answers that were saved before this show "not rated" instead of a fake one.

### Making the repo understandable

The app worked, but anyone opening the repo would only see files and no idea what the project was. I added two things: a requirements.txt so the app can be installed with one command, and a README that explains what RecallMate does, why I built it
for my sister and me, and how to run it.

I wrote the README in my own words and kept it honest. Under "Project status", the weak-topics feature is listed as next, not done, because it is not built yet. The README also points to my progress and error logs, so the work behind it is visible
and not just the finished result.

### Finding my weakest topics

The last piece was using the ratings, not just storing them. I added a "Weakest topics" section that reads every saved answer, counts how often each topic got Again, Hard, Good, or Easy, and lists the weakest ones first.

I gave "Again" double weight and "Hard" single weight, because forgetting completely is worse than struggling. Topics rated only Good or Easy do not show up at all.

I tested it with my saved "persistence test" topic. I rated it Again, and it appeared at the top with Again: 1. Then I rated it Easy, and the weak count did not change, which showed that only the weak ratings are being counted.

This closes the plan I wrote on Day 2: note what I studied, then test myself, then see what I keep forgetting.

### Keeping personal data out of the repo

After the weakest topics section worked, I noticed that recall_answers.json and reflections.json would soon be pushed to GitHub too. Both hold my real answers and notes. I added them to .gitignore so they stay on my laptop and never go into the public repo. The app still works because these files are created again when I save something.

### When .gitignore was not enough

Adding the two files to .gitignore felt like the end of it, but it was not.
A little later I understood my mistake: .gitignore only stops git from tracking a file it is not already tracking. Both files had already been committed and pushed in an earlier commit, so they were still sitting in the repo's history, and the public repo still had them.

I checked this properly before panicking. I ran git log --oneline -- recall_answers.json and it showed the exact commit that had added the file. That confirmed the data was in history, not just on disk.

To fix it I had to rewrite the history, not just add an ignore rule. I used git filter-branch to strip both files out of every commit, then force-pushed so GitHub matched my cleaned copy. The push did not go through at first because I had unstaged changes, and when I stashed them and later tried to pop them back, the stash had been broken by the same rewrite. For a moment I thought I had lost my notes. I recovered them from the backup that filter-branch keeps under refs/original, and put the files back on disk while keeping them untracked.

This whole thing is written out step by step in error_log.md as Error 10.
What I actually learned is bigger than the fix: .gitignore is not a cleanup tool. It protects files from being added in the future, not files that are already in. And before rewriting history, I should always keep a separate copy of anything personal that I cannot afford to lose.

### Putting the ratings to work: a review schedule

After the weakest topics section, my ratings still only described the past. I wanted them to tell me what to do next, so I added a "What to review today" section. It looks at the rating I gave each topic the last time I recalled it and works out when that topic should come back: Again after 1 day, Hard after 2, Good after 4, and Easy after 7. Any topic whose review date has arrived shows up here.

I used the latest rated answer for each topic, so if I recalled the same topic more than once, only the most recent rating decides its next review. I tested it with a demo topic: I rated it Again, and it did not appear today but was set to come back tomorrow, which is exactly what I wanted.

### Always showing past answers

I also tidied the "Past recall answers" section. Before, it only appeared in certain situations and the date printed with an extra closing bracket. Now it always shows, and each answer lists its topic, rating and date cleanly.

### Editing an answer, not just deleting it

The last thing I added was editing. Until now I could delete an answer but not correct it, so a small typo meant losing the whole entry. Each answer now has an Edit button that opens its text in a box, with Save changes and Cancel. There is also a Delete button to remove an answer I no longer want.

I kept it simple: only one answer opens for editing at a time, and every change is written straight back to recall_answers.json so it survives a refresh. I tested all of it myself — editing, saving, cancelling and deleting — and each one behaved correctly.

### Tidying the README and saving the day's work

Once the features were done, I made the README match what the app can actually do. I updated the "Project status" list so it shows the review schedule and the edit/delete option, and moved the automated tests to "next" instead of claiming they exist.

I also fixed two small things I noticed while reading it back. My "Past recall answers" line said newest on top, but my app actually shows them oldest first, so I corrected it to match reality. And my clone command inside the code block had turned into a broken markdown link, so I replaced it with a plain URL that actually copies.

With the code, README and progress log all in step, I committed and pushed everything to GitHub so the day's work was safe.

**Next target:** write small automated tests for the review-date and weakest-topic logic, so a mistake gets caught by a test instead of only by me clicking around.

## Day 7 — December 14, 2026

### The schedule came back on its own

Yesterday I rated my "Persistence Test" topic as Again on purpose, to check whether the app would remember it for tomorrow.

Today it did. "Weakest topics" showed Persistence Test with Again: 5, Hard: 0. "What to review today" showed it as last rated Again, due 14 Dec 2026 — today.

Seeing both sections side by side made the difference clear to me. Weakest topics counts every rating I have saved. What to review today only uses the latest one. One remembers history, the other decides what I should study now.

I also realised I had only been checking my code by clicking around in the app. But a review schedule is supposed to work when I am not looking. That is why I want to write small tests for the review date and weakest topic logic next.

### Tests, and a README I could stand behind

Today I moved the review schedule logic out of `app.py` and into its own file, `recall_logic.py`. The reason was simple: I could not test a rule like "Good means review in 4 days" by clicking around the app. I could only see today's answer. A mistake in a date would show up tomorrow, or next week, when I had already forgotten what I changed.

So I wrote `test_recall_logic.py` and ran it. For the first time I had something that told me "this still works" without me opening the browser and checking by hand.

After that I read my own README properly, the way a stranger would. I found three real problems. A code block was never closed, so the line explaining the localhost address had been swallowed into the terminal commands. My Files list did not mention `recall_logic.py`, `test_recall_logic.py`, or `reflections.json` — the three newest files in the project. And there was no Project status section at all, so a reader had no way to tell what was finished and what was not.

I fixed all three, and added one line about why I started writing tests. Then I checked the whole thing in the Markdown preview instead of trusting the raw text.

### Where I stopped

Today ended with the review logic in its own file and a test file that checks it. The next step is to look at the app the way a new user would, and fix what feels unfinished.

## Day 8 — December 15, 2026

### Making delete safer

Until today, pressing Delete removed an answer immediately. A wrong click meant losing the answer for good, so I decided that deleting should ask first.

Now Delete shows a warning, "Are you sure you want to delete this answer? This cannot be undone," with a button to confirm and a Cancel button. I tested all three paths: Delete shows the warning, Cancel keeps the answer, and confirming removes it. After a refresh, the deleted answer stayed gone.

It did not work the first time. The app crashed with an AttributeError because I used a new value, `confirm_delete`, without creating it when the app starts. Then I hit an indentation error after updating code. Both are in `error_log.md` as Error 12 and Error 13. What I took from it is that every value kept in `session_state` has to exist before the code reads it.

### Making the app kinder to empty and old data

I also went through the app looking for places that could break or confuse someone new. Older answers saved before ratings and dates existed now show "not rated" and "earlier" instead of crashing. Empty sections now say what to do next, such as "Finish a focus session and save what you studied." If I press a rating without writing an answer, the app warns me. A short line also shows how many reflections and recall answers I have saved.

### Searching old reflections

By now I had enough notes that finding one meant scrolling through the whole list. I added a search box above Past reflections, so a single word pulls out the matching notes.

The filter ignores upper and lower case, and a blank box shows everything again. The label says "Filter reflections. Leave blank to show all," so the behaviour is clear without reading the code.

It looked broken at first. I typed "pers" and the list did not move, and I assumed the lower case letters were the problem. The real reason was that Streamlit sends the text only when I press Enter, not on every key. Once I pressed Enter, the filter worked. It is written up as Error 14.

### Checking the checklist against the code

I stopped trusting my memory and opened app.py next to my checklist. Four boxes were ticked that were not true: the count line, the strengths section, weakest topics, and "What to review today" were never on the page. The logic existed in recall_logic.py, but app.py never called it.
I added a strengths function and four small sections that finally show the data I was already saving. Again comes back in a day, Easy in a week, and the weak topics list comes from my real ratings.

### Grouping notes by subject

I wanted to see my reflections by subject, not in one long list. But I did not want to touch reflections.json, because that file already works and holds all my notes.

So I kept tags in a separate small file, tags.json, and left the main file alone. A tag is optional: if I leave the box blank,  the reflection saves exactly like before and nothing breaks.

The code turned out small. One input box under the reflection box, one dictionary that maps a note to its subject, and a Subjects section at the bottom that groups my notes and shows a count next to each subject.

I tested it with a real session: wrote a reflection, tagged it Biology, refreshed the page, and it was still there under Subjects. Older reflections without tags stayed in Past reflections as usual.

### Taking my data out

Tags were done, but my notes still only lived inside the app. If I ever stopped using it, everything I wrote would be stuck in three json files I could not read easily.

So I added an export button at the bottom. One click downloads everything as a single JSON file: my reflections, my recall answers with their ratings and dates, and my tags. I put the date in the file name, so two backups never overwrite each other.

The button only appears once there is something to export. If I have not saved anything yet, the app just tells me to save a reflection first instead of handing me an empty file.

I tested it by exporting, opening the file in Notepad, and checking that all three parts were there. Then I deleted the downloaded file and confirmed the app still worked without it.

### Counting my sessions

The timer forgot each session as soon as it hit zero. I saved a count in
`stats.json` and showed it at the top. To test it without waiting 25 minutes, I
changed the timer to five seconds, ran a session, and saw the count go up by one.
It survived a refresh, so I set the timer back to 25 * 60.

### Seeing my ratings at a glance

Last came a bar chart of my ratings: Again, Hard, Good and Easy. I saved one
answer rated Good, the Good bar grew by one, and the numbers matched what I could
count in `recall_answers.json` by hand.

### Emptying the answer box after saving

Saving an answer worked, but the text stayed in the box. When the next topic came up, I had to backspace the whole old answer before writing the new one. That should not be my job.

Streamlit has no direct way to empty a text box. My first try changed the box's key after every save, which looked like the right idea but still left the old text on screen. Then I learned that a widget's value can only be changed before the widget is drawn. So I emptied the box at the top of the page, before it appears, and set a flag to do that after every save and every new topic. My saved message also had to be kept in `session_state`, so it survives the rerun that clears the box.

This is Error 15 in my error log. What I learned is that changing a widget's key is not the same as clearing its value.

### Where I stopped

Day 8 ended with the last three features in place — export, a session counter and a ratings chart — plus a cleaner recall flow that starts with an empty box every time.

**Next target:** test the whole app the way a new user would, including opening it with no data files at all.

## Day 9 — December 16, 2026

### Testing like a stranger

My next target from Day 8 was to test the whole app the way a new user would. Today I did that.

### What I tested

- Closed and reopened the app: all my data (reflections, answers, session count) came back.
- Finished a full focus session: the session counter went from 6 to 7, and stayed at 7 after a refresh.
- Saved an answer rated "Good": the Good bar in the chart grew, and stayed after a refresh.
- Deleted an answer: it stayed deleted after a refresh.
- Checked Weakest topics and What to review today against my real ratings.
- Clicked buttons in the wrong order (no topic, empty answer): the app did not crash.
- Temporarily renamed my JSON files to test a fresh start: the app opened cleanly with friendly empty messages, no crash. Then I renamed the files back and my data returned.

### Final screenshots

- Captured final app screenshots in `Evidence/`, covering the main flows: the timer screen; past reflections with subject tags; recall answers with ratings and dates; weakest topics with the review schedule; and the ratings chart and added to the README.
- Added development process screenshots in `Evidence/Process/` for the real errors I faced: a package install error, a GitHub push rejection, a delete-confirmation bug, and a syntax error.
- Kept the two sets in separate folders so the README screenshots stay clean and the error photos still tell the honest debugging story.

### Documentation and final commits

- Added a "Development Process" section to README, with a table linking each error screenshot with its correct path.
- Made two focused commits: one for the screenshots, one for the README update. Pushed both to GitHub.
- Lesson: small, single-purpose commits are easier to review and revert than one large mixed commit.

### Where I stopped

All the features are built, tested, and documented. Screenshots are in place. What's left is the demo video, the project story, and the final repository check.

## Day 10 — December 17, 2026 (Learning day)

### Learning about demo videos

Today I did not make any code changes or record the demo. I only watched and read free online resources about how to create a project demo video.

I did this as preparation for the RecallMate demo. The next step is to plan and record the actual demo video.

## Day 11 — December 18, 2026

### Improving the README

Today I updated the README so it explains the project more clearly. I worked on four sections: What it does, Testing, Project status, and How to run. I also checked the README in Markdown preview to make sure the screenshots and formatting were showing correctly.

### Test evidence

I ran the tests for the recall logic and they passed. Before that, the `pytest` command was not recognised, so I tried again until the tests ran successfully. I added the pytest error screenshot and the test-result screenshot to the Development Process table in the README, using the files in `Evidence/Process/`.

### Repository details

I set the GitHub repository description and topics so the project is easier to find and understand. I also committed and pushed the README and test evidence changes to GitHub.

### Where I stopped

The README, test evidence and repository details are updated and pushed. The documentation now matches what the app actually does, and the test screenshots are linked in the Development Process section.

**Next target:** plan and record the RecallMate demo video, and do a final check of the GitHub repository.