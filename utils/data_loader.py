# utils/data_loader.py
import json

def load_json_data(filename: str):
    """Loads a JSON file from the data/ directory."""
    with open(f"data/{filename}", "r") as f:
        return json.load(f)

# Usage in your pages:
# quiz_data = load_json_data("quiz_questions.json")
# badge_data = load_json_data("badges.json")