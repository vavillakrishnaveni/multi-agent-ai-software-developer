# Multi-Agent AI Software Development System

An AI-powered software development system that uses multiple specialized agents to automate the software development lifecycle — from requirement analysis and code generation to code review and test generation.

Built using **Python, LangGraph, and Google Gemini API**.

## Project Overview

This project demonstrates how multiple AI agents can collaborate to develop software applications through an automated workflow.

Instead of relying on a single AI model to perform every task, the system divides software development into specialized responsibilities and coordinates them using LangGraph.

## Architecture

```mermaid
flowchart TD
    A[User Requirement] --> B[Planner Agent]
    B --> C[Developer Agent]
    C --> D[Reviewer Agent]
    D --> E{Approved?}
    E -->|No| C
    E -->|Yes| F[Tester Agent]
    F --> G[Generated Python Project]
    G --> H[Pytest Tests]
```

## AI Agents

| Agent | Responsibility |
|---|---|
| Planner Agent | Analyzes requirements and creates a development plan |
| Developer Agent | Generates complete multi-file Python applications |
| Reviewer Agent | Reviews syntax, logic, code quality and security |
| Tester Agent | Generates and validates pytest test files |
| Coordinator | Orchestrates the agents using LangGraph |

## Key Features

- Multi-agent collaboration and workflow orchestration.
- Gemini-powered software code generation.
- Automatic multi-file project generation.
- AI-powered code review and approval.
- Conditional review and revision workflow.
- Automated pytest test generation.
- Organized project file management.
- Terminal interface using Rich.

## Technology Stack

- **Programming Language:** Python
- **AI Model:** Google Gemini API
- **Agent Orchestration:** LangGraph
- **Testing:** Pytest
- **Terminal Interface:** Rich
- **Environment Management:** python-dotenv

## Project Structure

```text
agent_07_software_developer/
│
├── agents/
│   ├── __init__.py
│   ├── planner.py
│   ├── developer.py
│   ├── reviewer.py
│   ├── tester.py
│   └── coordinator.py
│
├── utils/
│   ├── __init__.py
│   ├── gemini_service.py
│   └── file_manager.py
│
├── workspace/
│   ├── generated_code/
│   └── test_results/
│
├── main.py
├── workflow.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
├── architecture.md
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vavillakrishnaveni/AI-Agent-Projects.git
```

### 2. Navigate to the project

```bash
cd AI-Agent-Projects/agent_07_software_developer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure environment variables

Create a `.env` file using `.env.example`:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_supported_gemini_model
```

Never upload your actual API key or `.env` file to GitHub.

### 6. Run the application

```bash
python main.py
```

Enter a software requirement when prompted. The agents will collaborate to generate and review the requested project.

## Example Requirement

```text
Create a Python calculator application with addition,
subtraction, multiplication, division, and proper error
handling for division by zero. Include separate source
files and pytest unit tests.
```

## Sample Project Results

The system successfully generated a multi-file Python calculator application.

**Generated project highlights:**
- Separate source files for calculator operations.
- Pytest unit test files.
- Input validation and division-by-zero handling.
- Automatically generated project documentation.

**Validation Results:**
- Code review: APPROVED
- Generated files: 10
- Unit tests: 21 PASSED
- Test execution time: 0.34 seconds

## Learning Outcomes

Through this project, I explored:

- Building collaborative AI agent systems.
- Designing multi-agent workflows using LangGraph.
- Integrating Google Gemini into Python applications.
- Automating code generation and review.
- Generating and validating software tests.
- Managing multi-file software projects.

## Future Improvements

- Add execution and debugging of generated applications inside a sandbox.
- Integrate automated test execution into the agent workflow.
- Add support for multiple programming languages.
- Improve code revision using test failure feedback.
- Build a web-based interface for project generation.

## Author

**Vavilla Krishnaveni**

B.Tech – Computer Science and Engineering (AI & ML)

GitHub: https://github.com/vavillakrishnaveni

---

⭐ If you find this project interesting, consider starring the repository!
