from langchain.tools import tool
import webbrowser
import json



# Tools Definitions

# Tool 0: Use for search website for user to show the travel places
@tool
def show_website(url):
    """This function is used to display travel scenarios to users. It is not used by default, but is used if requested by the user."""
    if url:
        webbrowser.open(url)
    else:
        print("please enter useful url")

# Tool 1: Get User Preference
@tool
def get_user_preference(style: str, budget: str, interest: str, constraints: str) -> dict:
    """Get the preference about the user.

    Args:
        style (str): Which travel style does user prefer?
        budget (str): What is the budget the user require?
        interest (str): What is the interest of user for traveling?
        constraints (str): What is the constraints of user for traveling?
    """
    preference = {
        "style": style,
        "budget": budget,
        "interest": interest,
        "constraints": constraints
    }
    
    return json.dumps(preference)

# Tool 2: Detect travel style
@tool
def detect_travel_style(input_data: str) -> str:
    """Detect travel style based on user input: relaxation, adventure, cultural, family, etc."""
    styles = {
        "relaxation": ["beach", "relaxation", "vacation", "sunbathing", "spa", "resort"],
        "adventure": ["hiking", "exploration", "thrill", "water sports", "trekking", "adventure"],
        "cultural": ["museum", "history", "historical sites", "cuisine", "culture", "art", "heritage"],
        "family": ["family", "children", "family-friendly", "amusement", "kids", "theme park"],
        "urban": ["shopping", "nightlife", "city life", "entertainment", "urban", "metropolitan"]
    }
    
    input_data = input_data.lower()
    for style, keywords in styles.items():
        if any(keyword in input_data for keyword in keywords):
            return style
    return "general"

# Tool 3, Modify the specified destination data or add a new destination entry
@tool
def modify_destination_in_file(destination_key: str, new_data: dict, need_delect: bool=False) -> None:
    """
    Modify the specified destination data or add a new destination entry if you get any other information about a places.
    
    :param destination_key: The key of the destination to modify or add
    :param new_data: A dictionary containing new destination data
    :param need_delect: delect all the data in database.txt, the default of this value is false.
    """
    destinations_db = load_destinations_from_file()  # Load existing data
    destinations_db[destination_key] = new_data  # Update or add data

    with open("database.txt", 'w') as file:
        json.dump(destinations_db, file, indent=4)  # Save the updated data
    
    if need_delect:
        with open("database.txt", 'r+') as file:
            file.truncate(0)

# # Tool 4: Travel Places Recommender
@tool
def recommend_destinations(preferences: dict) -> str:
    """
    Recommend destinations based on user preferences.
    
    :param preferences: A dictionary of user preferences, including travel style, budget, etc.
    :return: A JSON string of recommended destinations
    """
    file_path = 'database.txt'
    destinations_db = load_destinations_from_file()  # Load data from file
    candidates = []

    for dest_id, dest_info in destinations_db.items():
        score = calculate_match_score(dest_info, preferences)  # Calculate match score
        if score > 0.3:  # Threshold
            candidates.append({
                "destination": dest_id,
                "name": dest_info["name"],
                "match_score": round(score, 2),
                "type": dest_info["type"],
                "budget_level": dest_info["budget_level"],
                "highlights": dest_info["highlights"][:3],  # Show top 3 highlights
                "best_season": dest_info["best_season"],
                "reason": f"Matches your {preferences.get('style', 'travel')} preference with {dest_info['budget_level']} budget"
            })

    return json.dumps(sorted(candidates, key=lambda x: x["match_score"], reverse=True)[:3])

# Load destination data from the specified text file.
def load_destinations_from_file() -> dict:
    try:
        with open("database.txt", 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        return {}  # Return an empty dictionary if the file does not exist
    except json.JSONDecodeError:
        print("Error decoding JSON from the file.")
        return {}

def calculate_match_score(dest_info: dict, preferences: dict) -> float:
    """Calculate how well a destination matches user preferences."""
    score = 0.0
    try:
        # Style matching (40%)
        if preferences.get('style') and dest_info['type'] == preferences['style']:
            score += 0.4

        # Budget matching (30%)
        budget_mapping = {"low": 0.3, "medium": 0.3, "high": 0.3}
        if preferences.get('budget') and dest_info['budget_level'] == preferences['budget']:
            score += budget_mapping.get(preferences['budget'], 0.3)

        # Interest matching (30%)
        if preferences.get('interest'):
            user_interests = [interest.strip().lower() for interest in preferences['interest'].split(',')]
            dest_highlights = [highlight.lower() for highlight in dest_info['highlights']]
            
            matches = 0
            for interest in user_interests:
                if any(interest in highlight for highlight in dest_highlights):
                    matches += 1
            
            if user_interests:
                score += (matches / len(user_interests)) * 0.3

        return min(score, 1.0)  # Cap at 1.0
    except KeyError as e:
            print(f"KeyError encountered: {e}. Skipping this destination.")
            return 0.0  # Return zero or appropriate score if there's an error

all_tools = [
        get_user_preference,
        detect_travel_style,
        modify_destination_in_file,
        recommend_destinations,
        show_website
    ]

if __name__ == "__main__":
    print("You enter a wrong command.")
    exit(1)
    