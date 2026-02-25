# 🧠 AI Agent for Data Cleaning & Preprocessing

An AI-powered full-stack data quality platform that automatically cleans, analyzes, and improves datasets using:

- ⚡ FastAPI (Backend API)
- 🎨 Streamlit (Interactive Frontend)
- 🐼 Pandas (Rule-based Data Cleaning Engine)
- 🤖 OpenAI GPT (AI Data Quality Analysis)
- 🗄 PostgreSQL (Database Support)

---

## 🚀 Project Overview

Real-world datasets are messy.

This project builds a generic, schema-independent data cleaning pipeline that:

1. Cleans structural data issues using deterministic rules
2. Uses AI to analyze semantic and business-level data quality problems
3. Provides recommendations and quality scoring
4. Supports CSV, Excel, Database queries, and API data

This is not just a script — it is a full-stack AI Data Quality System.

---

## ✨ Features

### 🛠 Rule-Based Cleaning Engine
- Removes duplicate rows
- Handles missing values (numeric + categorical)
- Trims whitespace
- Standardizes casing
- Detects & handles outliers
- Fixes data types automatically
- Works on ANY dataset

### 🤖 AI Data Quality Analysis (GPT-Powered)
The AI layer detects:
- Semantic inconsistencies
- Unrealistic values
- Missing critical fields
- Business logic issues
- Formatting inconsistencies
- Data anomalies

And returns:
- Detected Issues
- Recommended Actions
- Data Quality Score

---

## 🌐 Supported Data Sources

| Source        | Supported |
|--------------|----------|
| CSV          | ✅ |
| Excel        | ✅ |
| PostgreSQL   | ✅ |
| REST APIs    | ✅ |

---

## 🏗 Architecture

User Dataset  
↓  
Rule-Based Cleaning Engine (Pandas)  
↓  
AI Quality Analysis (OpenAI GPT)  
↓  
FastAPI Backend  
↓  
Streamlit Frontend  

Separation of concerns:
- Deterministic cleaning
- AI semantic reasoning
- Presentation layer

---

## 🗂 Project Structure

AI-Agent-For-Data-Cleaning-And-Preprocessing/

- app/
  - app.py (Streamlit Frontend)

- scripts/
  - ai_agent.py (AI analysis logic)
  - data_cleaning.py (Rule-based cleaning engine)
  - data_ingestion.py (Data loading utilities)

- backend.py (FastAPI backend)
- main.py (Local CLI testing)
- requirements.txt
- .env.example
- README.md

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```bash
git clone https://github.com/karanexc/AI-Agent-For-Data-Cleaning-And-Preprocessing.git
cd AI-Agent-For-Data-Cleaning-And-Preprocessing
```

### 2️⃣ Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Setup Environment Variables

Create a `.env` file in the root directory:

```
OPENAI_API_KEY=your_openai_api_key_here
```

Or copy from `.env.example`.

---

## ▶ Running the Application

### Start FastAPI Backend

```bash
uvicorn backend:app --reload
```

Backend runs at:
http://127.0.0.1:8000

---

### Start Streamlit Frontend

```bash
streamlit run app/app.py
```

Frontend runs at:
http://localhost:8501

---

## 🔌 API Endpoints

### Upload CSV / Excel
POST `/clean-data`

### Clean Database Query
POST `/clean-db`

### Clean API Data
POST `/clean-api`

---

## 🧪 Example AI Output

```json
{
  "detected_issues": [
    "Missing city value",
    "Unrealistic age value (150)",
    "Inconsistent department casing"
  ],
  "recommended_actions": [
    "Fill missing city with mode",
    "Correct unrealistic age value",
    "Standardize department names"
  ],
  "data_quality_score": "Medium"
}
```

---

## 📈 Why This Project Matters

This project demonstrates:

- Full-stack integration (FastAPI + Streamlit)
- AI + Data Engineering
- Clean architecture principles
- Schema-agnostic cleaning design
- Real-world data quality automation
- Production-ready project structure

---

## 🚀 Future Improvements

- Docker deployment
- Cloud hosting (Render / AWS)
- Automated column profiling
- Custom rule configuration
- Logging & monitoring
- CI/CD integration
- Role-based access control

---

## 👨‍💻 Author

Karan Mhaswadkar  
AI & Data Science Enthusiast  
MSc AI – University of Kent

---

## 📜 License

MIT License