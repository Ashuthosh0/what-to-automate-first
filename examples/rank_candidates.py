"""Put the lines of a work list in order: what to automate now, later or never.

Run it:  python rank_candidates.py                 uses the sample work list
         python rank_candidates.py my-list.csv     uses your own
         python rank_candidates.py test            checks the arithmetic

Needs nothing beyond Python itself. Pick one currency and stay with it.

Each line first has to pass the gates on safety and readiness. Only then does
the money count, so no saving is large enough to excuse a failed gate.
"""
import csv
import sys
from pathlib import Path

SAMPLE_LIST = Path(__file__).resolve().parent.parent / "templates" / "work-list.csv"
NUMERIC_COLUMNS = ("times_per_month", "minutes_each_time", "cost_per_hour", "mistake_pct", "cost_per_mistake",
                   "hands_free_pct", "rule_clarity_1to5", "data_quality_1to5", "steadiness_1to5", "damage_1to5",
                   "setup_cost", "monthly_fees", "monthly_care_hours")

# Cautious version: only 60% of the expected gain, and setup at one and a half times the price.
CAUTIOUS_GAIN, CAUTIOUS_SETUP = 0.6, 1.5


def allowed_range(column):
    if column.endswith("1to5"):
        return 1, 5
    return 0, 100 if column.endswith("pct") else float("inf")


def read_work_list(path):
    items = []
    with open(path, encoding="utf-8-sig", newline="") as source:
        for line_no, record in enumerate(csv.DictReader(source), start=2):
            item = dict(record)
            for column in NUMERIC_COLUMNS:
                try:
                    item[column] = float(record[column])
                except (KeyError, TypeError, ValueError):
                    raise SystemExit(f"Cannot read line {line_no}: {column} holds {record.get(column)!r}, not a number")
                lowest, highest = allowed_range(column)
                if not lowest <= item[column] <= highest:
                    raise SystemExit(f"Cannot use line {line_no}: {column} is {item[column]:g}, outside its limits")
            items.append(item)
    return items


def finances(item, gain_factor=1.0, setup_factor=1.0):
    """Work out time freed, monthly net, year-one result and months to payback."""
    handled = item["times_per_month"] * item["hands_free_pct"] / 100 * gain_factor
    freed = handled * item["minutes_each_time"] / 60
    # Simplification: mistakes drop in proportion to the cases the system handles.
    mistakes = handled * item["mistake_pct"] / 100 * item["cost_per_mistake"]
    maintenance = item["monthly_fees"] + item["monthly_care_hours"] * item["cost_per_hour"]
    monthly_net = freed * item["cost_per_hour"] + mistakes - maintenance
    setup = item["setup_cost"] * setup_factor
    return {"freed": freed, "monthly_net": monthly_net, "year_one": monthly_net * 12 - setup,
            "payback": setup / monthly_net if monthly_net > 0 else None}


def cautious(item):
    return finances(item, CAUTIOUS_GAIN, CAUTIOUS_SETUP)


def failed_gate(item):
    """Name the next job if a gate fails. None means every gate was passed."""
    if item["damage_1to5"] >= 5:
        return "a human decides"
    if item["steadiness_1to5"] <= 2:
        return "let the process settle"
    if item["data_quality_1to5"] <= 2:
        return "repair the data"
    if item["rule_clarity_1to5"] <= 2:
        return "put the rules in writing"
    return None


def conclusion(item):
    obstacle = failed_gate(item)
    if obstacle:
        return obstacle
    months = cautious(item)["payback"]
    if months is None or months > 24:
        return "keep doing it by hand"
    return "start here" if months <= 6 else "schedule it"


def in_order(items):
    group = {"start here": 0, "schedule it": 1, "keep doing it by hand": 3}  # failed gates sit at 2
    return sorted(items, key=lambda item: (group.get(conclusion(item), 2), -cautious(item)["year_one"]))


def short_name(item):
    return item["work_item"].removeprefix("SAMPLE ")


def print_ranking(items):
    print(f"{'Work item':<32}{'Freed h':>8}{'Net':>8}{'Yr1 best':>10}{'Yr1 low':>9}{'Payback':>10}  Conclusion")
    for item in in_order(items):
        best, low = finances(item), cautious(item)
        months = "never" if low["payback"] is None else f"{low['payback']:.1f} mth"
        print(f"{short_name(item):<32}{best['freed']:>8.1f}{best['monthly_net']:>8,.0f}"
              f"{best['year_one']:>10,.0f}{low['year_one']:>9,.0f}{months:>10}  {conclusion(item)}")
    print("\n'Freed h' and 'Net' are monthly and optimistic. 'Yr1 low' and 'Payback' are cautious:")
    print("the gain is cut by 40% and setup costs 50% more.")
    unproven = [short_name(item) for item in items
                if any(word in item.get("evidence", "").lower() for word in ("guess", "conversation"))]
    if unproven:
        print("Nobody has timed these yet, so do not rely on them: " + ", ".join(unproven))


def self_test():
    easy = dict(work_item="demo", times_per_month=100, minutes_each_time=30, cost_per_hour=20, mistake_pct=0,
                cost_per_mistake=0, hands_free_pct=100, rule_clarity_1to5=5, data_quality_1to5=5,
                steadiness_1to5=5, damage_1to5=1, setup_cost=1000, monthly_fees=0, monthly_care_hours=0)
    result = finances(easy)
    assert (result["freed"], result["monthly_net"], result["year_one"], result["payback"]) == (50, 1000, 11000, 1)
    assert finances({**easy, "monthly_care_hours": 60})["payback"] is None
    for change, expected in (({}, "start here"), ({"damage_1to5": 5}, "a human decides"),
                             ({"steadiness_1to5": 1}, "let the process settle"),
                             ({"times_per_month": 1}, "keep doing it by hand")):
        assert conclusion({**easy, **change}) == expected
    samples = read_work_list(SAMPLE_LIST)
    assert len(samples) == 8 and len({conclusion(item) for item in samples}) >= 5
    print("Ranking checks: all passed.")


if __name__ == "__main__":
    choice = sys.argv[1] if len(sys.argv) > 1 else SAMPLE_LIST
    if choice == "test":
        self_test()
    else:
        print_ranking(read_work_list(choice))
