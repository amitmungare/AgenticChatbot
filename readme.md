# LangGraph Agentic AI Chatbot

A stateful AI chatbot application built with **Streamlit**, **LangGraph**, **LangChain**, **Groq**, and **Tavily**. The application provides three modes:

- A basic conversational chatbot
- A chatbot that can search the web using tools
- An AI news summarizer for daily, weekly, or monthly updates

The project also demonstrates how to build and route between multiple LangGraph workflows from a single Streamlit interface.

## Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [How It Works](#how-it-works)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [API Keys](#api-keys)
- [Running the Application](#running-the-application)
- [Using the Application](#using-the-application)
- [Configuration](#configuration)
- [Generated AI News Files](#generated-ai-news-files)
- [Troubleshooting](#troubleshooting)
- [Development Notes](#development-notes)

## Features

### 1. Basic Chatbot

The basic chatbot sends each user prompt and the current LangGraph state to a Groq-hosted language model. It is suitable for general conversation and does not use external tools.

### 2. Chatbot With Web

The web-enabled chatbot binds a Tavily search tool to the selected Groq model. When a response requires current information, the model can invoke the search tool, pass the results back to the model, and return a grounded answer.

The web workflow displays:

- User messages
- Tool-related messages
- Final assistant responses

### 3. AI News

The AI News workflow:

1. Accepts a **Daily**, **Weekly**, or **Monthly** time frame.
2. Uses Tavily to search for recent AI news.
3. Sends the results to the Groq model for summarization.
4. Saves a Markdown summary in the `AINews/` directory.
5. Displays the generated summary in Streamlit.

## Technology Stack

| Component | Technology |
| --- | --- |
| Web interface | Streamlit |
| Agent workflow | LangGraph |
| LLM framework | LangChain |
| Language model provider | Groq |
| Web search | Tavily |
| State management | LangGraph `TypedDict` state with `add_messages` |
| Configuration | Python `configparser` |
| Python package management | `pip` |

The main dependencies are listed in `requirement.txt`:

- `langchain`
- `langgraph`
- `langchain_community`
- `langchain_core`
- `langchain_groq`
- `langchain_openai`
- `faiss-cpu`
- `streamlit`
- `tavily-python`

## How It Works

The application starts from `app.py`, which calls `load_langgraph_agenticai_app()` in `src/langgraphagenticai/main.py`.

```text
app.py
  -> Streamlit UI
  -> Groq model configuration
  -> GraphBuilder
  -> Compiled LangGraph workflow
  -> Streamlit result renderer
```

### State

The shared state is defined in `src/langgraphagenticai/state/state.py`.

```python
class State(TypedDict):
    messages: Annotated[list, add_messages]
```

The `add_messages` reducer ensures that messages are accumulated and passed through each step of a workflow.

### Graph Routing

`GraphBuilder` selects a workflow based on the **Use Case** selected in the sidebar:

- `Basic Chatbot` -> a direct START -> chatbot -> END graph
- `Chatbot With Web` -> START -> chatbot -> tool decision -> tool execution -> chatbot
- `AI News` -> fetch news -> summarize news -> save result -> END

```mermaid
flowchart LR
    UI[Streamlit UI] --> GB[Graph Builder]
    GB --> B[Basic Chatbot Graph]
    GB --> W[Chatbot with Tavily Tools]
    GB --> N[AI News Graph]
    B --> G[Groq LLM]
    W --> G
    W --> T[Tavily Search]
    N --> G
    N --> T
```

## Project Structure

```text
AgenticChatbot/
|-- app.py                                      # Application entry point
|-- requirement.txt                             # Python dependencies
|-- readme.md                                   # Project documentation
|-- AINews/                                     # Generated AI news summaries
|   |-- daily_summary.md
|   `-- weekly_summary.md
|-- src/
|   `-- langgraphagenticai/
|       |-- main.py                             # Application bootstrap
|       |-- LLMs/
|       |   `-- groqllm.py                     # Groq model initialization
|       |-- graph/
|       |   `-- graph_builder.py                # Graph construction and routing
|       |-- nodes/
|       |   |-- basic_chatbot_node.py           # Basic chatbot node
|       |   |-- chatbot_with_tool_node.py       # Tool-enabled chatbot node
|       |   `-- ai_new_node.py                  # AI news fetch/summarize/save nodes
|       |-- state/
|       |   `-- state.py                        # Shared LangGraph state
|       |-- tools/
|       |   `-- search_tool.py                  # Tavily search and ToolNode setup
|       `-- ui/
|           |-- uiconfigfile.py                 # INI configuration loader
|           |-- uiconfigfile.ini                # UI labels, models, and use cases
|           `-- streamlitui/
|               |-- loadui.py                   # Sidebar and input controls
|               `-- display_result.py           # Result rendering
`-- venv/                                       # Optional local virtual environment
```

## Prerequisites

- Python 3.10 or later
- `pip`
- A Groq API key
- A Tavily API key for **Chatbot With Web** and **AI News**

## Installation

Run all commands from the repository root.

### 1. Clone the repository

```bash
git clone https://github.com/amitmungare/AgenticChatbot.git
cd AgenticChatbot
```

### 2. Create and activate a virtual environment

Using `venv`:

```bash
python -m venv venv
source venv/bin/activate
```

On Windows PowerShell:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

The project also supports Conda:

```bash
conda create -p venv python=3.11
conda activate ./venv
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirement.txt
```

## API Keys

The application accepts the Groq and Tavily keys through password fields in the Streamlit sidebar.

| Purpose | Streamlit field | Environment variable |
| --- | --- | --- |
| Groq model access | `GROQ API key` | `GROQ_API_KEY` |
| Tavily search access | `TAVILY API key` | `TAVILY_API_KEY` |

The UI stores the Tavily key in `TAVILY_API_KEY` for the current process. Keep API keys out of source control and never commit real credentials.

Although `.env` is ignored by Git, this application does not currently install or call `python-dotenv`; configure keys in the sidebar or export them in the shell before starting the app.

Example for macOS/Linux:

```bash
export GROQ_API_KEY="your-groq-api-key"
export TAVILY_API_KEY="your-tavily-api-key"
```

Example for Windows PowerShell:

```powershell
$env:GROQ_API_KEY="your-groq-api-key"
$env:TAVILY_API_KEY="your-tavily-api-key"
```

## Running the Application

With the virtual environment active and from the repository root:

```bash
streamlit run app.py
```

Streamlit normally opens the application at `http://localhost:8501`.

## Using the Application

### Basic Chatbot

1. Select **Groq** as the LLM.
2. Choose a Groq model.
3. Enter the Groq API key.
4. Select **Basic Chatbot**.
5. Type a prompt in the chat input.

### Chatbot With Web

1. Select **Groq** and a model.
2. Enter the Groq and Tavily API keys.
3. Select **Chatbot With Web**.
4. Ask a question that requires current information.

The model may call Tavily with the maximum configured result count. The web workflow is configured in `src/langgraphagenticai/tools/search_tool.py`.

### AI News

1. Select **Groq** and a model.
2. Enter the Groq and Tavily API keys.
3. Select **AI News**.
4. Choose **Daily**, **Weekly**, or **Monthly**.
5. Click **Fetch AI News**.

The workflow creates or replaces the matching summary file:

- `AINews/daily_summary.md`
- `AINews/weekly_summary.md`
- `AINews/monthly_summary.md`

## Configuration

User-facing options are stored in:

```text
src/langgraphagenticai/ui/uiconfigfile.ini
```

The file contains:

- Application page title
- Available LLM providers
- Available use cases
- Available Groq model identifiers

Example:

```ini
[DEFAULT]
PAGE_TITLE = LangGraph: Build Stateful Agentic AI graph
LLM_OPTIONS = Groq
USECASE_OPTIONS = Basic Chatbot, Chatbot With Web, AI News
GROQ_MODEL_OPTIONS = openai/gpt-oss-120b, openai/gpt-oss-20b
```

Groq model availability can change by account or region. If a selected model fails, choose another model listed in the INI file or update the model list after confirming it is available to your Groq account.

## Generated AI News Files

AI news summaries are written as Markdown into `AINews/`. The directory is currently tracked in the repository and may contain existing example summaries.

The save node uses the selected time frame to create a filename. Running the same time frame again replaces the existing summary rather than creating a new timestamped file.

The time frame affects the Tavily search range:

| Selection | Tavily time range | Approximate search window |
| --- | --- | --- |
| Daily | `d` | 1 day |
| Weekly | `w` | 7 days |
| Monthly | `m` | 30 days |

## Troubleshooting

### Missing API key

Enter both required keys in the sidebar. For the web and AI News modes, enter a valid Tavily key. Restart the Streamlit process if environment variables are changed after startup.

### Invalid or unavailable Groq model

Verify that the selected model exists and is enabled for your Groq account. Update `GROQ_MODEL_OPTIONS` in `uiconfigfile.ini` if needed.

### News file not found

Confirm that the `AINews/` directory exists and that the application has permission to write to it. Run the application from the repository root because generated paths are relative to the current working directory.

### Configuration file not found

The UI loader reads `src/langgraphagenticai/ui/uiconfigfile.ini` relative to the repository root. Start Streamlit with:

```bash
streamlit run app.py
```

from the project root.

### Import or module errors

Recreate the environment and reinstall dependencies:

```bash
python -m pip install --upgrade pip
pip install -r requirement.txt
```

## Development Notes

- Run the application from the repository root so relative configuration and output paths resolve correctly.
- The `.env` file is ignored and is not automatically loaded by the current dependency set.
- API keys should be provided at runtime and should not be written into `uiconfigfile.ini`.
- The AI News feature writes generated Markdown directly to disk.
- The current application is designed as a local Streamlit demo and does not include authentication or persistent chat storage.
