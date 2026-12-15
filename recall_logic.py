from datetime import datetime, timedelta

REVIEW_GAPS = {"Again": 1, "Hard": 2, "Good": 4, "Easy": 7}


def count_ratings(recalls):
    counts = {}
    for entry in recalls:
        topic = entry["topic"]
        rating = entry.get("rating", "not rated")
        if topic not in counts:
            counts[topic] = {"Again": 0, "Hard": 0, "Good": 0, "Easy": 0}
        if rating in counts[topic]:
            counts[topic][rating] += 1
    return counts


def weakness(score):
    return score["Again"] * 2 + score["Hard"]


def weakest_topics(recalls):
    counts = count_ratings(recalls)
    ranked = sorted(counts.items(), key=lambda item: weakness(item[1]), reverse=True)
    return [(topic, score) for topic, score in ranked if weakness(score) > 0]


def latest_ratings(recalls):
    latest = {}
    for entry in recalls:
        rating = entry.get("rating")
        if rating not in REVIEW_GAPS:
            continue
        try:
            answered_at = datetime.strptime(entry["date"], "%d %b %Y, %I:%M %p")
        except (KeyError, TypeError, ValueError):
            continue
        topic = entry["topic"]
        if topic not in latest or answered_at >= latest[topic][0]:
            latest[topic] = (answered_at, rating)
    return latest


def due_topics(recalls, today):
    due = []
    for topic, (answered_at, rating) in latest_ratings(recalls).items():
        review_date = answered_at.date() + timedelta(days=REVIEW_GAPS[rating])
        if review_date <= today:
            due.append((review_date, topic, rating))
    return sorted(due)
def strengths(recalls):
    counts = count_ratings(recalls)
    ranked = sorted(
        counts.items(),
        key=lambda item: -(item[1]["Good"] + item[1]["Easy"])
    )
    return [
        (topic, score) for topic, score in ranked
        if score["Good"] + score["Easy"] > 0
    ]    