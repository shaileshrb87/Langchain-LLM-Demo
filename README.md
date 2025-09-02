# LangChain Demo with LLMs 🤖

This is a demo project showing how to integrate **LangChain** with **Ollama** using a simple **Streamlit** app.

## ✨ Features
- Chat UI built in Streamlit
- Run local LLMs via [Ollama](https://ollama.com/)
- Easy model switching (e.g., llama3.2, tinyllama, phi3-mini)

## 🚀 How to Run
```bash
# 1. Clone this repo
git clone https://github.com/<your-username>/Langchian1.git
cd Langchian1

# 2. Create virtual environment
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/Mac
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run app.py
