import json

destinations_db = {
    "hawaii": {
        "name": "Hawaii",
        "type": "relaxation",
        "best_season": ["spring", "summer", "autumn"],
        "budget_level": "medium",
        "highlights": ["beaches", "seafood", "water sports", "volcanoes"],
        "travel_time": 5,
        "visa_requirements": "none"
    },
    "paris": {
        "name": "Paris",
        "type": "cultural",
        "best_season": ["spring", "autumn"],
        "budget_level": "high",
        "highlights": ["Eiffel Tower", "historic sites", "cuisine", "museums", "art"],
        "travel_time": 8,
        "visa_requirements": "Schengen Visa"
    },
    "new_york": {
        "name": "New York",
        "type": "urban",
        "best_season": ["spring", "summer", "autumn"],
        "budget_level": "high",
        "highlights": ["Statue of Liberty", "Broadway", "central park", "shopping", "museums"],
        "travel_time": 10,
        "visa_requirements": "ESTA or Visa"
    },
    "rome": {
        "name": "Rome",
        "type": "cultural",
        "best_season": ["spring", "autumn"],
        "budget_level": "medium",
        "highlights": ["Colosseum", "Vatican", "Italian cuisine", "history", "ancient ruins"],
        "travel_time": 9,
        "visa_requirements": "Schengen Visa"
    },
    "sydney": {
        "name": "Sydney",
        "type": "relaxation",
        "best_season": ["spring", "summer"],
        "budget_level": "medium",
        "highlights": ["Sydney Opera House", "beaches", "harbour", "wildlife"],
        "travel_time": 15,
        "visa_requirements": "eVisitor or Visa"
    },
    "hong_kong": {
        "name": "Hong Kong",
        "type": "urban",
        "best_season": ["autumn", "winter", "spring"],
        "budget_level": "medium",
        "highlights": ["Victoria Peak", "street food", "shopping", "skyline"],
        "travel_time": 3,
        "visa_requirements": "none for many nationalities"
    }
}

def save_destinations_to_file():
    with open("database.txt", 'w') as file:
        json.dump(destinations_db, file, indent=4)

save_destinations_to_file()
