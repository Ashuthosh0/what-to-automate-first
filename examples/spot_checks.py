"""Estimate where a team's week goes by checking at random moments.

Run it:  python spot_checks.py          a day's random times, then results for sample answers
         python spot_checks.py test     checks the arithmetic

Needs nothing beyond Python itself. At each time, note what people are doing,
then tally the notes. The result describes the split of hours. It says nothing
about any person's speed.
"""
import math
import random
import sys
from collections import Counter


def plausible_share(seen, total, z=1.96):
    """Wilson interval: 95% limits for a proportion, dependable even with low counts."""
    p = seen / total
    scale = 1 + z * z / total
    middle = (p + z * z / (2 * total)) / scale
    spread = z * math.sqrt(p * (1 - p) / total + z * z / (4 * total * total)) / scale
    return max(0.0, middle - spread), min(1.0, middle + spread)


def random_times(count=6, opens=9 * 60, closes=17 * 60, spacing=20, rng=random):
    """Pick `count` moments between opening and closing, never closer than `spacing` minutes."""
    slack = closes - opens - spacing * (count - 1)
    offsets = sorted(rng.randrange(slack) for _ in range(count))
    moments = [opens + offset + spacing * i for i, offset in enumerate(offsets)]
    return [f"{m // 60:02d}:{m % 60:02d}" for m in moments]


def print_week(answers, team_hours):
    total = len(answers)
    print(f"Team of {team_hours} hours a week, checked {total} times")
    print(f"{'Doing what':<22}{'Count':>6}{'Part':>7}{'Weekly hours (plausible range)':>33}")
    for activity, seen in Counter(answers).most_common():
        low, high = (limit * team_hours for limit in plausible_share(seen, total))
        hours = f"{seen / total * team_hours:.0f}  ({low:.0f} to {high:.0f})"
        print(f"{activity:<22}{seen:>6}{seen / total:>7.0%}{hours:>33}")


def self_test():
    assert [round(limit, 3) for limit in plausible_share(50, 100)] == [0.404, 0.596]
    assert plausible_share(0, 20)[0] == 0 and plausible_share(20, 20)[1] == 1
    for seed in range(200):
        clock = [int(t[:2]) * 60 + int(t[3:]) for t in random_times(rng=random.Random(seed))]
        assert clock[0] >= 540 and clock[-1] < 1020
        assert all(later - earlier >= 20 for earlier, later in zip(clock, clock[1:]))
    print("Spot check tests: all passed.")


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        self_test()
    else:
        print("Check the team today at:", ", ".join(random_times(rng=random.Random(4))), "\n")
        invented = {"serving customers": 118, "re-entering data": 46, "in meetings": 34,
                    "chasing sign-offs": 22, "writing reports": 14, "something else": 6}
        print_week(list(Counter(invented).elements()), team_hours=200)
