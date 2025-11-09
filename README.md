# 🧠 SQLSensei
### Natural Language → SQL → Instant Results on Your Database

Turn plain English into SQL and get instant results on a live MySQL database.  
SQLSensei combines the power of **Flask**, **LangGraph**, and **Hugging Face** to make querying your database effortless and intelligent.

---

## 🚀 Key Features
- 🗄️ Create and connect to a **live MySQL database**
- 🤖 Generate accurate **SQL queries** using an **LLM (Hugging Face)**
- ⚙️ **Execute** them instantly and view results
- 🩺 **Fix errors** automatically if needed
- 📊 Display **results and insights** in a clean, responsive web UI

---

## 🧰 Tech Stack
- **Python (Flask)** – Web Framework  
- **LangGraph / LangChain** – Agentic Reasoning  
- **Hugging Face LLM** – Query Understanding & Generation  
- **MySQL** – Dynamic Database Execution  

---

## 🧠 DataAnalyst Feature
The **DataAnalyst** agent enhances your experience with deeper data insights.  
It provides:

- Natural language → Multi-statement SQL translation (joins, aggregations, CTEs)  
- Schema inspection to suggest relevant columns and tables  
- Safety checks and query validation before execution  
- Smart summaries, trends, and suggested visualizations  
- Export options: CSV / JSON + downloadable charts  

### API Endpoints / Flows
| Endpoint | Description |
|-----------|-------------|
| `POST /nlq` | Generate SQL from natural language |
| `POST /execute` | Execute SQL safely and return results |
| `GET /schema` | Retrieve database schema |
| `POST /analyze` | Analyze results and suggest insights |

### Safety Controls
- Query timeouts and row limits  
- Read-only mode toggle  
- Table whitelisting / blacklisting  

---

## ⚡ Quick Start (Local Setup)
1. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .\.venv\Scripts\activate  # Windows PowerShell
   pip install -r requirements.txt


Set up environment variables
Create a .env file:

MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=yourpass
MYSQL_DB=sqlsensei
HUGGINGFACE_API_KEY=hf_xxx


Start MySQL and create the database

CREATE DATABASE sqlsensei;


Run the Flask app

flask run

🧩 Development Notes

LLM Inference: Uses Hugging Face endpoints or local models for SQL generation

Agents: LangGraph / LangChain orchestrate schema lookup, SQL validation, and execution

Visualizer: Renders results and charts dynamically in the browser

🧱 Next Steps (Backlog)

 Add user authentication and role-based access

 Query sandboxing and cost estimation

 Interactive query builder with table/column suggestions

 Support multiple LLM backends and local models

 Add SQL safety unit tests

 Docker Compose setup (Flask + MySQL)

 CI/CD integration with tests and deployment

🤝 Contributing

We love contributions! To contribute to SQLSensei, please follow these steps:

Fork the repository
Click the Fork button at the top-right of this page on GitHub.

Clone your fork

git clone https://github.com/<your-username>/SQLSensei.git
cd SQLSensei


Create a new branch

git checkout -b feature/your-feature-name


Make your changes and commit

git add .
git commit -m "Add: short description of your change"


Push to your fork

git push origin feature/your-feature-name


Open a Pull Request

Go to your fork on GitHub

Click Compare & pull request

Describe your changes clearly and submit

🧠 Guidelines

Keep commits small and descriptive

Follow the existing code style and structure

Test your changes before submitting

For major changes, open an issue first to discuss your idea

🏷️ Code of Conduct

By contributing, you agree to maintain a respectful and inclusive environment for everyone.

📜 License

This project is licensed under the MIT License
.

🌟 Acknowledgements

LangChain
 / LangGraph

Hugging Face

Flask

MySQL

Made with ❤️ by Srikant Mahanty


---

### ✅ To save this file:
In PowerShell (inside your project folder):
```powershell
@'
# 🧠 SQLSensei
### Natural Language → SQL → Instant Results on Your Database
...
Made with ❤️ by **Srikant Mahanty**
'@ | Set-Content -Path README.md -Encoding UTF8


Then commit & push:

git add README.md
git commit -m "Add full project README with contributing section"
git push
