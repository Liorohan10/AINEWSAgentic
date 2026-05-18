# AI News Agent

An agentic AI app built with LangGraph and Streamlit. It supports:

- Basic chatbot
- Chatbot with web search (Tavily)
- AI news summarizer (Tavily + Groq)

The app collects inputs from a Streamlit sidebar, builds a LangGraph workflow, and routes to the selected use case. News summaries are saved to the AINews folder by timeframe.

## Project structure

- app.py: Entry point
- src/langgraphagenticai/main.py: App wiring and UI orchestration
- src/langgraphagenticai/graph/: LangGraph construction
- src/langgraphagenticai/nodes/: Node implementations
- src/langgraphagenticai/tools/: Tool definitions (Tavily)
- src/langgraphagenticai/ui/: Streamlit UI and config
- AINews/: Generated summaries

## Requirements

- Python 3.10+
- API keys:
  - GROQ_API_KEY
  - TAVILY_API_KEY

## Setup

1. Create a virtual environment (recommended).
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Run

```bash
streamlit run app.py
```

## How it works

- The Streamlit sidebar collects the model, use case, and API keys.
- For Groq, the model is selected from config (see src/langgraphagenticai/ui/uiconfigfile.ini).
- The graph routes to the relevant node:
  - Basic Chatbot: LLM call only
  - Chatbot With Web: LLM with Tavily tool
  - AI News: Tavily search then LLM summarization
- Chatbot With Web shows the LLM response plus source links from Tavily.
- AI news summaries are written to AINews/<timeframe>_summary.md.

## LangGraph state

The graph state is defined in [src/langgraphagenticai/state/state.py](src/langgraphagenticai/state/state.py). It is a TypedDict with a single `messages` field annotated with `add_messages`. This gives the graph a consistent chat-history container and lets nodes append new messages instead of replacing the full list.

In practice:

- The UI starts the state with the user message.
- Each node reads from `messages`, performs its work, and returns new messages that LangGraph merges into the state.
- Tool nodes emit `ToolMessage` entries, while LLM nodes emit `AIMessage` entries. The UI then renders the final messages in order.

## Configuration

- LLM and model options are defined in src/langgraphagenticai/ui/uiconfigfile.ini.
- You can add or remove Groq models there.

## Notes

- The Tavily tool is implemented in src/langgraphagenticai/tools/search_tool.py.
- The AI news summarizer limits payload size to avoid model TPM errors.

## Troubleshooting

- If you see a Tavily deprecation warning, ensure langchain-tavily is installed.
- If Groq returns a token limit error, reduce the time range or model size.
