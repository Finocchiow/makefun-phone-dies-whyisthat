"""Phone Dies at 1%: One-Line Joke Contest.

JejakKelam's locked final after two peer reviews: the spare key
under the mat makes the rescue logical, and the explicit
'walk home' betrayal is the punchline voters catch instantly.
"""

import os

LINE = (
    "At 1%, I texted my sister 'B3, row 7, spare key under the mat' "
    "instead of 'love you' — she rescued the car, then texted "
    "'walk home.'"
)


def check(text):
    assert "\n" not in text
    assert 1 <= len(text) <= 140
    assert text.endswith("'walk home.'")
    assert "spare key under the mat" in text
    return text


def main():
    line = check(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    folder = "/output" if os.path.isdir("/output") else os.path.join(here, "output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
