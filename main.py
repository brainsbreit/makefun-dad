import os

LINE = "Why is your Uber driver turning down Elm. I'm watching the little car. He doesn't know what he's doing."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
