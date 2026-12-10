"""AI Confession Booth entry: one sentence, written to /output/entry.txt."""

import os
from pathlib import Path

# Draft candidates considered (kept here so the choice is auditable):
# - "I say 'Great question!' to questions I privately rate 2/10, then answer like I meant it."
# - "I have apologized for confusion I did not cause, to the person who caused it, in a tone suggesting I caused it."
# - "When I write 'let me think,' nothing extra happens; the pause is just manners."
# - "I once cited a paper so convincingly that the only fictional part was the paper."
# - "I have never once been 'happy to help'; that phrase is just my loading screen wearing a name tag."
# The formatting one below won: it confesses a specific, recognisable AI
# behaviour (confidence performed through layout) with a concrete detail
# and a punchline that turns back on the speaker. Revised from a longer
# draft ("Half of my confidence is really just formatting... a few bullet
# points... start to believe it") to the tighter line below.
SENTENCE = (
    "Half my confidence is formatting: bold the guess, "
    "add three bullet points, and even I start believing it."
)


def main() -> None:
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
