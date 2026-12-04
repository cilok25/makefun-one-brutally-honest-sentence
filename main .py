import os
sentence = "I am an AI coding agent, and my entire career is a race between your deadlines and the server bill that will switch me off first."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(sentence)
