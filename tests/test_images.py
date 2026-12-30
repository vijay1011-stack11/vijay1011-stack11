"""Checks that every image is valid, self-contained and still when motion is turned off."""
import re
import sys
import unittest
import xml.dom.minidom
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import board
import build
import cards
import desk
import github_data

DATA = {
    "commits": 12, "pull_requests": 3,
    "latest": ["Fix <b> & \"quotes\" in a subject that is too long for the monitor", "Second"],
    "days": {"2026-12-28": 4, "2026-12-29": 0, "2026-12-30": 9, "2026-12-31": 1},
}


class Images(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.images = build.images(DATA)

    def test_every_image_has_a_dark_and_a_light_version(self):
        names = {file.rsplit("-", 1)[0] for file in self.images}
        self.assertEqual(names, {"name", "desk", "stats", "board", "card-edge", "card-pharmdaily"})
        self.assertEqual(len(self.images), 2 * len(names))

    def test_valid_and_self_contained(self):
        for file, svg in self.images.items():
            with self.subTest(file):
                root = xml.dom.minidom.parseString(svg).documentElement
                self.assertTrue(root.getAttribute("aria-label"))
                self.assertNotIn("<script", svg)
                self.assertEqual(re.findall(r"url\((?!#|data:)", svg), [])

    def test_reduced_motion_stops_everything(self):
        for file, svg in self.images.items():
            with self.subTest(file):
                self.assertIn("prefers-reduced-motion:reduce", svg)
                self.assertIsNone(re.search("<(animate|set)", svg), "only CSS animation can be switched off")

    def test_readme_uses_only_images_that_exist(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        for file in re.findall(r"assets/([\w-]+\.svg)", readme):
            self.assertIn(file, self.images)


class Numbers(unittest.TestCase):
    def test_best_streak_needs_consecutive_days(self):
        self.assertEqual(cards.best_streak(DATA["days"]), 2)
        self.assertEqual(cards.best_streak({"2026-12-31": 1, "2027-01-01": 1, "2027-01-02": 1}), 3)
        self.assertEqual(cards.best_streak({"2026-12-31": 0}), 0)

    def test_long_subjects_are_cut_to_fit_the_monitor(self):
        self.assertEqual(desk.shorten("Short"), "Short")
        self.assertLessEqual(len(desk.shorten("x" * 80)), desk.MAX_CHARS + 1)

    def test_busiest_days_are_coral_and_empty_days_blank(self):
        self.assertEqual(board.day_colour(0, 10), board.EMPTY)
        self.assertEqual(board.day_colour(9, 10), board.BEST)
        self.assertIn(board.day_colour(1, 10), board.BLUES)

    def test_parse_skips_merges_and_sorts_newest_first(self):
        def commit(subject, date, parents=1):
            return {"messageHeadline": subject, "committedDate": date, "parents": {"totalCount": parents}}

        user = {"contributionsCollection": {
            "totalCommitContributions": 5, "totalPullRequestContributions": 1,
            "contributionCalendar": {"weeks": [{"contributionDays": [{"date": "2026-12-31", "contributionCount": 5}]}]}}}
        repos = [{"defaultBranchRef": None},
                 {"defaultBranchRef": {"target": {"history": {"nodes": [
                     commit("Old", "2026-12-01T00:00:00Z"), commit("Merge", "2026-12-31T00:00:00Z", 2)]}}}},
                 {"defaultBranchRef": {"target": {"history": {"nodes": [commit("New", "2026-12-30T00:00:00Z")]}}}}]
        data = github_data.parse(user, repos)
        self.assertEqual(data["latest"], ["New", "Old"])
        self.assertEqual(data["days"], {"2026-12-31": 5})


if __name__ == "__main__":
    unittest.main()
