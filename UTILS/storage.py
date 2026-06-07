import json
from pathlib import Path

DB_FILE = Path("DATA/database.json")

def load_data():
    try:
        with open(DB_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:

        return{"users": [], "projects": []}
    
    except json.JSONDecodeError:
        return {"users": [], "projects": []}
    
def save_data(data):
    with open(DB_FILE, "w") as file:
        json.dump(data, file, indent=4)
        
        