# 🎓 AI Study Buddy

An AI-powered study companion built with **Streamlit** and **Google Gemini AI** that helps students understand concepts, summarize notes, generate quizzes, create flashcards, and solve academic doubts.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.30+-red.svg)
![Gemini](https://img.shields.io/badge/Google%20Gemini-AI-green.svg)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📖 **Topic Explainer** | Get clear explanations with examples and key points for any topic |
| 📝 **Notes Summarizer** | Upload PDF/TXT files and get concise summaries and exam notes |
| 🧠 **Quiz Generator** | Generate MCQ quizzes with adjustable difficulty and answers |
| 🃏 **Flashcard Generator** | Create interactive flip flashcards for any topic |
| ❓ **Doubt Solver** | Ask any academic question and get structured answers |

### Additional Features

- 💾 Save and view previous study queries
- 📥 Download explanations, summaries, quizzes, and flashcards
- 🎨 Modern dark-themed UI with smooth animations
- 📱 Responsive design

---

## 📁 Project Structure

```
AI_Study_Buddy/
├── app.py                  # Main Streamlit application
├── views/
│   ├── topic_explainer.py  # Topic Explainer page
│   ├── summarizer.py       # Notes Summarizer page
│   ├── quiz_generator.py   # Quiz Generator page
│   ├── flashcards.py       # Flashcard Generator page
│   └── doubt_solver.py     # Doubt Solver page
├── utils/
│   ├── gemini_helper.py    # Gemini API integration
│   ├── pdf_reader.py       # PDF/TXT file reader
│   ├── prompts.py          # AI prompt templates
│   └── db_helper.py        # SQLite database helper
├── data/
│   └── study_history.db    # SQLite database (auto-created)
├── .streamlit/
│   ├── config.toml         # Streamlit theme configuration
│   └── secrets.toml        # API key (create from example)
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

---

## 🚀 Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/ai-study-buddy.git
cd ai-study-buddy
```

### 2. Create a Virtual Environment (recommended)

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Your Gemini API Key

1. Get a free API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create the secrets file:

```bash
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
```

3. Edit `.streamlit/secrets.toml` and replace with your actual API key:

```toml
GEMINI_API_KEY = "your-actual-api-key-here"
```

### 5. Run the Application

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## ☁️ Deploying to Streamlit Cloud

### Step 1: Push to GitHub

Make sure your code is pushed to a GitHub repository. **Do NOT** include your `.streamlit/secrets.toml` file — add it to `.gitignore`.

### Step 2: Deploy on Streamlit Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click **"New app"**
3. Select your repository, branch, and set the main file to `app.py`
4. Click **"Deploy"**

### Step 3: Add Secrets

1. In your deployed app's settings, go to **"Secrets"**
2. Add:

```toml
GEMINI_API_KEY = "your-actual-api-key-here"
```

3. Click **"Save"** — the app will restart with the API key configured.

---

## 🔑 Getting a Gemini API Key

1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Create API key"**
4. Copy the key and add it to your secrets

> **Note:** The free tier provides generous usage limits suitable for personal and educational use.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|-----------|---------|
| [Streamlit](https://streamlit.io/) | Web framework & UI |
| [Google Gemini AI](https://ai.google.dev/) | AI model for all features |
| [SQLite](https://sqlite.org/) | Local database for history |
| [PyPDF2](https://pypdf2.readthedocs.io/) | PDF text extraction |
| [Pandas](https://pandas.pydata.org/) | Data handling |

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🙏 Acknowledgments

- Google Gemini AI for powering the intelligent features
- Streamlit for the amazing web framework
- The open-source community for inspiration

---

<p align="center">
  Made with ❤️ for students everywhere
</p>
# noto
