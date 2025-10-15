# 🤖 Test OpenAI Responses

This project demonstrates how to **test AI model responses** (using OpenAI’s API) with **Python + Pytest** — great for **QA Automation of Generative AI** systems.

The tests verify that AI-generated responses include certain expected keywords, using either **live API calls** or **mock responses** for offline mode.

---

## 🧩 Project Overview

- **Language:** Python 3.9+
- **Framework:** Pytest
- **API:** OpenAI (Chat Completions endpoint)
- **Mode:** Can run with real API or offline mock mode

---
2️⃣ Create a virtual environment

Windows (PowerShell):

python -m venv venv
venv\Scripts\activate


Mac / Linux (bash or zsh):

python3 -m venv venv
source venv/bin/activate

3️⃣ Install dependencies
pip install -r requirements.txt

🔑 Set Your OpenAI API Key

The tests can connect to OpenAI’s real API if you provide your key.

🪟 Windows (CMD or PowerShell)
setx OPENAI_API_KEY "sk-your-key-here"


Then restart your terminal or IntelliJ.

🍎 macOS / 🐧 Linux

Add this line to your ~/.bashrc or ~/.zshrc:

export OPENAI_API_KEY="sk-your-key-here"


Then reload:

source ~/.bashrc


You can verify it’s set with:

echo $OPENAI_API_KEY

🧪 Running the Tests

Inside your project directory:

pytest -v

Switch between modes

In tests/test_genai_responses.py:

USE_REAL_API = True   # run live with OpenAI
# USE_REAL_API = False  # run in offline mock mode

🧠 Example Output
🧠 Prompt: Explain QA vs QC
💬 Response: QA focuses on process quality; QC focuses on product quality.
✅ Keywords found: ['QA', 'QC', 'testing']

🧠 Prompt: List 3 benefits of CI/CD pipelines
💬 Response: Automation, faster deployments, improved reliability.
✅ Keywords found: ['CI/CD', 'automation', 'deployment']
