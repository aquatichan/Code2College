# New Year's Resolution Tracker
#
# I fused all three files into classes because 
# I wanted to put this file on my monorepo with 
# all of my 25-26 and 26-27 Code2College projects.

import re
from datetime import date, timedelta


class Tracker:
    @staticmethod
    def to_date(text):
        return date.fromisoformat(text)

    @staticmethod
    def days_for(checkins, resolution, today=None):
        days = {Tracker.to_date(d) for d, r in checkins if r == resolution}
        if today is not None:
            days = {d for d in days if d <= Tracker.to_date(today)}
        return days

    # -------- Level 1 --------
    @staticmethod
    def days_done(checkins, resolution):
        return len(Tracker.days_for(checkins, resolution))
    
    # -------- Level 2 --------
    @staticmethod
    def daily_streaks(checkins, resolution, today):
        days = Tracker.days_for(checkins, resolution, today)
        longest = run = 0
        previous = None
        for d in sorted(days):
            if previous is not None and d == previous + timedelta(days=1):
                run += 1
            else:
                run = 1
            longest = max(longest, run)
            previous = d

        # no check in today yet: count back from yesterday instead
        day = Tracker.to_date(today)
        if day not in days:
            day -= timedelta(days=1)
        current = 0
        while day in days:
            current += 1
            day -= timedelta(days=1)
        return (longest, current)

    # -------- Level 3 --------
    @staticmethod
    def freeze_streaks(checkins, resolution, today):
        days = Tracker.days_for(checkins, resolution, today)
        if not days:
            return (0, 0)
        end = Tracker.to_date(today)
        day = min(days)
        frozen_months = set()
        run = longest = 0
        while day <= end:
            if day in days:
                run += 1
                longest = max(longest, run)
            elif day != end:  # today isn't over, so it can't be missed
                month = (day.year, day.month)
                if month not in frozen_months:
                    frozen_months.add(month)
                else:
                    run = 0
            day += timedelta(days=1)
        return (longest, run)
    
    # -------- Level 4 --------
    @staticmethod
    def weekly_streaks(checkins, resolution, per_week, today):
        days = Tracker.days_for(checkins, resolution, today)
        if not days:
            return (0, 0)
        counts = {}
        for d in days:
            monday = d - timedelta(days=d.weekday())
            counts[monday] = counts.get(monday, 0) + 1

        end = Tracker.to_date(today)
        this_week = end - timedelta(days=end.weekday())
        week = min(counts)
        run = longest = 0
        while week <= this_week:
            if counts.get(week, 0) >= per_week:
                run += 1
                longest = max(longest, run)
            elif week != this_week:  # this week isn't over, so it can't break
                run = 0
            week += timedelta(days=7)
        return (longest, run)

    # -------- Level 5 --------
    @staticmethod
    def parse_date(text):
        iso = re.fullmatch(r"(\d{4})-(\d{2})-(\d{2})", text)
        us = re.fullmatch(r"(\d{1,2})/(\d{1,2})/(\d{4})", text)
        try:
            if iso:
                y, m, d = map(int, iso.groups())
            elif us:
                m, d, y = map(int, us.groups())
            else:
                return None
            return date(y, m, d).isoformat()
        except ValueError:  # a date that doesn't exist
            return None

    @staticmethod
    def clean_log(lines, goals, today):
        kept = []  # (date, resolution) in the order typed
        bad_lines = []
        for number, line in enumerate(lines, start=1):
            parts = line.split(",")
            if len(parts) != 2:
                bad_lines.append(number)
                continue
            first = parts[0].strip().lower()
            resolution = parts[1].strip().lower()
            if resolution not in goals:
                bad_lines.append(number)
            elif first == "undo":
                for i in range(len(kept) - 1, -1, -1):
                    if kept[i][1] == resolution:
                        del kept[i]
                        break
                else:
                    bad_lines.append(number)
            else:
                iso = Tracker.parse_date(first)
                if iso is None or iso > today:
                    bad_lines.append(number)
                else:
                    kept.append((iso, resolution))
        return kept, bad_lines

    @staticmethod
    def report(lines, goals, today):
        checkins, _ = Tracker.clean_log(lines, goals, today)
        rows = []
        for name, goal in goals.items():
            if goal == "daily":
                longest, current = Tracker.freeze_streaks(checkins, name, today)
                unit = "days"
            else:
                longest, current = Tracker.weekly_streaks(checkins, name, goal, today)
                unit = "weeks"
            rows.append((name, Tracker.days_done(checkins, name), longest, current, unit))
        rows.sort(key=lambda row: (-row[1], row[0]))
        return rows


# so check.py can still call these as plain functions
days_done = Tracker.days_done
daily_streaks = Tracker.daily_streaks
freeze_streaks = Tracker.freeze_streaks
weekly_streaks = Tracker.weekly_streaks
clean_log = Tracker.clean_log
report = Tracker.report

class TestData:
    @staticmethod
    def load_data():
        today = "2027-01-21"
        checkins = [
            ("2027-01-01", "read"), ("2027-01-02", "read"), ("2027-01-03", "read"),
            ("2027-01-05", "read"), ("2027-01-06", "read"), ("2027-01-07", "read"),
            ("2027-01-08", "read"), ("2027-01-08", "read"), ("2027-01-10", "read"),
            ("2027-01-11", "read"),
            ("2027-01-01", "gym"), ("2027-01-04", "gym"), ("2027-01-06", "gym"),
            ("2027-01-08", "gym"), ("2027-01-11", "gym"), ("2027-01-13", "gym"),
            ("2027-01-15", "gym"), ("2027-01-19", "gym"), ("2027-01-20", "gym"),
            ("2027-01-21", "gym"),
            ("2027-01-02", "code"), ("2027-01-03", "code"), ("2027-01-04", "code"),
        ]
        goals = {"read": "daily", "gym": 3, "code": "daily"}
        raw_log = [
            "2027-01-12, Read", "1/13/2027, read", "2027-01-14,  READ ", "2027-01-16, read",
            "undo, read", "2027-01-32, read", "1/18/2027, Gym", "2027-01-19, gym",
            "2027-02-20, gym", "gym", "1/20/2027, gym", "2027-01-20, swim", "undo, code",
            "2027-01-21, code", "", "2027-01-21, read",
        ]
        return today, checkins, goals, raw_log


    @staticmethod
    def load_more_data():
        checkins = [
            ("2026-12-29", "walk"), ("2026-12-30", "walk"), ("2027-01-01", "walk"),
            ("2027-01-02", "walk"), ("2027-01-04", "walk"), ("2027-01-05", "walk"),
            ("2027-01-06", "walk"),
            ("2026-12-22", "swim"), ("2026-12-24", "swim"), ("2026-12-29", "swim"),
            ("2027-01-01", "swim"), ("2027-01-06", "swim"),
            ("2027-01-02", "yoga"), ("2026-12-31", "yoga"), ("2027-01-01", "yoga"),
            ("2026-12-30", "yoga"),
            ("2026-12-01", "stretch"), ("2027-01-05", "stretch"), ("2027-01-07", "stretch"),
            ("2027-01-04", "floss"), ("2027-01-05", "floss"),
            ("2027-01-03", "chess"), ("2027-01-04", "chess"),
            ("2026-12-07", "hike"), ("2026-12-09", "hike"), ("2026-12-28", "hike"),
            ("2026-12-30", "hike"),
        ]
        log = [
            "2027-01-05, yoga", "2027-01-06, yoga", "2027-01-08, yoga", "1/5/2027, walk",
            "1/6/2027, walk", "1/7/2027, walk", "1/3/2027, walk", "  UNDO ,  Walk",
            "2027-01-09, yoga", "1/4/2027, art", "1/6/2027, art", "2027-01-05, yoga",
            "2027-01-07, yoga,", "1/7/27, yoga",
        ]
        goals = {"yoga": "daily", "walk": "daily", "art": 2, "read": "daily"}
        return checkins, log, goals


class Checker:
    @staticmethod
    def run():
        today, checkins, goals, raw_log = TestData.load_data()
        more, more_log, more_goals = TestData.load_more_data()
        d = "2027-01-07"

        levels = {
            1: [
                (Tracker.days_done(checkins, "read"), 9), (Tracker.days_done(checkins, "gym"), 10),
                (Tracker.days_done(checkins, "code"), 3), (Tracker.days_done(checkins, "nap"), 0),
                (Tracker.days_done(more, "walk"), 7), (Tracker.days_done(more, "yoga"), 4),
                (Tracker.days_done(more, "stretch"), 3), (Tracker.days_done(more, "floss"), 2),
            ],
            2: [
                (Tracker.daily_streaks(checkins, "read", today), (4, 0)),
                (Tracker.daily_streaks(checkins, "gym", today), (3, 3)),
                (Tracker.daily_streaks(checkins, "code", today), (3, 0)),
                (Tracker.daily_streaks(checkins, "nap", today), (0, 0)),
                (Tracker.daily_streaks(more, "walk", d), (3, 3)),
                (Tracker.daily_streaks(more, "yoga", d), (4, 0)),
                (Tracker.daily_streaks(more, "stretch", d), (1, 1)),
                (Tracker.daily_streaks(more, "floss", d), (2, 0)),
            ],
            3: [
                (Tracker.freeze_streaks(checkins, "read", today), (7, 0)),
                (Tracker.freeze_streaks(checkins, "gym", today), (3, 3)),
                (Tracker.freeze_streaks(checkins, "code", today), (3, 0)),
                (Tracker.freeze_streaks(checkins, "nap", today), (0, 0)),
                (Tracker.freeze_streaks(more, "walk", d), (7, 7)),
                (Tracker.freeze_streaks(more, "yoga", d), (4, 0)),
                (Tracker.freeze_streaks(more, "stretch", d), (1, 1)),
                (Tracker.freeze_streaks(more, "floss", d), (2, 2)),
            ],
            4: [
                (Tracker.weekly_streaks(checkins, "gym", 3, today), (3, 3)),
                (Tracker.weekly_streaks(checkins, "gym", 2, "2027-01-20"), (3, 3)),
                (Tracker.weekly_streaks(checkins, "read", 5, today), (1, 0)),
                (Tracker.weekly_streaks(more, "swim", 2, d), (2, 2)),
                (Tracker.weekly_streaks(more, "chess", 2, d), (0, 0)),
                (Tracker.weekly_streaks(more, "hike", 2, d), (1, 1)),
                (Tracker.weekly_streaks(checkins, "nap", 1, today), (0, 0)),
            ],
            5: [
                (Tracker.clean_log(raw_log, goals, today),
                 ([("2027-01-12", "read"), ("2027-01-13", "read"), ("2027-01-14", "read"),
                   ("2027-01-18", "gym"), ("2027-01-19", "gym"), ("2027-01-20", "gym"),
                   ("2027-01-21", "code"), ("2027-01-21", "read")], [6, 9, 10, 12, 13, 15])),
                (Tracker.report(raw_log, goals, today),
                 [("read", 4, 3, 1, "days"), ("gym", 3, 1, 1, "weeks"), ("code", 1, 1, 1, "days")]),
                (Tracker.clean_log(more_log, more_goals, "2027-01-08"),
                 ([("2027-01-05", "yoga"), ("2027-01-06", "yoga"), ("2027-01-08", "yoga"),
                   ("2027-01-05", "walk"), ("2027-01-06", "walk"), ("2027-01-07", "walk"),
                   ("2027-01-04", "art"), ("2027-01-06", "art"), ("2027-01-05", "yoga")],
                  [9, 13, 14])),
                (Tracker.report(more_log, more_goals, "2027-01-08"),
                 [("walk", 3, 3, 3, "days"), ("yoga", 3, 3, 3, "days"),
                  ("art", 2, 1, 1, "weeks"), ("read", 0, 0, 0, "days")]),
            ],
        }

        finished = 0
        for level, cases in levels.items():
            failed = [(got, want) for got, want in cases if got != want]
            if failed:
                print(f"Level {level}: not yet")
                print(f"      got {failed[0][0]!r}\n      expected {failed[0][1]!r}")
            else:
                print(f"Level {level}: works")
                if finished == level - 1:
                    finished = level
        print(f"\nYou've finished Level {finished} of 5.")


if __name__ == "__main__":
    Checker.run()