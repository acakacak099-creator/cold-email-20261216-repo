import os

ENTRY = """SUBJECT (pick one):
1. [First name], quick idea for [Company]'s [team/process]
2. How [similar company] cut [pain] by [result]
3. Saw [trigger: hire/launch/post] — worth a look?
4. [Company] + [Product]: [one-line outcome]?

Hi [First name],

Saw [Company] is [specific trigger: hiring reps / opening a new market / just launched X] — teams at that stage usually hit [pain] before it shows up in the numbers.

We help [type of team] [main outcome] without [usual hassle]. [Similar company] used [Product] to [measurable result] in [timeframe]; the setup took [short time], no [migration/IT project] needed.

Worth a 15-minute look this week? Reply "send" and I'll share a 2-minute teardown of how it'd work for [Company] — no deck, no pressure.

[Your name] · [Role], [Product]

FOLLOW-UP (3 days later, same thread):
[First name], floating this up — if [pain] isn't a priority, just reply "close" and I'll drop it. If it is, reply "send" and the 2-minute teardown is yours today."""

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
