"""Write one cron-job excuse, capped at 140 characters."""

import os

LINE = (
    "Sorry, '* * * * *' looked like a five-star review — "
    "so I did 1,440 encores a day instead of one show a month."
)

assert 1 <= len(LINE) <= 140
assert "\n" not in LINE


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
