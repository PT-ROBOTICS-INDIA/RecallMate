import json
import random
import time
import streamlit as st
from datetime import datetime, timedelta

st.title("RecallMate")
st.write("Study Focus & Recall Coach")

# I save reflections in a real file so they survive a refresh or a restart, not just the session.
DATA_FILE = "reflections.json"
# I keep recall answers in their own file so they don't get mixed up with my study reflections.
RECALL_FILE = "recall_answers.json"

# If the file doesn't exist yet or is empty, I just start with an empty list instead of crashing.
def load_reflections():
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def load_recalls():
    try:
        with open(RECALL_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# I need the app to remember whether a session is running, because Streamlit rebuilds the page on every click and forgets everything.
if "end_time" not in st.session_state:
    st.session_state.end_time = None
if "running" not in st.session_state:
    st.session_state.running = False
# I added a separate completed flag because finishing a session is different from just stopping it.
if "completed" not in st.session_state:
    st.session_state.completed = False
# On first load I read old reflections from the file, so nothing is lost.
if "reflections" not in st.session_state:
    st.session_state.reflections = load_reflections()
# I keep the topic I'm currently trying to recall here, so it doesn't change on every click.
if "current_topic" not in st.session_state:
    st.session_state.current_topic = None
# I load my past recall answers too, so they build up over time.
if "recalls" not in st.session_state:
    st.session_state.recalls = load_recalls()
# I keep track of which answer I'm editing, so the app remembers it even after a rerun.
if "editing_index" not in st.session_state:
    st.session_state.editing_index = None

# Start and Stop felt equal to me, so I put them side by side instead of stacked.
col1, col2 = st.columns(2)

if col1.button("Start focus session"):
    # I store the exact moment the session should end, not the seconds left, because a fixed end time survives refreshes.
    st.session_state.end_time = time.time() + 25 * 60
    st.session_state.running = True
    st.session_state.completed = False
    st.rerun()

if col2.button("Stop"):
    # Stopping should fully clear the session, not just pause it, so the next Start begins fresh.
    st.session_state.running = False
    st.session_state.end_time = None
    st.session_state.completed = False
    st.rerun()

if st.session_state.running and st.session_state.end_time:
    remaining = int(st.session_state.end_time - time.time())
    if remaining > 0:
        mins, secs = divmod(remaining, 60)
        st.write(f"{mins:02d}:{secs:02d}")
        # I let go of control for one second, then rerun, because that tiny pause is what keeps the Stop button alive during a session.
        time.sleep(1)
        st.rerun()
    else:
        # My first version wrote the message inside this block and the reflection box never showed, so now I only set a flag here.
        st.session_state.running = False
        st.session_state.completed = True

# The reflection box lives outside the countdown so it shows reliably once a session is done.
if st.session_state.completed:
    st.success("Session complete. Take a short break.")
    note = st.text_area("What did you study in this session?")
    if st.button("Save reflection"):
        if note.strip():
            st.session_state.reflections.append(note.strip())
            # I write the whole list back to the file each time, so the newest note is kept on disk.
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(st.session_state.reflections, f)
            st.session_state.completed = False
            st.rerun()

# I can see everything I have written so far, so I can go back and test myself later.
if st.session_state.reflections:
    st.write("Past reflections")
    for item in st.session_state.reflections:
        st.write(f"- {item}")

# Recall practice picks one saved topic and asks me to explain it from memory.
st.write("Recall practice")
if st.button("Give me something to recall"):
    if st.session_state.reflections:
        st.session_state.current_topic = random.choice(st.session_state.reflections)
if st.session_state.current_topic:
    st.info(f"Try to explain this from memory: {st.session_state.current_topic}")
    recall_answer = st.text_area("Write what you remember about this topic")
    # I used to have a radio button here, but inside a form it reset to "Again" on submit, so I switched to four buttons instead.
    st.write("How well did you recall it?")
    rating_cols = st.columns(4)
    # Each button saves on the exact click, so the rating I choose is the rating that gets stored.
    for rating_option, rating_col in zip(["Again", "Hard", "Good", "Easy"], rating_cols):
        if rating_col.button(rating_option, key=f"rate_{rating_option}"):
            if recall_answer.strip():
                st.session_state.recalls.append({
                    "topic": st.session_state.current_topic,
                    "answer": recall_answer.strip(),
                    "rating": rating_option,
                    "date": time.strftime("%d %b %Y, %I:%M %p")
                })
                # I save the whole recall list to its own file each time, so no answer is lost.
                with open(RECALL_FILE, "w", encoding="utf-8") as f:
                    json.dump(st.session_state.recalls, f)
                st.success(f"Saved your recall answer as {rating_option}.")

# Past recall answers: I want to see every answer I saved, so I can re-read it, fix a typo, or remove one I no longer need.
st.write("Past recall answers")
if not st.session_state.recalls:
    st.write("No recall answers saved yet.")
else:
    for i, entry in enumerate(st.session_state.recalls):
        st.write(f"**{entry['topic']}** — {entry['rating']} ({entry['date']})")

        # I only open one edit box at a time, so the page doesn't turn into a pile of open text boxes.
        if st.session_state.editing_index == i:
            new_answer = st.text_area(
                "Edit your answer", value=entry["answer"], key=f"edit_box_{i}"
            )
            save_col, cancel_col = st.columns(2)
            if save_col.button("Save changes", key=f"save_{i}"):
                if new_answer.strip():
                    st.session_state.recalls[i]["answer"] = new_answer.strip()
                    # I save the whole list again after an edit, so the file always matches what I see on screen.
                    with open(RECALL_FILE, "w", encoding="utf-8") as f:
                        json.dump(st.session_state.recalls, f)
                    st.session_state.editing_index = None
                    st.rerun()
            if cancel_col.button("Cancel", key=f"cancel_{i}"):
                st.session_state.editing_index = None
                st.rerun()
        else:
            st.write(entry["answer"])
            edit_col, delete_col = st.columns(2)
            if edit_col.button("Edit", key=f"edit_{i}"):
                st.session_state.editing_index = i
                st.rerun()
            # Delete removes just this one answer, then I save the shorter list back to the file.
            if delete_col.button("Delete", key=f"delete_{i}"):
                st.session_state.recalls.pop(i)
                with open(RECALL_FILE, "w", encoding="utf-8") as f:
                    json.dump(st.session_state.recalls, f)
                st.session_state.editing_index = None
                st.rerun()

        st.divider()

# Weakest topics: I use my saved ratings to see which topics I keep forgetting.
st.write("Weakest topics")
if st.session_state.recalls:
    # I count how many times each topic got each rating.
    weak_counts = {}
    for entry in st.session_state.recalls:
        topic = entry["topic"]
        rating = entry.get("rating", "not rated")
        if topic not in weak_counts:
            weak_counts[topic] = {"Again": 0, "Hard": 0, "Good": 0, "Easy": 0}
        if rating in weak_counts[topic]:
            weak_counts[topic][rating] += 1

    # "Again" means I forgot it completely, so it counts double. "Hard" counts once.
    def weakness(score):
        return score["Again"] * 2 + score["Hard"]

    ranked = sorted(weak_counts.items(), key=lambda item: weakness(item[1]), reverse=True)
    shown = 0
    for topic, score in ranked:
        if weakness(score) > 0:
            st.write(f"- {topic} — Again: {score['Again']}, Hard: {score['Hard']}")
            shown += 1
    if shown == 0:
        st.write("No weak topics yet. Your ratings are all Good or Easy so far.")
else:
    st.write("Rate a few recall answers first, and your weakest topics will show up here.")

st.write("What to review today")

review_gaps = {"Again": 1, "Hard": 2, "Good": 4, "Easy": 7}
latest_by_topic = {}

# I use the latest dated, rated answer for each topic.
for entry in st.session_state.recalls:
    rating = entry.get("rating")
    if rating not in review_gaps:
        continue

    try:
        answered_at = datetime.strptime(entry["date"], "%d %b %Y, %I:%M %p")
    except (KeyError, TypeError, ValueError):
        continue

    topic = entry["topic"]
    # If two answers were saved in the same minute, I use the later entry.
    if topic not in latest_by_topic or answered_at >= latest_by_topic[topic][0]:
        latest_by_topic[topic] = (answered_at, rating)

today = datetime.now().date()
due = []

for topic, (answered_at, rating) in latest_by_topic.items():
    review_date = answered_at.date() + timedelta(days=review_gaps[rating])
    if review_date <= today:
        due.append((review_date, topic, rating))

if not latest_by_topic:
    st.write("Rate a recall answer to start your review schedule.")
elif not due:
    st.write("Nothing due today.")
else:
    for review_date, topic, rating in sorted(due):
        st.write(f"- {topic} — last rated {rating}, due {review_date:%d %b %Y}")