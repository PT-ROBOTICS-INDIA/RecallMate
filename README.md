# RecallMate

A simple study tool that helps me recall what I learn, built with Python and Streamlit.

## What it does

### Focus and reflection
- A 25-minute focus timer with start and stop
- Saves a reflection after each session
- Optional subject tags, grouped into a Subjects section
- Search past reflections by any word

### Recall practice
- The app picks one of my saved reflections at random and asks me to explain it from memory
- I rate how well I recalled it: Again, Hard, Good, or Easy
- Each answer is saved with its topic, date, and rating
- Answers saved before the rating feature existed show "not rated"
- Edit saved answers, and delete them after a confirmation

### Progress and review
- Weakest topics, based on Again and Hard ratings
- A review schedule: Again after 1 day, Hard after 2, Good after 4, Easy after 7
- A session counter showing completed focus sessions
- A bar chart showing how my ratings are spread

### Data
- All data can be exported as one JSON file

## Why I built it

I tutor my younger sister, who is in class 11. While teaching her, I noticed the same thing in both of us: we would read a chapter, feel like we knew it, and then blank out when someone asked us to explain it. Rereading was not fixing it.

So I built RecallMate around one rule: write the answer from memory first, then rate how well it went. The rating is the part that matters to me, because it tells me and my sister which topics we only think we know.

## How I approached it

I did not start with code. I started by watching what actually went wrong when my sister and I studied. We were not lazy, and we were not short of notes. We were rereading, and rereading was making us feel prepared without making us prepared.

So I wrote down the real problem first: we needed to test ourselves from memory, and we needed a way to see which topics we were only pretending to know.

Then I built the smallest version that could test that idea, and I kept fixing it as I went. When every rating saved as "Again", I did not guess. I looked at the saved file, saw the wrong value, traced it to the form resetting itself, and replaced it with separate buttons. My error log has every one of these, including the ones I caused myself.

I had never built anything with Python or Streamlit before this. I learned both while building, one small step at a time, and I pushed each working piece to GitHub as I finished it.

Later, when the review schedule worked, I moved its logic into a separate file and wrote tests for it. Until then I had only been checking my code by clicking around, which cannot catch a mistake that only shows up on another day.

## How to run

1. Clone the repository:

```
git clone https://github.com/PT-ROBOTICS-INDIA/RecallMate.git
cd RecallMate
```

2. Create a virtual environment:

```
python -m venv venv
```

3. Activate it:

On Windows:

```
venv\Scripts\activate
```
On macOS or Linux

```
source venv/bin/activate
```

If PowerShell blocks the script with a "running scripts is disabled" error, run this once in the same window and try again. It only affects that window, not your whole system:

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

4. Install the requirements:

```
pip install -r requirements.txt
```

5. Start the app:

```
streamlit run app.py
```

The app opens in your browser at the address Streamlit prints, usually `http://localhost:8501`.


## Files

- `app.py` — the Streamlit app.
- `recall_logic.py` — the review date and weakest topic logic, kept separate so it can be tested.
- `test_recall_logic.py` — automated tests for that logic.
- `recall_answers.json` — where my saved answers live.
- `reflections.json` — where my saved session reflections live.
- `requirements.txt` — what the app needs to run.
- `progress_log.md` — what I built, day by day.
- `error_log.md` — the real errors I hit and how I fixed them.
- `tags.json` — subject tags for reflections (created when you first add one).
- `stats.json` — completed focus session count (created after your first finished session).

`recall_answers.json`, `tags.json`, `stats.json` and `reflections.json` are created the first time you save something. They are not in the repo, because they hold personal notes.

## Testing

The review-date logic and the weakest-topic logic live in `recall_logic.py`, separate from the Streamlit interface, so they can be tested without clicking through the app.

`test_recall_logic.py` checks:

- The next review date for each rating (Again: 1 day, Hard: 2 days, Good: 4 days, Easy: 7 days)
- Which topics count as weakest, based on how often they were rated Again or Hard
- Edge cases, such as a topic with only one rating, or a topic with no ratings at all

Run the tests with:

```
pytest test_recall_logic.py
```

I wrote these tests after the review schedule started working, because clicking through the app cannot catch a mistake that only appears on a later day.

## Project status

### Done
- Focus timer with start and stop
- Save reflections to a file
- Recall practice with self-rating
- Edit saved answers, and delete them after a confirmation
- Weakest topics
- Review schedule: Again after 1 day, Hard after 2, Good after 4, Easy after 7
- Automated tests for the review date and weakest topic logic
- Search past reflections
- Optional subject tags, grouped into a Subjects section
- Session Counter
- Bar chart of my ratings
- Export all data as one JSON file
- Screenshots and development process documentation

### Next
- Record and upload a short demo video
- Final read-through of docs

## A note on how this was built

I kept two logs while building this. `progress_log.md` records what I finished each day and why I chose the next step. `error_log.md` records the real errors I hit, what caused them, and how I fixed them. I kept them because I wanted an honest record of the work, mistakes included, rather than only the finished result.

## Screenshots

### Home screen and focus timer

![RecallMate home screen and focus timer](Evidence/00-app-full-screen.png)

### Focus timer

![Focus timer](Evidence/01-home-timer.png)

### Recall save confirmation

![Recall save confirmation](Evidence/1a-recall-save-confirmation.png)

### Subjects and saved reflection

| Subjects | Saved reflection |
|---|---|
| ![Subjects](Evidence/02-subjects.jpeg) | ![Saved reflection](Evidence/03-calculus-reflection.png) |

### Search and ratings

| Reflections search | Recall answers and ratings |
|---|---|
| ![Reflections search](Evidence/04-reflections-search.jpeg) | ![Recall answers and ratings](Evidence/05-recall-ratings.jpeg) |

### Weakest topics and ratings chart

| Weakest topics | Ratings chart |
|---|---|
| ![Weakest topics](Evidence/06-weakest_topics.jpeg) | ![Ratings chart](Evidence/07-ratings-chart.png) |

## Development Process

Building RecallMate involved real debugging. These screenshots document a few errors I ran into and fixed:

| Error | Screenshot |
|---|---|
| Package install error | ![Install error](Evidence/Process/01-install-error.jpeg) |
| GitHub push rejection | ![Push rejection](Evidence/Process/02-push-rejection.jpeg) |
| Delete confirmation bug | ![Delete bug](Evidence/Process/03-delete-confirmation-error.jpeg) |
| Syntax/indentation error | ![Syntax error](Evidence/Process/04-syntax-error.jpeg) |
| pytest command not recognised | ![pytest command not recognised](Evidence/Process/05-pytest-not-recognised-error.png) |
| Test run result | ![Test run result](Evidence/Process/06-test-suite-passing.png) |