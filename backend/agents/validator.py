import re

from mcp_tools.excel_tools import (
    add_update,
    update_entry,
    delete_entry,
    delete_last_entry,
    delete_all_entries,
    get_entry,
    get_last_entry,
    list_entries,
    list_all_employees,
    count_employees
)

from utils.date_parser import normalize_date


def extract_employee_names(text):

    text = text.lower()

    # REMOVE SPECIAL CHARS
    text = text.replace("'s", "")
    text = text.replace(",", " ")

    words = text.split()

    ignore_words = [
        "delete", "remove", "show",
        "all", "entries", "entry",
        "update", "updates",
        "last", "work", "data",
        "of", "and"
    ]

    employees = []

    for word in words:

        if word not in ignore_words:

            if word.isalpha():

                employees.append(word)

    return list(set(employees))


def validate_and_execute(data):

    try:

        original = (
            data.get(
                "original_text",
                ""
            ).lower()
        )

        intent = data.get("intent")

        employee = (
            data.get(
                "employee_name",
                ""
            ).lower()
        )

        date = data.get("date")

        text = data.get("text")

        # NORMALIZE DATE
        normalized_date = normalize_date(date)

        # MULTI EMPLOYEE
        employees = extract_employee_names(
            original
        )

        # BULK OPERATIONS
        if intent == "bulk_operations":

            results = []

            for op in data["operations"]:

                emp = op["employee_name"]

                dt = normalize_date(
                    op["date"]
                )

                tx = op["text"]

                action = op["action"]

                if action == "add_update":

                    results.append(
                        add_update(
                            emp,
                            dt,
                            tx
                        )
                    )

                elif action == "update_entry":

                    results.append(
                        update_entry(
                            emp,
                            dt,
                            tx
                        )
                    )

                elif action == "delete_entry":

                    results.append(
                        delete_entry(
                            emp,
                            dt
                        )
                    )

            return results

        # DELETE ALL ENTRIES
        if any(word in original for word in [
            "delete all",
            "remove all",
            "clear all",
            "all data",
            "all entries",
            "all updates"
        ]):

            if not employees:

                employees = [employee]

            results = []

            for emp in employees:

                results.append(
                    delete_all_entries(emp)
                )

            return "\n".join(results)

        # DELETE LAST ENTRY
        if (
            "last" in original
            and any(word in original for word in [
                "delete",
                "remove",
                "erase"
            ])
        ):

            if not employees:

                employees = [employee]

            results = []

            for emp in employees:

                results.append(
                    delete_last_entry(emp)
                )

            return "\n".join(results)

        # SHOW LAST ENTRY
        if (
            "last" in original
            and any(word in original for word in [
                "show",
                "fetch",
                "get",
                "display"
            ])
        ):

            return get_last_entry(employee)

        # SHOW ALL ENTRIES
        if any(word in original for word in [
            "show all",
            "all entries",
            "all updates",
            "list entries"
        ]):

            if employee:

                return list_entries(employee)

            return list_all_employees()

        # UPDATE ENTRY
        if any(word in original for word in [
            "replace",
            "update",
            "change",
            "modify",
            "edit"
        ]):

            return update_entry(
                employee,
                normalized_date,
                text
            )

        # DELETE SPECIFIC
        if any(word in original for word in [
            "delete",
            "remove",
            "erase"
        ]):

            return delete_entry(
                employee,
                normalized_date
            )

        # GET ENTRY
        if any(word in original for word in [
            "show",
            "fetch",
            "get",
            "display"
        ]):

            return get_entry(
                employee,
                normalized_date
            )

        # COUNT EMPLOYEES
        if any(word in original for word in [
            "total employees",
            "count employees",
            "how many employees"
        ]):

            return count_employees()

        # DEFAULT ADD
        return add_update(
            employee,
            normalized_date,
            text
        )

    except Exception as e:

        return (
            f"❌ Execution error: "
            f"{str(e)}"
        )