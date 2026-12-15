# LLM APIs & Application Development — AI Chat Application

A beginner-friendly project built with **Python, Streamlit and the Groq API**.

## Features
- API authentication through a password field or environment variable
- System, user and assistant message roles
- Multi-turn conversation history
- Custom instructions
- Model, temperature and response-token controls
- Optional JSON response mode
- API error handling
- Token usage tracking
- Export conversation as JSON and clear chat

## 1. Create an API key
Create a Groq API key from the Groq Console. Keep it private. Never upload it to GitHub or share it with anyone.

## 2. Run on Windows
Open PowerShell inside this folder:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Paste your API key into the sidebar when the app opens.

Optional environment variable:
```powershell
$env:GROQ_API_KEY="your_key_here"
streamlit run app.py
```

## 3. Run in Google Colab
Open `LLM_Chat_Colab.ipynb` in Google Colab and run all cells from top to bottom. Enter your API key when prompted. It launches a Gradio chat interface.

## Model
Default model ID: `llama-3.3-70b-versatile`. If unavailable, check the provider's current model list and update the model ID in the app.

## Token and cost management
- Maximum response tokens limits generated output length.
- Previous-message limit controls how much chat history is sent.
- Token usage is shown after each response.
- Token counts are not a currency estimate. Check the provider's current pricing and usage dashboard for actual charges.

## Security
- Never commit API keys, passwords or `.env` files.
- Do not expose your API key in a public deployment.
- `.gitignore` excludes common secret and virtual-environment files.

## Project structure
```text
llm_api_chat_application/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── LLM_Chat_Colab.ipynb
```
