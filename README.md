# 🤖 Groq Calculator Agent

A simple AI Calculator Agent built using **Python** and the **Groq API**. This project demonstrates **Native Function (Tool) Calling** without using frameworks like LangGraph, CrewAI, or AutoGen.

The AI model decides whether it needs to use the calculator tool. If required, it calls the tool, Python executes it, and the result is sent back to the AI to generate the final response.

---

# 🚀 Features

- Native Function Calling
- Calculator Tool
- Addition
- Subtraction
- Multiplication
- Division
- Error Handling
- Uses Groq API
- No AI Agent Frameworks

---

# 🏗️ Project Architecture

```text
                User
                  │
                  ▼
          Groq LLM (AI Brain)
                  │
      Decides whether a tool is needed
                  │
                  ▼
         Calculator Tool Request
                  │
                  ▼
           Python executes tool
                  │
                  ▼
          Tool returns the result
                  │
                  ▼
        Result sent back to Groq
                  │
                  ▼
         Final Natural Language Answer
```

---

# 📁 Project Structure

```text
calculator-agent/
│
├── app.py
├── tools.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env
└── venv/
```

---

# 🛠 Technologies Used

- Python
- Groq API
- OpenAI Compatible SDK
- Python Dotenv

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/groq-calculator-agent.git
```

---

## 2. Open Project Folder

```bash
cd groq-calculator-agent
```

---

## 3. Create Virtual Environment

```bash
python -m venv venv
```

---

## 4. Activate Virtual Environment

### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

### Windows CMD

```cmd
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 5. Install Required Packages

```bash
pip install -r requirements.txt
```

---

## 6. Create .env File

Create a file named `.env`

Add your Groq API Key

```env
GROQ_API_KEY=your_groq_api_key_here
```

---

## 7. Run the Application

```bash
python app.py
```

---

# 💬 Example

### User

```text
What is 250 multiplied by 40?
```

### AI Tool Request

```text
Tool requested: calculator

Tool input:

{
    "operation":"multiply",
    "number1":250,
    "number2":40
}
```

### Tool Result

```text
10000
```

### Final AI Response

```text
250 multiplied by 40 equals 10,000.
```

---

# 🧠 How It Works

1. User asks a mathematical question.
2. Groq receives the request.
3. Groq decides a calculator tool is required.
4. Groq sends a Function Call.
5. Python executes the calculator tool.
6. The tool returns the result.
7. Python sends the result back to Groq.
8. Groq generates a natural language response.

---

# ▶️ Supported Operations

- Add
- Subtract
- Multiply
- Divide

---

# 🔮 Future Improvements

- Weather Tool
- Date & Time Tool
- Currency Converter
- PDF Reader Tool
- Web Search Tool
- Multi Tool Agent
- Memory
- FastAPI Deployment
- Streamlit UI
- LangGraph Integration

---

# 👨‍💻 Author

**Javed Ahmed**

AI Application Developer | AI Automation Engineer

GitHub:
https://github.com/YOUR_USERNAME

LinkedIn:
https://linkedin.com/in/YOUR_PROFILE

---

# ⭐ Acknowledgement

This project was built as part of my AI Agent learning journey to understand **Native Function Calling** before learning frameworks such as LangGraph, CrewAI, and AutoGen.

---

# 📜 License

This project is licensed under the MIT License.