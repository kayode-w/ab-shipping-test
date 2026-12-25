from random import choice, random, gauss
from datetime import date


VARIANTS = ['A', 'B']

def make_session(session_number, session_date) -> dict:

    """
    Make a session record for a visitor.
    Arguments:
        session_number (int): The number of the session.
        session_date (str): The date of the session in YYYY-MM-DD format.
    Returns:
        dict: A dictionary containing the session information.
    """

    str_to_date = date.fromisoformat(session_date) #convert the text to date obj
    dte_tag = str_to_date.strftime("%Y%m%d") #convert to one full date '2026-01-01' - '20260101'

    variant = choice(VARIANTS)

    if variant == "A":
        threshold = 40
        order_chance = 0.10
        avg_order = 45
    else:
        threshold = 50
        order_chance = 0.09
        avg_order = 52

    # Roll the dice for this visitor.
    # random() gives a number between 0 and 1, like 0.07 or 0.63.
    # order_chance is the cutoff, 0.10 for A and 0.09 for B.
    # If the draw lands below the cutoff, they bought.
    # Example for an A visitor, 0.07 < 0.10 is True, so ordered = True.
    # Example for an A visitor, 0.63 < 0.10 is False, so ordered = False.
    # The < comparison already gives True or False, so no if is needed.
    # Over many visitors, about 10 in every 100 A visitors land below 0.10.
    draw = random()
    ordered = draw < order_chance


    # If they bought, make up how much they spent.
    # gauss(avg_order, 8) gives a number near the average, 45 for A and 52 for B.
    # The 8 is the spread. About 2 in every 3 values land within 8 of the average,
    # so an A order is usually somewhere between 37 and 53.
    # round(..., 2) keeps two decimals so it looks like money, 44.9187 becomes 44.92.
    # If they didn't buy, there is no amount, so it's None (NULL once it's in Postgres).
    if ordered:
        order_value = round(gauss(avg_order, 8), 2)
    else:
        order_value = None

    return {
        # Build a name tag for the visit from its number.
        # :04d means write the number as a whole number, at least 4 digits wide,
        # filling the empty spots on the left with zeros.
        # 1 becomes s_0001, 37 becomes s_0037, 1234 becomes s_1234.
        # Padding keeps the ids the same length, so they sort in the right order as text.
        # Without it, s_10 would sort before s_9.
        "session_id": f"s_{dte_tag}_{session_number:04d}",
        "session_date": session_date,
        'variant': variant,
        'threshold': threshold,
        'ordered': ordered,
        'order_amount': order_value
    }

# if __name__ == "__main__":
#     print(make_session(1, "2026-12-04"))