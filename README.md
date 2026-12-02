# LangChain Multi-Agent Research System

A research assistant that searches the web, extracts content from a relevant page, drafts a report, and asks a critic agent to review it. The Streamlit interface displays the research process results and lets you download the report.

## Features

- Search the web with Tavily.
- Extract readable page content using Trafilatura and Beautiful Soup.
- Draft a structured report with a local Ollama language model.
- Generate a separate critique with a score, strengths, and areas to improve.
- View results in a Streamlit app and download the report as a text file.

## Architecture

The application runs a sequential pipeline. The search and reader steps are LangChain agents with tools; the writer and critic are LangChain prompt-and-model chains.

```mermaid
flowchart LR
    U[Research topic] --> UI[Streamlit app]
    UI --> S[Search agent]
    S --> T[Tavily web search]
    T --> R[Reader agent]
    R --> W[Web scraping tool]
    W --> D[Writer chain]
    D --> C[Critic chain]
    C --> O[Report and feedback]
    O --> UI
```

The model is `llama3.1:8b`, served locally by Ollama. The model name is currently set in `src/agents/agents.py`.

## Technology

- **Python 3.11**
- **LangChain** for agent and chain orchestration
- **Ollama** (`llama3.1:8b`) for local language model inference
- **Tavily** for web search
- **Streamlit** for the user interface
- **Requests, Trafilatura, Beautiful Soup, Readability, and lxml** for fetching and extracting web content
- **python-dotenv** for loading local environment variables

## Prerequisites

- Python 3.11
- [Ollama](https://ollama.com/) installed and running
- A [Tavily API key](https://tavily.com/)

## Installation

1. Clone the repository and move into the project directory:

   ```bash
   git clone <repository-url>
   cd LangChain-Multi-Agent-Research-System
   ```

2. Create and activate a virtual environment:

   **Windows (PowerShell):**

   ```powershell
   py -3.11 -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   **macOS / Linux:**

   ```bash
   python3.11 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the Python dependencies:

   ```bash
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. Download the model used by the application:

   ```bash
   ollama pull llama3.1:8b
   ```

   Ensure the Ollama service is running before starting research.

5. Create a `.env` file in the project root and add your Tavily key:

   ```dotenv
   TAVILY_API_KEY=your_tavily_api_key
   ```

   Keep your API key private; do not commit `.env` to source control.

## Run

Start the Streamlit application from the project root:

```bash
streamlit run app.py
```

Open the local URL printed by Streamlit, enter a topic, and select **Start Research**.

There is also a simple Python entry point that runs the sample topic defined in `main.py`:

```bash
python main.py
```

## Project structure

```text
.
├── app.py                   # Streamlit interface
├── main.py                  # Sample command-line entry point
├── requirements.txt         # Python dependencies
└── src/
    ├── agents/
    │   └── agents.py         # Search/reader agents and writer/critic chains
    ├── pipelines/
    │   └── pipeline.py      # Sequential research workflow
    └── tools/
        └── tools.py         # Tavily search and page-scraping tools
```

## Configuration and notes

- The Tavily key is read from `TAVILY_API_KEY` in the environment.
- The Ollama model is currently selected in `src/agents/agents.py`; pull that model before running the app.
- Research quality and source availability depend on Tavily results, webpage accessibility, and the language model. Review generated reports and sources before relying on them.

## Contributing

Contributions are welcome. Please open an issue to discuss substantial changes, and include relevant tests or reproduction steps with pull requests.

## License

This project is distributed under the Apache License 2.0. See [LICENSE](LICENSE) for details.
