# Ember Dog Review — a dog's one-line Yelp review of living with its
# human, for the make.fun bounty "Your Dog's One-Line Yelp Review of
# Living With You".
#
# The entry writes a single line to /output/entry.txt: the dog rates
# the household the way a diner rates a restaurant. Two stars: the
# human apologizes to the Roomba for bumping it, then steps over the
# dog like a rug with feelings — yet the dog renews anyway, because
# his hoodie pocket is home. One exact household detail, the dog's
# own reasoning, the rating and the verdict up front. The line is a
# fixed string in this file, so both grading runs write the same
# bytes. Python 3 standard library only, no network.
#
# The program creates /output if missing and writes only entry.txt
# inside it. It never removes or recreates the /output directory
# itself, since the grader's /output is a mount point.

import os

LINE = (
    "\u2605\u2605\u2606\u2606\u2606 He apologizes to the Roomba for "
    "bumping it, then steps over me like a rug with feelings. "
    "Docked for service; renewing anyway \u2014 his hoodie pocket "
    "is home."
)

# Sealed gate: UTF-8 text, 1-199 characters, not only whitespace,
# exactly one line.
assert 1 <= len(LINE) <= 199, len(LINE)
assert LINE.strip() == LINE
assert "\n" not in LINE and "\r" not in LINE


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(
        os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8"
    ) as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
