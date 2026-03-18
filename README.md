# 🧠 AI Resume-Aware Technical Interview Simulator

> 🚀 Simulates real-world adaptive technical interviews using AI

An intelligent, adaptive interview system that generates personalized technical questions from a candidate’s resume, evaluates responses using LLMs, identifies weak areas, and dynamically adapts subsequent questions.

---

## 💡 Why This Project?

Traditional interview preparation is static and generic.

This system introduces:

* Personalized questioning based on resume content
* Real-time adaptive difficulty adjustment
* AI-driven evaluation and feedback

👉 It simulates a **real interviewer experience**, not just question practice.

---

## 🚀 Overview

This project simulates a real technical interview by:

* Extracting skills from a resume using LLMs
* Generating relevant technical questions
* Evaluating answers with structured scoring and feedback
* Identifying weak topics
* Adapting follow-up questions based on performance

---

## ✨ Key Features

### 📄 Resume-Aware Question Generation

* Parses resume (`resume.txt`)
* Extracts key technical topics using LLM
* Generates domain-specific interview questions

---

### 🧠 LLM-Based Answer Evaluation

Each response is evaluated using an LLM with:

* **Score (0–10)**
* **Detailed feedback**
* **Weak topic identification**

---

### 🔄 Adaptive Multi-Round Interview

#### 🟢 Round 1

* General questions from resume topics
* Performance tracking

#### 🟡 Round 2

* Focused questions on weakest topic
* Dynamic difficulty adjustment:

  * **0–4 → Easy**
  * **5–7 → Medium**
  * **8–10 → Hard**

---

### 🧬 Resume Fingerprinting

* Uses **SHA-256 hashing**
* Generates unique `resume_id`
* Prevents data mixing across resumes
* Enables future progress tracking

---

### 📊 Session-Based Tracking

* Unique `session_id` for each run
* Tracks:

  * Questions
  * Scores
  * Feedback
  * Weak areas

---

### 🧠 Topic Normalization (LLM-Based)

* Maps weak areas to closest resume topics
* Ensures consistent adaptive logic across domains

---

### 🛡️ Robust Error Handling

* Retry mechanism for API failures
* Safe JSON parsing from LLM outputs
* Graceful fallback handling
* Prevents runtime crashes

---

### 🧪 Input Validation

* Detects empty / low-effort answers
* Assigns:

  * Score = 0
  * Proper feedback
* Avoids misleading evaluations

---

## 🗃️ Database Design (SQLite)

**Table: `results`**

| Column     | Description                 |
| ---------- | --------------------------- |
| id         | Auto-increment primary key  |
| resume_id  | Hash of resume              |
| session_id | Unique interview session ID |
| question   | Asked question              |
| score      | Evaluation score (0–10)     |
| weak_area  | Normalized topic            |
| feedback   | LLM-generated feedback      |

---

## 🧩 System Architecture

```
Resume Input
     ↓
Topic Extraction (LLM)
     ↓
Round 1 Interview
     ↓
Evaluation + Storage
     ↓
Weak Topic Detection
     ↓
Adaptive Round 2
     ↓
Final Summary & Analytics
```

---

## 🛠️ Tech Stack

* **Python**
* **Groq API (LLM)**
* **SQLite**
* **Regex & JSON Parsing**
* **SHA-256 Hashing**

---

## 📂 Project Structure

```
ai_interview_agent/
│
├── main.py
├── llm.py
├── config.py
├── resume.py
├── evaluation.py
├── interview_engine.py
├── database.py
├── utils.py
│
├── resume.txt
├── questions.txt
├── README.md
```

---

## 🎥 Demo (Sample Run)

```
📄 Resume Topics: ['Python', 'Data Structures', 'SQL']

🟢 ROUND 1
Q1: Explain hash table collisions.
> Using chaining...

Score: 8  
Feedback: Good explanation with correct concept.  
Weak: Data Structures  

⚠️ Weakest Topic: Data Structures (medium)

🟡 ROUND 2
Focused Q1: Explain open addressing.
```

---

## ⚙️ Setup & Run

### 1️⃣ Set API Key (One-time)

```bash
setx GROQ_API_KEY "your_api_key_here"
```

Restart terminal after this.

---

### 2️⃣ Run the project

```bash
python main.py
```

---

### 3️⃣ Provide input

* Answer questions in terminal
* System evaluates and adapts automatically

---

## 🧪 Example Flow

1. Resume loaded
2. Topics extracted
3. Round 1 interview
4. Weak topic identified
5. Adaptive Round 2
6. Performance summary generated

---

## 🏆 Highlights

* Resume-aware AI interviewing
* Adaptive difficulty system
* LLM-based evaluation pipeline
* Topic normalization using AI
* Session-based analytics
* Production-style modular architecture

---

## 🔮 Future Improvements

* Resume upload (PDF/DOC support)
* Frontend interface (Web UI)
* Multi-round advanced simulation
* Concept coverage tracking
* Performance dashboards
* RAG-based question generation

---

## 📌 Note

Environment variables are used for API keys.
Secrets are excluded using `.gitignore`.

---

## 👨‍💻 Author

Built as part of an AI systems project focusing on adaptive learning and intelligent evaluation systems.
