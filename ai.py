import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load variables from the .env file
load_dotenv()

# Initialize the Gemini client (it automatically detects GEMINI_API_KEY)
client = genai.Client(
    http_options=types.HttpOptions(
        api_version="v1beta",
        timeout=60000,
        retry_options=types.HttpRetryOptions(
            attempts=3,
            initial_delay=2,
            exp_base=2
        )
    )
)

def analyze_resume(resume_text, user_goal):
    # We explicitly tell Gemini what format to return the data in so it matches our dashboard
    prompt = f"""
    You are a Senior Software Engineer and Hiring Manager.
    Evaluate the resume based on the user's goal: {user_goal}
    
    Strict rules:
    - Extract only relevant skills for this goal.
    - Remove irrelevant tools (e.g., Excel for backend).
    - Identify real gaps. Generate a roadmap only for missing fields.
    - Make the output different based on the specific goal.
    - Return ONLY valid JSON matching the exact structure below.
    
    Expected JSON Structure:
    {{
      "skills": ["skill 1", "skill 2"],
      "missing_skills": ["missing 1", "missing 2"],
      "roadmap": ["step 1", "step 2"],
      "interview_questions": ["question 1", "question 2"]
    }}
    
    Resume Text:
    {resume_text}
    """
    
    try:
        response = client.models.generate_content(
            model='gemini-3.5-flash-lite',
            contents=prompt,
            config=types.GenerateContentConfig(
                response_mime_type="application/json",
                temperature=0.3
            )
        )
        
        
        result_dict = json.loads(response.text)
        return result_dict
        
    except Exception as e:
        return {
            "skills": [],
            "missing_skills": [],
            "roadmap": [],
            "interview_questions": [],
            "error": f"AI Error: {str(e)}"
        }