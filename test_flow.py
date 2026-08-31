"""
CSC-128 Assignment 2: Replay tests for the appointment bot
Archit Dubey

Run:  python test_flow.py
"""
from flow import handle, new_state


def replay(messages):
    """Feed a list of messages through handle and return the final state."""
    state = new_state()
    for message in messages:
        reply, state = handle(message, state)
    return state


CONVERSATIONS = [
    (
        "books an advising appointment",
        ["advising", "monday", "yes"],
        {"stage": "done", "department": "Academic Advising", "slot": "Monday 10:00 AM"},
    ),
    (
        "books tutoring by slot number",
        ["tutoring", "2", "yes"],
        {"stage": "done", "department": "Tutoring", "slot": "Friday 10:00 AM"},
    ),
    (
        "declines the confirmation",
        ["career services", "thursday", "no"],
        {"stage": "choose_department", "department": None, "slot": None},
    ),
    (
        "restarts partway through",
        ["financial aid", "monday", "start over"],
        {"stage": "choose_department", "department": None, "slot": None},
    ),
    (
        "restarts after booking is done",
        ["tutoring", "wednesday", "yes", "start over"],
        {"stage": "choose_department", "department": None, "slot": None},
    ),
    (
        "stays put when the department is not recognized",
        ["hello there"],
        {"stage": "choose_department", "department": None, "slot": None},
    ),
]


def run_tests():
    passed = 0
    failed = 0

    for name, messages, expected in CONVERSATIONS:
        actual = replay(messages)

        if actual == expected:
            passed += 1
        else:
            failed += 1
            print("FAILED:", name)
            print("  messages:", messages)
            print("  expected:", expected)
            print("  actual:  ", actual)
            print()

    print("Passed:", passed)
    print("Failed:", failed)
    print("Total: ", passed + failed)


if __name__ == "__main__":
    run_tests()