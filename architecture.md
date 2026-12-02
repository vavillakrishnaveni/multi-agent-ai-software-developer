
# Multi-Agent AI Software Development System

```mermaid
flowchart TD
    A["User Requirement"] --> B["Planner Agent"]
    B --> C["Developer Agent"]
    C --> D["Reviewer Agent"]
    D --> E{"Code Approved?"}
    E -->|No| C
    E -->|Yes| F["Tester Agent"]
    F --> G["Generated Python Project"]
    G --> H["Pytest Unit Tests"]

    I["Gemini API"] -.-> B
    I -.-> C
    I -.-> D

    J["LangGraph Coordinator"] -.-> B
    J -.-> C
    J -.-> D
    J -.-> F
```

## Agent Responsibilities

- **Planner:** Analyzes requirements and creates a development plan.
- **Developer:** Generates Python source files.
- **Reviewer:** Checks syntax, logic, quality and security.
- **Tester:** Generates and validates pytest files.
- **Coordinator:** Orchestrates agents using LangGraph.
