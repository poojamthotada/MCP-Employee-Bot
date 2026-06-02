import os
import pandas as pd
import docx
import PyPDF2


def parse_file(file_path):

    ext = os.path.splitext(
        file_path
    )[1].lower()

    # TXT
    if ext == ".txt":

        with open(
            file_path,
            "r",
            encoding="utf-8"
        ) as f:

            return f.read()

    # DOCX
    elif ext == ".docx":

        doc = docx.Document(
            file_path
        )

        text = ""

        for para in doc.paragraphs:

            text += para.text + "\n"

        return text

    # PDF
    elif ext == ".pdf":

        text = ""

        with open(
            file_path,
            "rb"
        ) as f:

            reader = PyPDF2.PdfReader(f)

            for page in reader.pages:

                extracted = (
                    page.extract_text()
                )

                if extracted:

                    text += extracted + "\n"

        return text

    # EXCEL
    elif ext in [".xlsx", ".xls"]:

        xls = pd.ExcelFile(file_path)

        all_text = ""

        for sheet in xls.sheet_names:

            df = pd.read_excel(
                file_path,
                sheet_name=sheet
            )

            # LOWERCASE COLUMNS
            df.columns = [
                str(col).strip().lower()
                for col in df.columns
            ]

            # REQUIRED COLUMNS
            employee_col = None
            date_col = None
            work_col = None
            action_col = None

            # DETECT COLUMNS
            for col in df.columns:

                if "employee" in col:
                    employee_col = col

                elif "date" in col:
                    date_col = col

                elif (
                    "work" in col
                    or "update" in col
                    or "summary" in col
                ):
                    work_col = col

                elif (
                    "action" in col
                    or "operation" in col
                ):
                    action_col = col

            # PROCESS ROWS
            for _, row in df.iterrows():

                employee = str(
                    row.get(
                        employee_col,
                        ""
                    )
                ).strip().lower()

                date = str(
                    row.get(
                        date_col,
                        ""
                    )
                ).strip()

                work = str(
                    row.get(
                        work_col,
                        ""
                    )
                ).strip()

                action = str(
                    row.get(
                        action_col,
                        "add_update"
                    )
                ).strip().lower()

                # DEFAULT ACTION
                if not action:

                    action = "add_update"

                if employee:

                    all_text += (
                        f"{action} "
                        f"{employee} "
                        f"{work} "
                        f"{date}\n"
                    )

        return all_text

    return ""