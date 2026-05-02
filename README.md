# 🛡️ Agentic Code Guard
**Autonomous AI-Driven Security & Logic Auditor**

Agentic Code Guard is a 2026-standard security tool designed to bridge the gap between AI-generated code and production-level security. Unlike traditional static analysis tools that only look for patterns, this system utilizes a **Multi-Agent Orchestration** (LangGraph) and **Reasoning LLMs** (DeepSeek R1) to analyze the *intent* of code, filter false positives, and provide verified security patches.



---

## 🧠 How It Works
The system employs a hierarchical "Team of Agents" to ensure code integrity:

1.  **Scanner Agent:** Executes the open-source `Bandit` security engine to identify syntax-level vulnerabilities (e.g., hardcoded keys, SQL injection patterns).
2.  **Logic Auditor:** Utilizes **DeepSeek R1** to perform a "Reasoning Review." It decides if scanner findings are legitimate threats or false positives and identifies deep logic flaws that pattern-matching misses.
3.  **Patch Architect:** Drafts a secure, production-ready code replacement based on the auditor's findings, implementing best practices like parameterized queries and error handling.



---

## 🛠️ Tech Stack
- **Framework:** [LangGraph](https://github.com/langchain-ai/langgraph) (Python)
- **Model:** [DeepSeek R1](https://ollama.com/library/deepseek-r1) (Reasoning-focused LLM)
- **Orchestration:** LangChain & Ollama
- **Frontend:** Streamlit
- **Security Engine:** Bandit (Open Source)

---

## 🚀 Installation & Setup

Follow these steps to get the Agentic Code Guard running locally on your machine.

### 1. Prerequisites
- **Python:** 3.10 or higher
- **Ollama:** [Download and install Ollama](https://ollama.com/) (to run the local LLM)

### 2. Prepare the Model
Open your terminal (PowerShell or Command Prompt) and pull the reasoning model:
```bash
ollama pull deepseek-r1:8b
```
### 3. Clone the Repository
Open your terminal (PowerShell or Command Prompt) and  clone the repository:
```bash
git clone [https://github.com/HarshKiran20/agentic-code-guard.git](https://github.com/HarshKiran20/agentic-code-guard.git)
cd agentic-code-guard
```
### 4. Setup Virtual Environment
```bash
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```
### 5. Install Dependencies
```bash
pip install -r requirements.txt
```
## 💻 Usage
Launching the Dashboard
The most interactive way to use the tool is through the Streamlit UI:
```bash
streamlit run app.py
```
Running via CLI
To test a specific code snippet directly via terminal:
```bash
python main.py
```

## 🤝 Contributing
This project was built as part of a B.Tech final-year initiative focused on GenAI and Cybersecurity. 
Feel free to fork the repo and submit pull requests for additional language support (Java, JavaScript, C++)!

## Dashboard Look's ike:
Starting Window
<img width="1912" height="1028" alt="image" src="https://github.com/user-attachments/assets/d2e68fb8-933f-4282-bc8a-b6258ec28794" />

Analysis Window (Comparison of Codes)
<img width="1858" height="932" alt="image" src="https://github.com/user-attachments/assets/d77daf94-ee3e-4d3a-aa27-8cef3e8b35d9" />

Final Report
<img width="1759" height="909" alt="image" src="https://github.com/user-attachments/assets/a807db56-7104-4a4f-9c61-1e3f02711a37" />
