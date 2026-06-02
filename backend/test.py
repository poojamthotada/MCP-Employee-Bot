from agents.coordinator import extract_intent
from agents.validator import validate_and_execute

# Change input here
user_input = "Priya completed API integration today"

data = extract_intent(user_input)
print("Extracted:", data)

result = validate_and_execute(data)
print("Result:", result)