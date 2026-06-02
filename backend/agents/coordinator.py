import os
import json
import certifi

from dotenv import load_dotenv
from groq import Groq

# SSL FIX
os.environ["SSL_CERT_FILE"] = certifi.where()

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def extract_intent(user_input: str):

    try:

        prompt = f"""
You are an intelligent AI employee management assistant.

Your task is to understand human language
and convert it into structured JSON.



SUPPORTED OPERATIONS:

1. add_update
2. update_entry
3. delete_entry
4. get_entry
5. list_entries
6. bulk_operations



RETURN ONLY VALID JSON.

SINGLE FORMAT:

{{
  "intent": "",
  "employee_name": "",
  "date": "",
  "text": "",
  "source": "text"
}}

BULK FORMAT:

{{
  "intent": "bulk_operations",
  "operations": [
    {{
      "employee_name": "",
      "date": "",
      "text": "",
      "action": ""
    }}
  ],
  "source": "file"
}}



UNDERSTAND NATURAL LANGUAGE.

ADD words:
- add
- worked
- completed
- finished
- did
- created
- implemented

UPDATE words:
- update
- replace
- change
- modify
- edit
- revise
- correct

DELETE words:
- delete
- remove
- erase
- clear

SHOW words:
- show
- fetch
- get
- display
- view
- list



IMPORTANT RULES:

1. LAST ENTRY

If user says:

- last work
- last entry
- latest work
- latest entry

THEN:

intent = "get_entry"
date = "last"



2. SHOW ALL

If user says:

- show all
- list all
- all entries

THEN:

intent = "list_entries"



3. UPDATE

If user says:

- replace
- change
- update
- modify
- edit

THEN:

intent = "update_entry"

Extract ONLY NEW UPDATED TEXT.

Example:

Input:
replace mahesh may 5th work with machine learning

Output:

{{
  "intent": "update_entry",
  "employee_name": "mahesh",
  "date": "may 5th",
  "text": "machine learning",
  "source": "text"
}}



4. DELETE ALL

If user says:

- delete all
- remove all
- clear all

THEN:

intent = "delete_entry"
date = "all"



5. DEFAULT ADD

If no action word exists
but work information exists

ASSUME:

intent = "add_update"

Example:

mahesh worked on frontend yesterday



6. KEEP DATES NATURAL

Examples:

- today
- yesterday
- last friday
- march 3rd
- may 5th



7. IGNORE PERSONAL DETAILS

Ignore:
- city
- age
- unrelated info



8. BULK FILE OPERATIONS

If uploaded file contains multiple operations

RETURN:

intent = "bulk_operations"

If no action exists:

ASSUME add_update



9. OUTPUT VALID JSON ONLY

No markdown
No explanation
No extra text

--------------------------------------------------

NOW PROCESS:

Input:
{user_input}
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Return ONLY valid JSON."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0
        )

        output = (
            response
            .choices[0]
            .message.content
        )

        output = (
            output
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        data = json.loads(output)

        # SAVE ORIGINAL USER INPUT
        data["original_text"] = user_input

        return data

    except Exception as e:

        return {
            "error": str(e)
        }