"""
CSC-128 Assignment 2 starter: conversation logic
Archit Dubey

Keep the conversation logic here so it can be tested without Streamlit.
"""

DEPARTMENT_KEYWORDS = {
    "advising": "Academic Advising",
    "advisor": "Academic Advising",
    "academic": "Academic Advising",
    "financial": "Financial Aid",
    "aid": "Financial Aid",
    "fafsa": "Financial Aid",
    "scholarship": "Financial Aid",
    "career": "Career Services",
    "job": "Career Services",
    "resume": "Career Services",
    "interview": "Career Services",
    "tutoring": "Tutoring",
    "tutor": "Tutoring",
    "homework": "Tutoring",
    "study": "Tutoring",
}

SLOTS_BY_DEPARTMENT = {
    "Academic Advising": ["Monday 10:00 AM", "Tuesday 2:00 PM"],
    "Financial Aid": ["Monday 1:00 PM", "Wednesday 9:00 AM"],
    "Career Services": ["Tuesday 11:00 AM", "Thursday 3:00 PM"],
    "Tutoring": ["Wednesday 4:00 PM", "Friday 10:00 AM"],
}

GREETING = (
    "Hi, I can book you an appointment. "
    "Which department do you need? Academic Advising, Financial Aid, "
    "Career Services, or Tutoring."
)


def normalize(text):
    """Lowercase the text and collapse extra whitespace."""
    return " ".join(text.lower().split())


def new_state():
    """Return a fresh conversation state."""
    return {
        "stage": "choose_department",
        "department": None,
        "slot": None,
    }


def find_department(text):
    """Return a department name if the message names one."""
    message = normalize(text)
    for keyword, department in DEPARTMENT_KEYWORDS.items():
        if keyword in message:
            return department
    return None


def find_slot(text, options):
    """Match a slot by weekday name or by its number in the list."""
    message = normalize(text)

    for option in options:
        weekday = option.split()[0].lower()
        if weekday in message:
            return option

    if "1" in message or "first" in message:
        return options[0]
    if "2" in message or "second" in message:
        return options[1]

    return None


def handle(text, state):
    """Return (reply, updated_state) for one user message."""
    message = normalize(text)

    if "start over" in message or "cancel" in message or "restart" in message:
        return "Okay, starting over. " + GREETING, new_state()

    stage = state["stage"]

    if stage == "choose_department":
        department = find_department(text)
        if department is None:
            return (
                "I did not catch a department. Please choose Academic Advising, "
                "Financial Aid, Career Services, or Tutoring."
            ), state
        options = SLOTS_BY_DEPARTMENT[department]
        reply = (
            "Got it, " + department + ". Available times are: 1) " + options[0]
            + " or 2) " + options[1] + ". Which one works?"
        )
        return reply, {"stage": "choose_slot", "department": department, "slot": None}

    if stage == "choose_slot":
        options = SLOTS_BY_DEPARTMENT[state["department"]]
        slot = find_slot(text, options)
        if slot is None:
            return (
                "I did not catch a time. You can say the weekday or the number, "
                "1) " + options[0] + " or 2) " + options[1] + "."
            ), state
        reply = (
            "So that is " + state["department"] + " on " + slot
            + ". Should I book it? Yes or no."
        )
        return reply, {"stage": "confirm", "department": state["department"], "slot": slot}

    if stage == "confirm":
        if "yes" in message or "yeah" in message or "book it" in message:
            reply = (
                "Booked. " + state["department"] + " on " + state["slot"]
                + ". Say start over if you need another appointment."
            )
            return reply, {"stage": "done", "department": state["department"], "slot": state["slot"]}
        if "no" in message or "nope" in message:
            return "No problem, nothing was booked. " + GREETING, new_state()
        return "Please answer yes or no.", state

    if stage == "done":
        return (
            "Your appointment is already booked for " + state["department"]
            + " on " + state["slot"] + ". Say start over to book another."
        ), state

    return "Something went wrong. " + GREETING, new_state()
