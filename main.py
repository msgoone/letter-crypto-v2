import os

LETTER = (
    "Hey. I heard. First: you are not the first person to turn $400 into a "
    "$37 lesson before lunch - I did it in 2021 and refreshed the chart 60 "
    "times like it owed me an apology.\n\n"
    "Here is the one thing worth keeping: a mistake only becomes tuition if "
    "you write down what it taught you before you trade again. Mine was "
    "simple - never risk rent money on a coin I could not explain to you "
    "over coffee.\n\n"
    "You are not behind. You are early, and now you are armed. Coffee is on "
    "me; bring the screenshot, we will laugh at both of ours."
)

assert 1 <= len(LETTER) <= 700, len(LETTER)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LETTER)
