# 🤖 Autonomous AI Agent: ReAct Architecture & Tool Calling

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/Framework-LangChain-green?logo=chainlink&logoColor=white)
![OpenAI](https://img.shields.io/badge/LLM-OpenAI-black?logo=openai&logoColor=white)

## 📌 Project Overview
A highly modular, autonomous AI agent built leveraging the ReAct (Reasoning and Acting) framework. This project demonstrates the transition from standard conversational LLMs to dynamic, goal-oriented systems capable of utilizing external tools, APIs, and logical reasoning steps to solve complex, multi-tiered user queries.

## 🧠 Technical Architecture

This intelligent agent breaks down overarching prompts into manageable execution steps:

1. **Prompt Parsing & Intent Recognition:**
   * Analyzes user inputs to determine the required sequence of actions.
2. **Tool-Calling Integration:**
   * Equipped with custom functions (tools) that allow the LLM to interact with external environments (e.g., calculators, search APIs, or custom databases).
3. **ReAct Loop Execution:**
   * The agent enters a loop of Thought -> Action -> Observation, continuously evaluating the output of its tools until a definitive final answer is formulated.

## 📂 Repository Structure

```text
├── src/
│   └── agente.py               # Core agent logic and tool definitions
├── .gitignore                  # Security and environment isolation
├── requirements.txt            # System dependencies
└── README.md                   # Project documentation

```

## ⚙️ Setup & Execution

1. **Clone the repository:**

```bash
   git clone [https://github.com/DBHRN/autonomous-react-agent.git](https://github.com/DBHRN/autonomous-react-agent.git)
   cd autonomous-react-agent

```

2. **Environment Configuration:**
Create a `.env` file in the root directory with your LLM provider key:

```text
   OPENAI_API_KEY=your_openai_key

```

3. **Install Dependencies:**

```bash
   pip install -r requirements.txt

```

4. **Run the Agent:**
Execute the core script to initialize the interactive agent loop:

```bash
   python src/agente.py

```

## 🚀 Key Learnings & Engineering Focus

* Implementation of the ReAct prompting strategy to enhance deterministic outcomes.
* Binding custom Python functions to LLMs via LangChain's tool-calling APIs.
* Designing stateful execution loops for autonomous problem-solving.