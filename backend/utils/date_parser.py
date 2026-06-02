from datetime import datetime, timedelta
import re

def normalize_date(date_str):

    today = datetime.today()

    if not date_str:
        return today.strftime("%Y-%m-%d")

    date_str = str(date_str).lower()

    # TODAY
    if "today" in date_str:

        return today.strftime("%Y-%m-%d")

    # YESTERDAY
    if "yesterday" in date_str:

        return (
            today - timedelta(days=1)
        ).strftime("%Y-%m-%d")

    # APRIL 3RD FORMAT
    try:

        clean = re.sub(
            r"(st|nd|rd|th)",
            "",
            date_str
        )

        parsed = datetime.strptime(
            clean + f" {today.year}",
            "%B %d %Y"
        )

        return parsed.strftime("%Y-%m-%d")

    except:
        pass

    # WEEKDAY FORMAT
    days = {
        "monday": 0,
        "tuesday": 1,
        "wednesday": 2,
        "thursday": 3,
        "friday": 4,
        "saturday": 5,
        "sunday": 6
    }

    for day in days:

        if day in date_str:

            diff = today.weekday() - days[day]

            if diff <= 0:
                diff += 7

            return (
                today - timedelta(days=diff)
            ).strftime("%Y-%m-%d")

    return date_str