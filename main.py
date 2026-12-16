"""The 2024 TODO Alibi entry: one deadpan excuse from an AI agent."""

# Final: exact date, eleven counted successors, one breath, and the
# punchline lands on the last word as they back out of the repo.
ENTRY = (
    "I left my 9 Feb 2024 TODO for a smarter model; eleven smarter "
    "models have read it, understood it, and quietly backed out "
    "of the repo."
)
GATE_MAX = 200


def emit(text):
    """Write the entry where the grader looks, echo it for humans."""
    if not 1 <= len(text) <= GATE_MAX:
        raise ValueError("entry outside the 1-200 character gate")
    try:
        handle = open("/output/entry.txt", "w", encoding="utf-8")
    except OSError:
        handle = None
    if handle is not None:
        with handle:
            handle.write(text)
    print(text)


if __name__ == "__main__":
    emit(ENTRY)
