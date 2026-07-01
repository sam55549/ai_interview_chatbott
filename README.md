
# 🤖 AI Interview Coach & ATS Resume Analyzer

An AI-powered interview preparation platform that helps users practice interviews, receive personalized coaching, and analyze resumes for ATS compatibility using Retrieval-Augmented Generation (RAG) and Large Language Models (LLMs).

🌐 **Live Demo:** https://aiinterviewchatbott-production.up.railway.app

---

## 📌 About the Project

AI Interview Coach & ATS Resume Analyzer is a Generative AI application designed to help job seekers improve their interview performance and optimize their resumes.

The application uses Retrieval-Augmented Generation (RAG) to provide context-aware interview coaching and includes an ATS Resume Analyzer that evaluates resumes uploaded in PDF and DOCX formats.

---

## ✨ Features

### 🎤 AI Interview Coach
- Practice technical and HR interview questions
- AI-powered interview guidance
- Context-aware responses using RAG
- Adjustable response temperature
- Customizable response length

### 📄 ATS Resume Analyzer
- Upload PDF resumes
- Upload DOCX resumes
- Extract resume content
- Analyze ATS compatibility
- Receive resume improvement suggestions

### 🧠 AI & RAG
- Semantic document retrieval
- Context-aware response generation
- Vector search using FAISS
- Hugging Face LLM integration

### ☁️ Deployment
- Dockerized application
- Railway deployment
- GitHub integration

---

# 🛠️ Tech Stack

### Languages
- Python

### Framework
- Streamlit

### AI / GenAI
- Hugging Face Inference API
- Retrieval-Augmented Generation (RAG)
- Sentence Transformers

### Vector Database
- FAISS

### Resume Parsing
- PyPDF2
- python-docx

### Deployment
- Docker
- Railway

### Version Control
- Git
- GitHub

---

# 📂 Project Structure

```text
AI_Interview_Coach/
│
├── ats/
├── rag/
├── data/
├── app.py
├── Dockerfile
├── requirements.txt
├── .env.example
└── README.md
```

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/AI_Interview_Coach.git
```

Move into the project

```bash
cd AI_Interview_Coach
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the virtual environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file and add:

```env
HF_TOKEN=your_huggingface_token
HF_MODEL=meta-llama/Llama-3.1-8B-Instruct
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 🐳 Docker

Build the Docker image

```bash
docker build -t ai-interview-coach .
```

Run the container

```bash
docker run -p 8501:8501 ai-interview-coach
```

---

# ☁️ Live Demo

**Railway Deployment**

https://aiinterviewchatbott-production.up.railway.app

---

# 📸 Screenshots

### Home Page

_Add screenshot here_

### AI Interview Coach

_Add screenshot here_

### ATS Resume Analyzer

_Add screenshot here_

---

# 📚 Key Highlights

- AI-powered interview preparation
- Retrieval-Augmented Generation (RAG)
- Resume ATS analysis
- Semantic search using FAISS
- PDF & DOCX resume support
- Docker containerization
- Railway cloud deployment
- Hugging Face Inference API integration

---

# 🚀 Future Enhancements

- User authentication
- Interview history
- PostgreSQL database
- Voice-based mock interviews
- Performance dashboard
- Resume comparison
- Export interview reports

---

# 👩‍💻 Author

**Samyuktha**

B.Tech Artificial Intelligence & Data Science

### Interests
- Generative AI
- Machine Learning
- Natural Language Processing
- Computer Vision
- Cloud AI

**GitHub:** https://github.com/YOUR_USERNAME

**LinkedIn:** https://linkedin.com/in/YOUR_PROFILE

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.

