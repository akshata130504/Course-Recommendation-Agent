import os
import json
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure Gemini
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Gemini Model
model = genai.GenerativeModel("gemini-2.5-flash")

# Load Course Catalogue
with open("course_catalog.json", "r", encoding="utf-8") as file:
    course_catalog = json.load(file)

print("\n===================================")
print(" COURSE RECOMMENDATION AGENT ")
print("===================================")
print("1. Enter Student Details")
print("2. Load Sample Profile")

choice = input("\nEnter your choice (1/2): ")

# Option 1 - Manual Input
if choice == "1":
    name = input("Enter Student Name: ")
    background = input("Enter Background: ")
    skills = input("Enter Known Skills (comma separated): ")
    goal = input("Enter Career Goal: ")

# Option 2 - Sample Profiles
elif choice == "2":

    with open("sample_profiles.json", "r", encoding="utf-8") as file:
        profiles = json.load(file)

    print("\nAvailable Sample Profiles:\n")

    for i, profile in enumerate(profiles, start=1):
        print(f"{i}. {profile['name']} - {profile['goal']}")

    profile_choice = int(input("\nChoose Profile Number: "))

    if profile_choice < 1 or profile_choice > len(profiles):
        print("Invalid profile selected.")
        exit()

    selected = profiles[profile_choice - 1]

    name = selected["name"]
    background = selected["background"]
    skills = ", ".join(selected["skills"])
    goal = selected["goal"]

    print("\nSample profile loaded successfully!")

else:
    print("Invalid Choice.")
    exit()

# Prompt
prompt = f"""
You are an AI Career Mentor.

Based on the following student profile, recommend an ordered learning path.

Student Name: {name}
Background: {background}
Known Skills: {skills}
Career Goal: {goal}

Available Course Catalogue:
{json.dumps(course_catalog, indent=2)}

Instructions:
1. Recommend the courses in order.
2. Explain why each course is recommended.
3. Mention prerequisites wherever applicable.
4. Mention estimated duration for each course.
5. Mention difficulty level (Beginner/Intermediate/Advanced).
6. Keep explanations simple.
7. End with one motivational tip.
"""

# Generate Response
response = model.generate_content(prompt)

print("\n===================================")
print(" RECOMMENDED LEARNING PATH ")
print("===================================\n")

print(response.text)

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Save Output
output = {
    "student_name": name,
    "background": background,
    "skills": skills,
    "goal": goal,
    "recommendation": response.text
}

with open("output/recommendation.json", "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4)

print("\nRecommendation saved successfully!")
print("Location: output/recommendation.json")