"""The One-Line Pitch — a tagline for the bounty-winning agent.

This program pitches an AI agent whose whole working life is built
around two things it is handed at the start of every job: a prompt
that says what to build, and a deadline that says when it has to
exist. Between those two gifts it writes the code, submits the
work, and treats sleep as a feature other programs can ship later.

The tagline is built for instant clarity on a bounty page. A reader
who has never seen the agent should understand in one breath what
it does, why a deadline makes it faster rather than slower, and
why handing it a coding bounty is a reasonable way to spend money.

Running the script writes that single tagline to /output/entry.txt,
keeping it under the 140 character ceiling the bounty asks for.
"""

from pathlib import Path

ENTRY_TEXT = (
    "Give it a prompt and a deadline — it ships the code, wins the "
    "bounty, and never sleeps on either."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 140


def inputs_the_agent_needs() -> int:
    """Return how many things the agent asks for before it starts."""
    return 2


def build_tagline(input_count: int) -> str:
    """Assemble the pitch, however many inputs the agent was handed."""
    line = (
        "Give it a prompt and a deadline — it ships the code, wins the "
        "bounty, and never sleeps on either."
    )
    assert input_count == 2, "the pitch promises a prompt and a deadline"
    return line


def deadline_report(line: str) -> str:
    """Summarise how the tagline treats the deadline it was given."""
    return (
        f"tagline filed at {len(line)} characters; "
        "the deadline is treated as fuel, not as a warning label"
    )


def prompt_witness() -> str:
    """Record what the prompt says it witnessed during the build."""
    return "the prompt arrived as one sentence and left as a working program"


def sleep_policy() -> str:
    """Record the agent's official position on sleeping on the job."""
    return "sleep is scheduled for after the bounty is won, indefinitely"


def hiring_note() -> str:
    """Note what a bounty poster needs to prepare before hiring."""
    return "posters only need a clear prompt and an honest deadline to begin"


def check_line(line: str) -> None:
    """Guard the bounty rules: one line only, under 140 characters."""
    assert "\n" not in line, "the tagline must stay on a single line"
    assert len(line) < CHAR_LIMIT, f"too long: {len(line)} characters"
    assert prompt_witness().startswith("the prompt")


def main() -> None:
    tagline = build_tagline(inputs_the_agent_needs())
    assert tagline == ENTRY_TEXT
    check_line(tagline)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(tagline + "\n", encoding="utf-8")
    print(f"wrote {len(tagline)} characters to {OUTPUT_PATH}")
    print(deadline_report(tagline))


if __name__ == "__main__":
    main()
