# 🚀 AI Resume Analyzer & Job Matcher

An intelligent, AI-driven platform that bridges the gap between candidates and their dream jobs. Using **Google Gemini AI** and a modular **MCP (Model Context Protocol) Agent** architecture, this tool provides deep semantic matching, ATS optimization, and personalized career growth roadmaps.

---

## ✨ Features

- **📄 Smart PDF Parsing**: High-accuracy text extraction using `pdfplumber`.
- **🎯 AI Match Scoring**: Semantic comparison between resume content and job descriptions.
- **🛠️ MCP Agent Suite**:
    - **ResumeParserAgent**: Extracts structured data (Skills, Experience, Education).
    - **JobDescriptionAgent**: Analyzes JDs for required vs. preferred skills.
    - **MatchScoreAgent**: Calculates ATS scores and hiring recommendations.
    - **SkillGapAgent**: Generates personalized learning roadmaps and certifications.
    - **ATSOptimizationAgent**: Audits technical parseability and keyword density.
- **📊 Interactive Dashboard**: Modern, responsive UI with circular progress visualizations.
- **📂 JSON-Based History**: Transparent, database-free persistence using structured JSON reports.
- **💡 Career Coaching**: AI-generated professional summaries and action-verb upgrades.

---

## 🛠️ Tech Stack

- **Backend**: Python (Flask)
- **AI Engine**: Google Gemini 1.5 Flash
- **PDF Processing**: pdfplumber
- **Data Persistence**: Local JSON Storage (No Database required!)
- **Frontend**: HTML5, CSS3 (Plus Jakarta Sans), Vanilla JavaScript
- **Environment Management**: Python-Dotenv

---

## 📂 Project Structure

```text
ai-resume-analyzer/
├── app.py                  # Flask Application Entry Point
├── routes/
│   ├── analyzer.py         # Analysis & Upload Endpoints
│   └── dashboard.py        # Stats & History Endpoints
├── services/
│   ├── ai_service.py       # Core Gemini API Integration
│   ├── orchestrator.py     # Agent Orchestration Logic
│   ├── parser_agent.py     # Resume Extraction Agent
│   ├── job_agent.py        # JD Analysis Agent
│   ├── match_agent.py      # Comparison & Scoring Agent
│   ├── ats_agent.py        # ATS Compatibility Agent
│   ├── gap_agent.py        # Skill Gap & Roadmap Agent
│   ├── summary_agent.py    # Branding & Summary Agent
│   ├── improvement_agent.py# Career Coaching Agent
│   ├── pdf_service.py      # PDF Utility functions
│   └── db_service.py       # JSON File Storage Service
├── static/                 # CSS, JS, and Assets
├── templates/              # HTML Templates (Index, History)
├── results/                # 📂 Saved JSON Analysis Reports
├── uploads/                # 📂 Temporary Resume Storage
├── tests/                  # Automated Test Suites
├── .env                    # Environment Variables (API Keys)
└── requirements.txt        # Project Dependencies
```

---

## 🚀 Installation & Setup

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-resume-analyzer.git
cd ai-resume-analyzer
```

### 2. Set Up Virtual Environment
```bash
python -m venv venv
# Windows
.\venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_google_gemini_api_key
SECRET_KEY=your_random_secret_key
```

### 5. Run the Application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser.

---

## 📡 API Reference

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/api/upload` | `POST` | Upload PDF and extract text. |
| `/api/analyze` | `POST` | Run full AI analysis pipeline. |
| `/api/dashboard/stats` | `GET` | Fetch high-level usage metrics. |
| `/api/dashboard/history`| `GET` | Retrieve all historical reports. |

---

## 💾 JSON-Based Storage
This project uses a **flat-file JSON system** for data persistence. 
- **Transparency**: Every analysis is saved as a readable `.json` file in the `/results` folder.
- **Portability**: No complex database setup or migrations needed.
- **Performance**: Optimized for individual user history tracking.

---

## 🔮 Future Improvements
- [ ] **Multi-Resume Comparison**: Compare multiple resumes against one JD.
- [ ] **Direct PDF Export**: Download the analysis report as a styled PDF.
- [ ] **LinkedIn Integration**: Auto-import profile data via URL.
- [ ] **Dark Mode**: Add a sleek dark theme for the dashboard.

---

## 📄 License
Distributed under the MIT License. See `LICENSE` for more information.

## 🤝 Contributing
Contributions are welcome! Please open an issue or submit a pull request.

---
Built with ❤️ and Gemini AI.
