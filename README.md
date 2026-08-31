# Campus Appointment Bot

CSC-128 Assignment 2

Archit Dubey

## What it is

A Streamlit bot for booking campus appointments. It maintains a dialogue across multiple turns, keeping track of where it is, so that it can ask a single question and wait for a response before moving on to the next.

The logic is implemented in `flow.py`, which does not import anything from Streamlit, while the interface is in `appointment_bot.py`. This separation is what enables the tests to replay an entire conversation without using a browser.

## How to run it

1. Open a terminal inside the assignment directory.
2. Activate the virtual environment.
3. Install the dependencies: `pip install -r requirements.txt`
4. Run the app by executing `streamlit run appointment_bot.py`
5. The browser should open automatically.

To run the tests, from inside this directory execute `python test_flow.py`

## Conversation stages

The bot progresses through four stages:

`choose_department` -> `choose_slot` -> `confirm` -> `done`

The sidebar keeps track of the progress, the current department, and the slot, as long as the application is running.

## The same input can mean different things depending on the stage

"Monday" is the clearest example. In `choose_department`, the bot is waiting for a department name, and "Monday" matches nothing in the department keywords, so the bot responds that it was not able to catch a department and asks the question once more. In `choose_slot`, the bot already knows the department and is waiting for a time, so "Monday" now matches a weekday in that department's slot list and the bot selects Monday 10:00 AM.

The same word has opposite results in the different stages. The only difference was what stage the conversation was in.

The word "yes" has similar properties. It has no value in `choose_department`, but in `confirm` it commits the booking.

## Restart

The words "start over", "cancel", and "restart" are prioritized over reading the stage, so they can be used to restart the conversation from any stage, including the done stage. When this happens, `new_state()` is called rather than updating the existing state, which means that the department and slot selection are reset rather than kept.

## What I would fix given more time

Department matching works by using a substring search, so that a keyword like `aid` would match any message that includes those three letters. Slot matching by number only works for two possible options and would need to be rewritten if a department has three or more times available. Additionally, the bot has no way of responding to a user who has decided to change their department after having reached the slot stage without requiring a full restart of the conversation.