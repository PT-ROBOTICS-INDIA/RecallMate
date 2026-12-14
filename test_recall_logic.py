import unittest
from datetime import date, datetime

from recall_logic import weakest_topics, due_topics


def answer(topic, rating, when):
    return {
        "topic": topic,
        "answer": "test answer",
        "rating": rating,
        "date": when.strftime("%d %b %Y, %I:%M %p"),
    }


class TestReviewSchedule(unittest.TestCase):
    def test_again_is_due_after_one_day(self):
        recalls = [answer("Loops", "Again", datetime(2026, 12, 13, 10, 0))]
        due = due_topics(recalls, date(2026, 12, 14))
        self.assertEqual(len(due), 1)
        self.assertEqual(due[0][1], "Loops")
        self.assertEqual(due[0][0], date(2026, 12, 14))

    def test_again_is_not_due_on_the_same_day(self):
        recalls = [answer("Loops", "Again", datetime(2026, 12, 14, 9, 0))]
        due = due_topics(recalls, date(2026, 12, 14))
        self.assertEqual(due, [])

    def test_easy_waits_seven_days(self):
        recalls = [answer("Loops", "Easy", datetime(2026, 12, 13, 10, 0))]
        self.assertEqual(due_topics(recalls, date(2026, 12, 19)), [])
        self.assertEqual(len(due_topics(recalls, date(2026, 12, 20))), 1)

    def test_only_the_latest_rating_decides(self):
        recalls = [
            answer("Loops", "Again", datetime(2026, 12, 10, 10, 0)),
            answer("Loops", "Easy", datetime(2026, 12, 13, 10, 0)),
        ]
        # Latest rating is Easy on 13 Dec, so it is due on 20 Dec, not 11 Dec.
        self.assertEqual(due_topics(recalls, date(2026, 12, 14)), [])

    def test_entry_without_date_is_skipped(self):
        recalls = [{"topic": "Loops", "answer": "x", "rating": "Again"}]
        self.assertEqual(due_topics(recalls, date(2026, 12, 14)), [])


class TestWeakestTopics(unittest.TestCase):
    def test_again_counts_double(self):
        recalls = [
            answer("Loops", "Again", datetime(2026, 12, 13, 10, 0)),
            answer("Recursion", "Hard", datetime(2026, 12, 13, 10, 0)),
        ]
        ranked = weakest_topics(recalls)
        self.assertEqual(ranked[0][0], "Loops")
        self.assertEqual(ranked[1][0], "Recursion")

    def test_good_and_easy_are_hidden(self):
        recalls = [
            answer("Loops", "Good", datetime(2026, 12, 13, 10, 0)),
            answer("Recursion", "Easy", datetime(2026, 12, 13, 10, 0)),
        ]
        self.assertEqual(weakest_topics(recalls), [])

    def test_counts_every_rating_not_just_the_latest(self):
        recalls = [
            answer("Loops", "Again", datetime(2026, 12, 10, 10, 0)),
            answer("Loops", "Again", datetime(2026, 12, 12, 10, 0)),
            answer("Loops", "Easy", datetime(2026, 12, 13, 10, 0)),
        ]
        ranked = weakest_topics(recalls)
        self.assertEqual(ranked[0][1]["Again"], 2)


if __name__ == "__main__":
    unittest.main()