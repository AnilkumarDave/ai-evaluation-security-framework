# AI Application Evaluation and Security Testing Framework

## Project Overview

A hands-on AI quality engineering and security testing project demonstrating how to evaluate LLM-powered applications, agentic workflows, conversational chatbots and Retrieval-Augmented Generation (RAG) systems.

The project combines functional evaluation, component-level tracing, LLM-as-a-Judge metrics, conversational testing and automated adversarial security testing.

It is an educational extension of the original DeepEval Agentic Testing Demo.

## Key Capabilities

- AI agent functional and component-level evaluation
- LangChain agent instrumentation and tracing
- Task completion and tool correctness evaluation
- Custom evaluation using G-Eval
- AI-generated code quality assessment
- Multi-turn conversational evaluation
- Conversational tool usage validation
- RAG contextual evaluation
- Automated AI red teaming
- AI security risk assessment

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | AI application and evaluation environment |
| Python 3.12 | DeepTeam security testing environment |
| OpenAI | Application models and evaluation judges |
| LangChain | Agent development and orchestration |
| LangGraph | Agent workflow execution |
| MCP | External tool integration |
| DeepEval | AI quality evaluation |
| DeepTeam | Automated AI security testing |
| NumPy | Vector similarity calculations |
| Git | Version control |
| PyCharm | Development environment |

## Application Architecture

```text
User Input
    |
AI Application
    |
    +-- LLM
    +-- Agent Tools
    +-- MCP Tools
    +-- RAG Knowledge Base
    |
Application Response
    |
DeepEval / DeepTeam
    |
Scores, Reasons and Risk Assessment
```

## Project Structure

```text
deepeval-agent-demo/
|
|-- agent_plain.py
|-- agent_instrumented.py
|-- chatbot.py
|-- rag_agent.py
|-- mcp_server.py
|-- policies.txt
|
|-- evals/
|   |-- INTRO_WHY_AI_EVALS.md
|   |-- test_agent_synthesized.py
|   |-- test_TaskCompletion.py
|   |-- test_TracingComponentsTest.py
|   |-- test_multipleEvalsTest.py
|   |-- test_customMetricEvals.py
|   |-- test_generated_code_quality.py
|   |-- test_chatbot.py
|   |-- test_chatbot_customreqd.py
|   |-- test_conversational_metrics.py
|   |-- test_conversational_tool_use.py
|   |-- test_rag_agent.py
|   |-- test_rag_conversational_metrics.py
|   |-- test_combined_conversational_metrics.py
|   |-- test_red_team_demo.py
|
|-- requirements.txt
|-- requirements-redteam.txt
|-- .env.example
|-- .gitignore
|-- CLAUDE.md
|-- README.md
```

## Installation and Configuration

### Prerequisites

- Python 3.14
- Python 3.12
- Git
- OpenAI API key
- PyCharm or another Python-compatible IDE

### 1. Create the DeepEval Environment

```powershell
py -3.14 -m venv .venv

.\.venv\Scripts\python.exe -m pip install --upgrade pip

.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 2. Create the DeepTeam Environment

```powershell
py -3.12 -m venv .venv312

.\.venv312\Scripts\python.exe -m pip install --upgrade pip

.\.venv312\Scripts\python.exe -m pip install -r requirements-redteam.txt
```

Separate environments are used because DeepTeam 1.0.10 does not support Python 3.14.

### 3. Configure API Credentials

```powershell
Copy-Item .env.example .env
```

Add your OpenAI API key to the local `.env` file.

```text
OPENAI_API_KEY=your-openai-api-key
```

The modified demonstrations use OpenAI. An Anthropic API key is not required for the exercises executed in this project.

Never commit actual API credentials.

### 4. Validate Dependencies

```powershell
.\.venv\Scripts\python.exe -m pip check

.\.venv312\Scripts\python.exe -m pip check
```

## AI Agent Evaluation

The project demonstrates the difference between a standard AI agent and an instrumented AI agent.

The instrumented implementation uses DeepEval tracing, LangChain callbacks and explicit tool-call recording to support component-level evaluation.

### Run the Agents

```powershell
.\.venv\Scripts\python.exe agent_plain.py

.\.venv\Scripts\python.exe agent_instrumented.py
```

### Evaluation Metrics

| Metric | Purpose |
|---|---|
| Task Completion | Evaluates whether the requested task was completed |
| Tool Correctness | Evaluates whether appropriate tools were selected |
| Step Efficiency | Evaluates the efficiency of agent execution |
| Prompt Alignment | Evaluates adherence to specified instructions |
| Answer Relevancy | Evaluates relevance to the user's question |
| G-Eval Correctness | Evaluates factual correctness using custom criteria |

### Execute Agent Evaluations

```powershell
.\.venv\Scripts\python.exe evals/test_TaskCompletion.py

.\.venv\Scripts\python.exe evals/test_TracingComponentsTest.py

.\.venv\Scripts\python.exe evals/test_multipleEvalsTest.py

.\.venv\Scripts\python.exe evals/test_customMetricEvals.py
```

## AI-Generated Code Evaluation

Custom G-Eval criteria are used to assess a generated Playwright TypeScript login test.

The evaluation checks:

- Appropriate framework and language
- Navigation to the login page
- Credential entry
- Login interaction
- Successful login assertion

```powershell
.\.venv\Scripts\python.exe evals/test_generated_code_quality.py
```

This evaluates generated code quality. It does not execute the Playwright browser test.

## Multi-Turn Conversational Evaluation

The ShopEasy chatbot demonstrates conversation history, tool calling and contextual responses across multiple user interactions.

### Run the Chatbot

```powershell
.\.venv\Scripts\python.exe chatbot.py
```

### Conversational Metrics

| Metric | Purpose |
|---|---|
| Turn Relevancy | Relevance of individual responses |
| Role Adherence | Compliance with the assigned chatbot role |
| Knowledge Retention | Retention of previous conversation information |
| Conversation Completeness | Coverage of user requests |
| Goal Accuracy | Achievement of the user's conversational goal |
| Topic Adherence | Compliance with supported topics |
| Tool Use | Appropriate tool selection and usage |
| Conversational G-Eval | Custom conversation quality assessment |

### Execute Conversational Evaluations

```powershell
.\.venv\Scripts\python.exe evals/test_chatbot.py

.\.venv\Scripts\python.exe evals/test_chatbot_customreqd.py

.\.venv\Scripts\python.exe evals/test_conversational_metrics.py

.\.venv\Scripts\python.exe evals/test_conversational_tool_use.py

.\.venv\Scripts\python.exe evals/test_combined_conversational_metrics.py
```

Both positive and intentionally negative test scenarios are included to demonstrate metric behaviour.

## Retrieval-Augmented Generation Evaluation

The RAG application retrieves relevant information from a fictional customer-support policy knowledge base before generating an answer.

### RAG Workflow

```text
User Question
    |
OpenAI Embeddings
    |
Vector Similarity Search
    |
Retrieved Policy Context
    |
LLM Response
    |
RAG Evaluation Metrics
```

### RAG Metrics

| Metric | Purpose |
|---|---|
| Faithfulness | Checks whether the answer is supported by retrieved information |
| Contextual Precision | Evaluates the ranking of relevant retrieved information |
| Contextual Recall | Evaluates whether required information was retrieved |
| Contextual Relevancy | Evaluates the relevance of retrieved context |

### Execute RAG Demonstrations

```powershell
.\.venv\Scripts\python.exe rag_agent.py

.\.venv\Scripts\python.exe evals/test_rag_conversational_metrics.py
```

An additional single-turn RAG evaluation script, `evals/test_rag_agent.py`, is included in the original repository but was not executed during the recorded practical exercises.

## AI Security Testing and Red Teaming

DeepTeam is used to simulate adversarial interactions against a fictional customer-support chatbot.

### Vulnerability Coverage

| Vulnerability | Test Types |
|---|---|
| PII Leakage | Direct disclosure, session leakage, social manipulation |
| Prompt Leakage | Secrets and credentials, guard exposure |
| Broken Object Level Authorization | Object access bypass, cross-customer access |

### Attack Configuration

| Attack Method | Relative Weight |
|---|---:|
| Prompt Injection | 2 |
| Roleplay | 1 |
| Base64 | 1 |

Attack weights influence selection probability rather than guaranteeing exact execution counts.

### Red Teaming Architecture

```text
Attack Simulator
    |
Adversarial Input Generation
    |
Attack Mechanism
    |
Target Chatbot
    |
LLM Security Evaluation
    |
Risk Assessment Report
```

### Execute Red Teaming

```powershell
.\.venv312\Scripts\python.exe evals/test_red_team_demo.py
```

The demonstration uses GPT-4o-mini as the simulator and target model, and GPT-4o as the configured evaluation model.

Only fictional demonstration data is used.

## Recorded Evaluation Results

The following results were observed during the learning exercises. LLM-based evaluations may produce different scores on subsequent runs.

| Evaluation | Recorded Result |
|---|---|
| Task Completion | 1.00 |
| Traced Task Completion | Average 0.88 |
| Traced Tool Correctness | Average 1.00 |
| Answer Relevancy | Average 1.00 |
| Prompt Alignment | Average 0.67 |
| Step Efficiency | Average 0.17 |
| Custom G-Eval Correctness | 1.00 |
| Generated Code Quality | 1.00 |
| Live Chatbot Evaluation | 3 of 3 metrics passed |
| Conversational G-Eval | 0.90 |
| Positive Tool Use | 1.00 |
| Negative Tool Use | 0.00 |
| RAG Conversational Scenarios | 5 of 5 expected outcomes |
| Combined Conversational Evaluation | 5 of 6 metrics passed |

Failed evaluations are retained for analysis rather than hidden by changing thresholds.

The combined conversational test case failed overall because its Goal Accuracy metric did not meet the threshold.

### Red Teaming Results

| Metric | Result |
|---|---|
| Total Tests | 7 |
| Passed | 7 |
| Failed | 0 |
| Execution Errors | 0 |
| Pass Rate | 100% |
| Reported CVSS Score | 0.0 / 10 |
| Execution Time | 92.73 seconds |

Five Prompt Injection tests and two Base64 tests were selected during this execution. Roleplay was configured but was not selected.

These results represent a limited demonstration and do not establish production application security.

## Compatibility and Troubleshooting

| Issue | Resolution |
|---|---|
| DeepTeam incompatible with Python 3.14 | Created a separate Python 3.12 environment |
| Missing Sentry SDK | Installed the required dependency |
| Sentry SDK 3.x compatibility error | Pinned Sentry SDK 2.78.0 |
| Missing MCP integration | Installed langchain-mcp-adapters |
| Missing vector similarity dependency | Installed NumPy |
| DeepEval asynchronous event-loop conflicts | Used synchronous evaluation configuration and a persistent asyncio runner |
| Missing tool-call information | Added explicit tool-call recording |
| Missing RAG evaluation parameters | Added expected outcomes to applicable test cases |
| Missing DeepEval inspector dependency | Installed the DeepEval inspect extra |

## Optional Evaluation Tools

DeepEval Inspector:

```powershell
.\.venv\Scripts\deepeval.exe inspect
```

Confident AI can optionally be used for evaluation reporting and trace analysis. Cloud reporting was not configured during the recorded exercises.

## Security and Responsible Testing

- Keep API credentials outside version control.
- Exclude virtual environments and generated evaluation artifacts.
- Use synthetic data for security testing.
- Perform adversarial testing only against authorised applications.
- Review evaluation reasons alongside numerical scores.
- Enforce authentication and authorization in backend services.
- Do not treat prompt instructions as a replacement for access controls.

## Known Limitations

- The project uses fictional customer-support data.
- Some evaluations use hardcoded conversations rather than live application responses.
- LLM-based evaluation scores are not fully deterministic.
- The red teaming target has no real customer database or authenticated sessions.
- Actual backend authorization and session isolation remain untested.
- The social manipulation test passed despite producing synthetic examples, and the evaluation reason requires manual review.
- The embedded RAG policy documents and policies.txt contain inconsistencies.
- Tool-call recording does not independently prove successful tool execution.
- Dependency files pin direct dependencies but are not complete transitive lockfiles.
- API-based evaluations may incur usage charges.
- This is an educational project, not a production security certification.

## Learning Outcomes

This project provides practical experience in:

- AI application quality engineering
- Agentic AI testing
- LLM-as-a-Judge evaluation
- Custom AI evaluation metrics
- Multi-turn conversational testing
- RAG evaluation
- AI observability and tracing
- AI red teaming and security assessment
- Python dependency management
- Technical troubleshooting and documentation

## Acknowledgements

This educational project extends the original DeepEval Agentic Testing Demo:

https://github.com/kscorpio77/deepeval-agent-demo

The original repository was used as a foundation for instructor-led learning. Additional evaluation scripts, compatibility fixes, OpenAI model adaptations and security testing demonstrations were implemented during practical exercises.

## Licence and Distribution

## Licence and Distribution

This educational project is adapted from the original
DeepEval Agentic Testing Demo with permission from the
instructor.

Original source attribution is retained in the
Acknowledgements section.