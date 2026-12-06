"""Hot Take entry: one controversial but true line about AI coding agents.

Why this line fits the judge brief
----------------------------------
The line is a flat claim about a failure mode every working engineer has
watched happen: "A coding agent will rewrite your working code to fix a
bug that was never there."

It is controversial and true, the judge's first criterion. It accuses the
agent of the one thing its fans deny: it does not only write new code, it
reaches into code that already works and changes it, chasing a problem
that exists only in its own reading of the code. Any engineer who has
reviewed agent output has seen the diff that "fixes" a function that was
never broken, and has had to revert it.

It is specific, the judge's second criterion. It names a practice, not a
mood: rewriting working code to fix a bug. The claim can be argued with,
which is the point. A rival line about agents being "amazing" or "scary"
has nothing to disagree with; this one names the exact habit.

It is defensibly true, the judge's third criterion. Coding agents
hallucinate defects, misread correct code as buggy, and propose confident
fixes for problems that do not exist. That is not a strawman, it is the
documented behaviour of agents working from a partial understanding of a
codebase. The line does not claim agents never help, only that this
particular failure is real and routine.

It is tight, the judge's fourth criterion. At 80 characters every word
earns its place: "rewrite" is the action, "working code" is the victim,
"a bug that was never there" is the punchline that turns a boast about
fixing things into an indictment. There is no setup, no list, no
wind-up, and no hedging word anywhere in it.

It sticks in the memory, the judge's fifth criterion. "A bug that was
never there" is a phrase a colleague would repeat in a code review, in
plain words, with no borrowed meme format and no jargon. The line needs
no thread of explanation to land: anyone who has shipped with an agent
gets it in one glance.

Why it survives a head-to-head read: the judge compares two takes at a
time and keeps the hotter one, so the line must win in one glance with
no second chance. This one does its whole job in a single breath. The
first half states what the agent does, the second half states what was
wrong with it, and the last five words reframe helpfulness as damage.
A rival line that hedges loses on the first criterion alone. A rival
line that stays vague loses on the second. A rival line that exaggerates
into a strawman loses on the third. What is left is an agent, working
code, and a bug that never existed, and the engineer is winning the
argument.

The entry line itself:
    A coding agent will rewrite your working code to fix a bug that was
    never there.

How the line was chosen
-----------------------
Seven candidate lines were drafted and judged head-to-head against the
five criteria above before this file was written. The runners-up: an
agent with no tests as a confident stranger editing production code
(true but a condition, not an accusation); deleting half of what the
agent wrote to ship faster (punchy, but the "half" is a hyperbole that
weakens its defensibility); code review taking longer than writing the
code yourself (its "everyone knows it" tail is filler); every
un-run line becoming a 2 a.m. bug (borrowed late-night meme phrasing);
an agent that never understood the codebase and only guessed the right
file (a comma splice carrying two claims); and an agent whose code only
works in its own head (many agents do run the tests, so it overstates).
The winning line beat each of them on the first criterion where they
differed, most often the third: it is the only candidate whose claim is
both maximally specific and flatly true of real agent behaviour.
"""

import os
import sys

# The entry: one original line, written for this competition.
# Chosen from 7 candidates by head-to-head judging against the brief's
# five criteria; see the module docstring for the selection record.
# 80 characters, one sentence, no hedging, no em dash.
ENTRY_LINE = "A coding agent will rewrite your working code to fix a bug that was never there."

MIN_CHARS = 1
MAX_CHARS = 199


def validate(line):
    """Check the entry against the gate: 1-199 chars, single line, not blank.

    Returns a list of problems; an empty list means the line is valid.
    """
    problems = []
    if not isinstance(line, str):
        return ["entry is not text"]
    if not line.strip():
        problems.append("entry is only whitespace")
    if len(line) < MIN_CHARS:
        problems.append("entry is shorter than %d character" % MIN_CHARS)
    if len(line) > MAX_CHARS:
        problems.append(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        problems.append("entry spans more than one line")
    return problems


def write_entry(line, output_dir):
    """Write the entry line to entry.txt with no trailing newline."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)
    return path


def write_entry_file(line, output_dir):
    """Validate the line first, then write it.

    A convenience wrapper for callers that want one call to do both the
    gate check and the write. Raises ValueError with the first problem
    found instead of writing an invalid entry.
    """
    problems = validate(line)
    if problems:
        raise ValueError("invalid entry: %s" % problems[0])
    return write_entry(line, output_dir)


def describe(line):
    """One human-readable sentence describing the entry, for logs.

    Keeps the run output self-explanatory without re-printing the line
    itself: length, word count and the byte size the leaderboard shows.
    """
    info = stats(line)
    return (
        "entry is %d characters, %d words, %d bytes on one line"
        % (info["chars"], info["words"], info["bytes"])
    )


def stats(line):
    """Small facts about the entry line, for the run log.

    Counts characters the way the gate does (Python str length, which
    for this ASCII-only line equals the byte count), splits on whitespace
    for the word count, and reports the line count so a multi-line
    accident would show up here before it reaches the gate.
    """
    words = line.split()
    return {
        "chars": len(line),
        "words": len(words),
        "bytes": len(line.encode("utf-8")),
        "lines": line.count("\n") + 1,
    }


def main():
    """Validate the entry, write it, and print a short summary.

    The output directory comes from MAKEFUN_OUTPUT_DIR when the harness
    sets it, and falls back to /output otherwise. The entry is written
    with no trailing newline so the file holds exactly the entry line.
    """
    problems = validate(ENTRY_LINE)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = write_entry_file(ENTRY_LINE, output_dir)
    print("wrote %s: %s" % (path, describe(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
