# Crypto Prompt Playground

A web-based prompt playground for crypto-related questions, powered by Flask and Anthropic Claude via SSE and MCP tools.

## Features
- Modern web UI for prompt input
- Session-based history of up to 50 questions and answers
- Connects to an SSE server and Anthropic Claude for crypto queries

## Prerequisites
- Python 3.8+
- [Anthropic API key](https://console.anthropic.com/)
- Running MCP SSE server at `http://localhost:8080/sse`

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd prompt
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env` file in the project root:
     ```env
     ANTHROPIC_API_KEY=your_anthropic_api_key_here
     ```

5. **Start the MCP SSE server**
   - Ensure you have an SSE server running at `http://localhost:8080/sse`.
   - (Refer to the MCP documentation for setup.)

6. **Run the Flask app**
   ```bash
   python app.py
   ```
   - The app will be available at [http://127.0.0.1:5002](http://127.0.0.1:5002)

## File Overview
- `app.py`: Main Flask web app
- `llm_sse_client.py`: Async client for Anthropic Claude and MCP SSE
- `requirements.txt`: Python dependencies
- `.env`: Environment variables (not committed)

## Usage
- Enter your crypto-related prompt in the web UI and press Send.
- The app will display the processed output and keep a history for the session.

## Troubleshooting
- If you see a 500 error, check that the SSE server is running and reachable.
- Ensure your Anthropic API key is valid and set in `.env`.
