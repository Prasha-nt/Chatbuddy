# 🤖 ChatBuddy

Welcome to **ChatBuddy** – a friendly, streaming chatbot app built with **LangChain** and **Streamlit**!  

This project demonstrates how to build an interactive chatbot that **remembers previous messages** and **streams responses in real time**. It's perfect for learning about conversational AI, streaming generation, and deploying LLM-powered apps with an easy-to-use interface.

---

## 👩‍💻 Built By

**Prashant Gupta** – passionate developer and builder of this project.  

---

## 🚀 Features

- 🧠 **Chat history memory**: The bot remembers the conversation context.
- ⏩ **Real-time streaming**: See responses as they’re generated.
- 🌐 **Clean Streamlit UI**: Simple, accessible, and easy to customize.

---

## 📦 Usage

### 1️⃣ Clone the repository
```bash
git clone https://github.com/Prasha-nt/Chatbuddy.git
cd Chatbuddy
```

### 2️⃣ Create and activate a virtual environment
```bash
python -m venv venv
# On Windows (PowerShell):
.\venv\Scripts\activate
# On Windows (Command Prompt):
.\venv\Scripts\activate.bat
# On macOS/Linux:
source venv/bin/activate
```

### 3️⃣ Install the dependencies
```bash
pip install streamlit langchain-openai python-dotenv
```

### 4️⃣ Set up environment variables
Create a `.env` file in the root of the project directory and add your OpenAI API key:
```env
OPENAI_API_KEY=your_actual_api_key_here
```

### 5️⃣ Run the application
```bash
streamlit run app.py
```
