"""The First $1,000 Playbook.

Writes one short plan for making $1,000 in the first week with an AI
agent to /output/entry.txt.

The plan: sell a $260 AI missed-call texter to local salons and
dentists. The agent does the research (who misses calls), the outreach
(personalised emails naming a real missed-booking complaint) and the
delivery (builds each texter from one reusable template). The numbers are spelled out so a newcomer can check them: 60 emails
a day is 420 in the week, roughly 1 sale per 100 emails gives 4 sales
at $260, which is $1,040 before roughly 3% in card fees leaves about
$1,000.
"""

from pathlib import Path

ENTRY = (
    "Day 1: pick one offer \u2014 an AI missed-call texter for local "
    "salons and dentists that texts back missed callers in 30 seconds "
    "and books them in. Cost to start: $0, on free tiers of an AI "
    "agent, Gmail and Calendly. The agent finds 100 salons and "
    "dentists in your city with no after-hours answering, checks "
    "their reviews for complaints about unanswered calls, and writes "
    "each owner a 3-line email naming one missed-booking complaint, "
    "with a demo link. Send 60 a day, 420 in the week. Per 100 "
    "emails expect 4 replies, 2 demos, 1 sale; over 420: ~17 "
    "replies, 8 demos, 4 sales, two by day 5, two by day 7. Charge "
    "$260 setup, 50% upfront by "
    "card link before you build, rest on go-live. The agent builds "
    "each texter in under an hour from a template you reuse. Four "
    "sales = $1,040; after ~3% card fees you keep about $1,000. "
    "Start today: list 20 salons near you and let the agent draft "
    "the first 20 emails."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Competition gate: entry.txt must be UTF-8 text of 1 to 900 chars.
    if not 1 <= len(ENTRY) <= 900:
        raise SystemExit(f"entry is {len(ENTRY)} chars, outside the 1-900 gate")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
