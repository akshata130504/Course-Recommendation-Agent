# Course Recommendation Agent

## Overview

The **Course Recommendation Agent** is an AI-powered application built using **Python** and **Google Gemini**.

It recommends a personalized learning path for students based on their background, existing skills, and career goals.

The agent uses Google Gemini to generate intelligent recommendations while following a predefined course catalogue.

---

## Features

- Personalized course recommendations
- Uses Google Gemini AI
- Supports manual student input
- Supports sample student profiles
- Saves recommendations as JSON
- Simple command-line interface (CLI)

---

## Technologies Used

- Python
- Google Gemini API
- python-dotenv
- JSON

---

## Project Structure

```text
CourseRecommendationAgent/
│
├── app.py
├── course_catalog.json
├── sample_profiles.json
├── requirements.txt
├── README.md
├── .gitignore
├── .env
└── output/
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/CourseRecommendationAgent.git
cd CourseRecommendationAgent
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```env
GEMINI_API_KEY=YOUR_API_KEY
```

Replace `YOUR_API_KEY` with your Google Gemini API key.

---

## Run the Application

```bash
python app.py
```

---

## Input

The application provides two options:

1. Enter student details manually
2. Load one of the sample student profiles

For manual input, provide:

- Student Name
- Background
- Known Skills
- Career Goal

---

## Output

The application generates:

- Ordered learning path
- Course prerequisites
- Difficulty level
- Estimated duration
- Reason for each recommendation
- Motivational tip

The recommendation is also saved in:

```text
output/recommendation.json
```

---

## Sample Student Profiles

- Java Backend Developer
- AI Engineer
- Data Analyst
- Frontend Developer

---

## Trade-offs

- Uses Google Gemini API, so an internet connection is required.
- Recommendations depend on the AI model response.
- Current version supports a command-line interface (CLI) only.

---

## Future Improvements

- Web interface using Flask
- Database support
- PDF report generation
- User authentication
- More detailed course catalogue
- Course progress tracking
- Personalized skill-gap analysis

---

## Author

**Akshata T. Rathod**
