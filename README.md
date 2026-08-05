# 🚀 AI Career Copilot

A smart, full-stack web application that leverages Google's Gemini AI to analyze your resume against your target job role. It instantly identifies skill gaps, generates a customized learning roadmap, and provides tailored interview questions to help you land your dream job.

## ✨ Features
* **Secure Authentication:** User signup, login, and session management using Flask and SQLAlchemy.
* **Resume Parsing:** Automatically extracts text from uploaded PDF resumes using PyPDF2.
* **AI Analysis:** Integrates with the `gemini-flash-latest` model to process resume data alongside a target job title.
* **Actionable Insights:** Outputs a structured JSON report detailing current skills, missing skills, a step-by-step roadmap, and potential interview questions.
* **History Dashboard:** Saves all previous resume analyses to a local SQLite database so users can track their progress over time.

## 📸 Screenshots

**User Authentication (Login & Signup)**
<p align="center">
  <img src="screenshots/Screenshot 2026-08-05 180934.png" width="45%">
  &nbsp; &nbsp;
  <img src="screenshots/Screenshot 2026-08-05 181028.png" width="45%">
</p>

**Dashboard & Resume Upload**
<p align="center">
  <img src="screenshots/Screenshot 2026-08-05 181113.png" width="90%">
</p>

**AI Generated Career Roadmap & Interview Prep**
<p align="center">
  <img src="screenshots/Screenshot 2026-08-05 181326.png" width="90%">
</p>

**User History Tracking**
<p align="center">
  <img src="screenshots/Screenshot 2026-08-05 181348.png" width="90%">
</p>

## 🛠️ Tech Stack
* **Backend:** Python, Flask
* **Database:** SQLite, SQLAlchemy (ORM)
* **AI Integration:** Google Generative AI API (Gemini)
* **Frontend:** HTML5, CSS3, Jinja2 Templating
* **Libraries:** PyPDF2, python-dotenv

## 🚀 Getting Started

### Prerequisites
Make sure you have Python 3.8+ installed on your machine. You will also need a free API key from Google AI Studio.

### Installation

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Its-Souvik/AI_Career_Copilot.git](https://github.com/Its-Souvik/AI_Career_Copilot.git)
   cd AI_Career_Copilot