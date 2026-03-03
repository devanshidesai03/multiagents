# 🤖 PolyMind AI

PolyMind AI is a multi-task AI assistant built using CrewAI and OpenRouter.
It demonstrates dynamic task routing where a single intelligent agent can perform multiple specialized tasks based on user selection.

## 🚀 Features

PolyMind AI supports the following capabilities:

### 🛡 Hate Speech Detection

* Detects harmful or offensive content
* Returns structured JSON response
* Provides toxicity scoring and reasoning

### 📚 Book Review Generator

* Generates structured 10-line book reviews
* Covers summary, themes, writing style, and recommendation

### 📘 Vocabulary Assistant

* Provides clear word definitions
* Identifies part of speech
* Generates example sentences
* Returns 5 relevant synonyms

---

## 🧠 Architecture

* **CrewAI** for agent orchestration
* **OpenRouter API** for LLM access
* **Single multi-purpose agent**
* **Dynamic task selection at runtime**
* Structured JSON outputs

Project Structure:

```
polymind-ai/
│
├── main.py        # CLI entry point
├── agents.py      # Agent configuration
├── tasks.py       # Task definitions
├── .env           # API key configuration
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/polymind-ai.git
cd polymind-ai
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
```

Activate:

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Setup

Create a `.env` file:

```
OPENROUTER_API_KEY=your_openrouter_key
OPENROUTER_MODEL=mistralai/mistral-7b-instruct
```

---

## ▶️ Run the Application

```bash
python main.py
```

You will see:

```
Select Task:
1. Hate Speech Detection
2. Book Review
3. Word Meaning & Usage
```

Choose a task and provide input.

---

## 🏗 Example Output

### Hate Speech Detection

```json
{
  "is_hate_speech": false,
  "reason": "The text does not target any protected group.",
  "toxicity_score": 0
}
```

### Vocabulary Task

```json
{
  "definition": "Able to recover quickly from difficulties.",
  "part_of_speech": "Adjective",
  "example_sentence": "She remained resilient despite challenges.",
  "synonyms": ["strong", "adaptable", "tough", "persistent", "flexible"]
}
```

---

## 🎯 Why This Project?

This project demonstrates:

* Agent-based AI architecture
* Prompt engineering
* Structured output generation
* Runtime task routing
* Cost optimization via token control
* Clean modular design

---

## 🌟 Future Improvements

* Convert to FastAPI service
* Add web UI (React frontend)
* Add multi-agent pipeline
* Add logging and monitoring
* Deploy to AWS Lambda
* Add evaluation dataset testing

---

## 📜 License

MIT License

---

Built with ❤️ using CrewAI and OpenRouter.
