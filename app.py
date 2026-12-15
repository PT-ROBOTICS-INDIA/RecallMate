import json
import random
import time
import streamlit as st
from datetime import datetime, timedelta
from recall_logic import weakest_topics, due_topics, strengths

st.title("RecallMate")
st.write("Study Focus & Recall Coach")

# I save reflections in a real file so they survive a refresh or a restart, not just the session.
DATA_FILE = "reflections.json"
# I keep tags in a separate small file, so my main reflections file stays exactly as it was.
TAGS_FILE = "tags.json"
# I keep recall answers in their own file so they don't get mixed up with my study reflections.
RECALL_FILE = "recall_answers.json"
# I keep a small count of finished sessions in its own file, so it survives a restart.
STATS_FILE = "stats.json"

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

# If the tags file is missing or broken, I start with an empty dictionary instead of crashing.
def load_tags():
    try:
        with open(TAGS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}

# I write the whole tag list back each time, the same way I do for reflections.
def save_tags(tags):
    with open(TAGS_FILE, "w", encoding="utf-8") as f:
        json.dump(tags, f, indent=2)

def load_stats():
    try:
        with open(STATS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return {"sessions_completed": 0}

def save_stats(stats):
    with open(STATS_FILE, "w", encoding="utf-8") as f:
        json.dump(stats, f, indent=2)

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
# I load my tags once on first load, so a refresh does not lose them.
if "tags" not in st.session_state:
    st.session_state.tags = load_tags()
# I load my session count once, so the number does not reset on every click.
if "stats" not in st.session_state:
    st.session_state.stats = load_stats()
# I keep track of which answer I'm editing, so the app remembers it even after a rerun.
if "editing_index" not in st.session_state:
    st.session_state.editing_index = None
# I keep track of which answer is waiting for a delete confirmation.
if "confirm_delete" not in st.session_state:
    st.session_state.confirm_delete = None
# I use one fixed key for the answer box, and a flag that tells the app to empty it.
# Streamlit only lets me change a box's value before the box is drawn, so I clear it at the top of the page.
if "clear_recall_box" not in st.session_state:
    st.session_state.clear_recall_box = False
# I keep the save message here, so it still shows after the page reruns to empty the box.
if "recall_saved_msg" not in st.session_state:
    st.session_state.recall_saved_msg = None
if "recall_answer_box" not in st.session_state:
    st.session_state.recall_answer_box = ""

# If a save or a new topic asked for a clean box, empty it now, before the box is drawn.
if st.session_state.clear_recall_box:
    st.session_state.recall_answer_box = ""
    st.session_state.clear_recall_box = False

# Start and Stop felt equal to me, so I put them side by side instead of stacked.
col1, col2 = st.columns(2)

if col1.button("Start focus session"):
    # I store the exact moment the session should end, not the seconds left, because a fixed end time survives refreshes.
    st.session_state.end_time = time.time() + 25 * 60  # 25 minutes in seconds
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
        # I count the session as soon as the timer runs out, not when I save a note.
        st.session_state.stats["sessions_completed"] += 1
        save_stats(st.session_state.stats)

# The reflection box lives outside the countdown so it shows reliably once a session is done.
if st.session_state.completed:
    st.success("Session complete. Take a short break.")
    note = st.text_area("What did you study in this session?")
    # A tag is optional, because I do not always want to group a session.
    tag = st.text_input("Subject or tag (optional)", placeholder="e.g. Biology")
    if st.button("Save reflection"):
        if note.strip():
            st.session_state.reflections.append(note.strip())
            # I only save a tag when I actually typed one, so blank tags do not pile up.
            if tag.strip():
                st.session_state.tags[note.strip()] = tag.strip()
                save_tags(st.session_state.tags)
            # I write the whole list back to the file each time, so the newest note is kept on disk.
            with open(DATA_FILE, "w", encoding="utf-8") as f:
                json.dump(st.session_state.reflections, f)
            st.session_state.completed = False
            st.rerun()

# I can see everything I have written so far, so I can go back and test myself later.
st.write("Past reflections")
if not st.session_state.reflections:
    st.write("No reflections saved yet. Finish a focus session and save what you studied.")
else:
    reflection_search = st.text_input("Search reflections", placeholder="Type a word,then press Enter")
    st.caption("Type a word and press Enter to filter reflections. Leave blank to show all.")
    matches = [
        r for r in st.session_state.reflections
        if reflection_search.lower() in r.lower()
    ]
    if not matches:
        st.write("No reflections match your search.")
    else:
        for item in matches:
            st.write(f"- {item}")

# Recall practice picks one saved topic and asks me to explain it from memory.
st.write("Recall practice")
if st.button("Give me something to recall"):
    if st.session_state.reflections:
        st.session_state.current_topic = random.choice(st.session_state.reflections)
        # A new topic means a new answer, so I ask for a clean box and drop the old message.
        st.session_state.clear_recall_box = True
        st.session_state.recall_saved_msg = None
        st.rerun()
    else:
        st.write("Save a reflection first, so there is something to recall.")
if st.session_state.current_topic:
    st.info(f"Try to explain this from memory: {st.session_state.current_topic}")
    # A short message from the last save, shown here because the page reruns to empty the box.
    if st.session_state.recall_saved_msg:
        st.success(st.session_state.recall_saved_msg)
        st.session_state.recall_saved_msg = None
    # The box is emptied at the top of the page, so I only read it here.
    recall_answer = st.text_area(
        "Write what you remember about this topic",
        key="recall_answer_box",
    )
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
                # I ask for a clean box and keep the message for after the rerun.
                st.session_state.clear_recall_box = True
                st.session_state.recall_saved_msg = f"Saved your recall answer as {rating_option}."
                st.rerun()
            else:
                st.warning("Write something first, then pick a rating.")

# Past recall answers: I want to see every answer I saved, so I can re-read it, fix a typo, or remove one I no longer need.
st.write("Past recall answers")
if not st.session_state.recalls:
    st.write("No recall answers saved yet.")
else:
    for i, entry in enumerate(st.session_state.recalls):
        # Older answers may have been saved before ratings or dates existed, so I show a fallback instead of crashing.
        rating = entry.get("rating", "not rated")
        date = entry.get("date", "earlier")
        st.write(f"**{entry['topic']}** — {rating} ({date})")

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
            # Delete asks first, because a wrong click cannot be undone.
            if delete_col.button("Delete", key=f"delete_{i}"):
                st.session_state.confirm_delete = i
                st.rerun()

        # The confirmation sits outside the edit block, so it shows no matter which answer it belongs to.
        if st.session_state.confirm_delete == i:
            st.warning("Are you sure you want to delete this answer? This cannot be undone.")
            yes_col, no_col = st.columns(2)
            if yes_col.button("Yes, delete", key=f"yes_{i}"):
                st.session_state.recalls.pop(i)
                with open(RECALL_FILE, "w", encoding="utf-8") as f:
                    json.dump(st.session_state.recalls, f)
                st.session_state.editing_index = None
                st.session_state.confirm_delete = None
                st.rerun()
            if no_col.button("Cancel", key=f"no_{i}"):
                st.session_state.confirm_delete = None
                st.rerun()

# A small count, so I can see how much I have saved at a glance.
st.write(
    f"You have {len(st.session_state.reflections)} reflections, "
    f"{len(st.session_state.recalls)} recall answers, "
    f"and {st.session_state.stats['sessions_completed']} completed focus sessions."
)

st.write("What to review today")
due = due_topics(st.session_state.recalls, datetime.now().date())
if not due:
    st.write("Nothing is due today. Enjoy the break.")
else:
    for review_date, topic, rating in due:
        st.write(f"- **{topic}** — last rated {rating}, due {review_date.strftime('%d %b %Y')}")

st.write("Weakest topics")
weak = weakest_topics(st.session_state.recalls)
if not weak:
    st.write("Rate a few answers Again or Hard and they will show up here.")
else:
    for topic, score in weak[:5]:
        st.write(f"- **{topic}** — Again: {score['Again']}, Hard: {score['Hard']}")

st.write("Strengths")
strong = strengths(st.session_state.recalls)
if not strong:
    st.write("Rate a few answers Good or Easy to see your strengths.")
else:
    for topic, score in strong[:5]:
        st.write(f"- **{topic}** — Good: {score['Good']}, Easy: {score['Easy']}")

# I want to see my reflections grouped by subject, not just in one long list.
st.write("Subjects")
if not st.session_state.tags:
    st.write("No subjects tagged yet. Add one when you save a reflection.")
else:
    by_subject = {}
    for note_text, subject in st.session_state.tags.items():
        by_subject.setdefault(subject, []).append(note_text)
    # Sorted, so the subjects appear in the same order every time I open the app.
    for subject, notes in sorted(by_subject.items()):
        st.write(f"**{subject}** ({len(notes)})")
        for note_text in notes:
            st.write(f"- {note_text}")

# A small chart, so I can see at a glance how my ratings are spread.
st.write("My ratings at a glance")
if not st.session_state.recalls:
    st.write("Rate a few answers and a chart of your ratings will appear here.")
else:
    # I count every rating I have ever given, across all topics.
    rating_counts = {"Again": 0, "Hard": 0, "Good": 0, "Easy": 0}
    for entry in st.session_state.recalls:
        rating = entry.get("rating")
        if rating in rating_counts:
            rating_counts[rating] += 1
    st.bar_chart(rating_counts)

# I don't want my notes trapped inside the app, so I let myself download everything as one file.
st.write("Export my data")
if not st.session_state.reflections and not st.session_state.recalls:
    st.write("Nothing to export yet. Save a reflection or a recall answer first.")
else:
    # I keep everything in one dictionary, so one download holds all three parts.
    export_data = {
        "reflections": st.session_state.reflections,
        "recall_answers": st.session_state.recalls,
        "tags": st.session_state.tags,
    }
    export_text = json.dumps(export_data, indent=2, ensure_ascii=False)
    # The date in the file name means two exports never overwrite each other.
    st.download_button(
        "Download my data as JSON",
        data=export_text,
        file_name=f"recallmate_backup_{time.strftime('%Y-%m-%d')}.json",
        mime="application/json",
    )