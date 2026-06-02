import os
import pandas as pd

FILE_PATH = "data/daily_updates.xlsx"


# ENSURE FILE
def ensure_file():

    if not os.path.exists(FILE_PATH):

        with pd.ExcelWriter(
            FILE_PATH,
            engine="openpyxl"
        ) as writer:

            pd.DataFrame(
                columns=["Date", "Update"]
            ).to_excel(
                writer,
                sheet_name="temp",
                index=False
            )


# ENSURE SHEET
def ensure_sheet(employee):

    ensure_file()

    try:

        pd.read_excel(
            FILE_PATH,
            sheet_name=employee
        )

    except:

        df = pd.DataFrame(
            columns=["Date", "Update"]
        )

        with pd.ExcelWriter(
            FILE_PATH,
            engine="openpyxl",
            mode="a"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=employee,
                index=False
            )


# ADD UPDATE
def add_update(employee, date, text):

    ensure_sheet(employee)

    df = pd.read_excel(
        FILE_PATH,
        sheet_name=employee
    )

    new_row = pd.DataFrame([
        {
            "Date": str(date),
            "Update": text
        }
    ])

    df = pd.concat(
        [df, new_row],
        ignore_index=True
    )

    df = df.drop_duplicates()

    with pd.ExcelWriter(
        FILE_PATH,
        engine="openpyxl",
        mode="a",
        if_sheet_exists="replace"
    ) as writer:

        df.to_excel(
            writer,
            sheet_name=employee,
            index=False
        )

    return (
        f"✅ Added update for "
        f"{employee} on {date}"
    )


# GET ENTRY
def get_entry(employee, date):

    try:

        df = pd.read_excel(
            FILE_PATH,
            sheet_name=employee
        )

        df["Date"] = (
            df["Date"]
            .astype(str)
        )

        row = df[
            df["Date"] == str(date)
        ]

        if row.empty:

            return "❌ No entry found"

        return (
            f"{date} - "
            f"{row.iloc[0]['Update']}"
        )

    except:

        return "❌ Employee not found"


# GET LAST ENTRY
def get_last_entry(employee):

    try:

        df = pd.read_excel(
            FILE_PATH,
            sheet_name=employee
        )

        if df.empty:

            return "❌ No data found"

        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

        df = df.sort_values(
            by="Date"
        )

        last = df.iloc[-1]

        return (
            f"{last['Date'].strftime('%Y-%m-%d')} - "
            f"{last['Update']}"
        )

    except:

        return "❌ Employee not found"


# UPDATE ENTRY
def update_entry(employee, date, text):

    ensure_sheet(employee)

    try:

        df = pd.read_excel(
            FILE_PATH,
            sheet_name=employee
        )

        df["Date"] = (
            df["Date"]
            .astype(str)
        )

        date = str(date)

        # UPDATE EXISTING
        if date in df["Date"].values:

            df.loc[
                df["Date"] == date,
                "Update"
            ] = text

        else:

            # ADD NEW
            new_row = pd.DataFrame([
                {
                    "Date": date,
                    "Update": text
                }
            ])

            df = pd.concat(
                [df, new_row],
                ignore_index=True
            )

        df = df.drop_duplicates()

        with pd.ExcelWriter(
            FILE_PATH,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="replace"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=employee,
                index=False
            )

        return (
            f"✏️ Updated "
            f"{employee} on {date}"
        )

    except Exception as e:

        return (
            f"❌ Error updating entry: "
            f"{str(e)}"
        )


# DELETE ENTRY
def delete_entry(employee, date):

    try:

        df = pd.read_excel(
            FILE_PATH,
            sheet_name=employee
        )

        df["Date"] = (
            df["Date"]
            .astype(str)
        )

        if str(date) not in df["Date"].values:

            return "❌ No entry exists"

        df = df[
            df["Date"] != str(date)
        ]

        with pd.ExcelWriter(
            FILE_PATH,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="replace"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=employee,
                index=False
            )

        return (
            f"🗑️ Deleted entry for "
            f"{employee} on {date}"
        )

    except:

        return "❌ Error deleting entry"


# DELETE LAST ENTRY
def delete_last_entry(employee):

    try:

        df = pd.read_excel(
            FILE_PATH,
            sheet_name=employee
        )

        if df.empty:

            return "❌ No data found"

        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

        df = df.sort_values(
            by="Date"
        )

        df = df.iloc[:-1]

        with pd.ExcelWriter(
            FILE_PATH,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="replace"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=employee,
                index=False
            )

        return (
            f"🗑️ Deleted last entry for "
            f"{employee}"
        )

    except:

        return (
            "❌ Error deleting last entry"
        )


# DELETE ALL
def delete_all_entries(employee):

    try:

        df = pd.DataFrame(
            columns=["Date", "Update"]
        )

        with pd.ExcelWriter(
            FILE_PATH,
            engine="openpyxl",
            mode="a",
            if_sheet_exists="replace"
        ) as writer:

            df.to_excel(
                writer,
                sheet_name=employee,
                index=False
            )

        return (
            f"🗑️ Deleted all entries for "
            f"{employee}"
        )

    except:

        return (
            "❌ Error deleting all entries"
        )


# LIST ENTRIES
def list_entries(employee):

    try:

        df = pd.read_excel(
            FILE_PATH,
            sheet_name=employee
        )

        if df.empty:

            return "❌ No data found"

        df = df.drop_duplicates()

        df["Date"] = pd.to_datetime(
            df["Date"],
            errors="coerce"
        )

        df = df.sort_values(
            by="Date"
        )

        result = ""

        for _, row in df.iterrows():

            result += (
                f"{row['Date'].strftime('%Y-%m-%d')} - "
                f"{row['Update']}\n"
            )

        return result.strip()

    except:

        return "❌ No data found"


# LIST ALL EMPLOYEES
def list_all_employees():

    try:

        xls = pd.ExcelFile(FILE_PATH)

        result = ""

        for sheet in xls.sheet_names:

            if sheet == "temp":
                continue

            result += (
                f"\n📁 {sheet.upper()}\n"
            )

            df = pd.read_excel(
                FILE_PATH,
                sheet_name=sheet
            )

            for _, row in df.iterrows():

                result += (
                    f"{row['Date']} - "
                    f"{row['Update']}\n"
                )

        return result.strip()

    except:

        return "❌ No data found"


# COUNT EMPLOYEES
def count_employees():

    try:

        xls = pd.ExcelFile(FILE_PATH)

        sheets = [
            s for s in xls.sheet_names
            if s != "temp"
        ]

        return (
            f"📊 Total employees: "
            f"{len(sheets)}"
        )

    except:

        return (
            "❌ Error counting employees"
        )