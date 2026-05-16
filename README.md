# SHL Assessment Agent

This is a stateless FastAPI service built for the SHL Assessment challenge. It uses an LLM (LiteLLM with Groq) and a BM25 lexical search engine to handle conversational intent, retrieve exact matches from the SHL catalog, and format recommendations according to strict schema constraints.

## Live Deployment
The API is publicly available and deployed at:
[https://shl-assessment-b6xx.onrender.com](https://shl-assessment-b6xx.onrender.com)

**Endpoints:**
- `GET /health` : Returns API health status.
- `POST /chat` : Core conversational endpoint for receiving historical context and returning SHL assessment recommendations.

## Core Features
1. **Clarify**: Detects vague queries and prompts the user for necessary job levels or skills.
2. **Recommend**: Converts user context into search queries and retrieves top matches from the SHL catalog.
3. **Refine**: Dynamically updates the search space if user constraints change mid-conversation.
4. **Compare**: Highlights differences between specific assessments.
5. **Stateless Architecture**: No internal memory is maintained between requests; it relies entirely on the conversation history provided in the POST body.

## Local Development

### Requirements
- Python 3.10+

### Setup
1. Clone the repository and navigate into the folder.
2. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
3. Install the dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy the `.env.example` file to `.env` and add your LLM API keys:
   ```bash
   cp .env.example .env
   ```
   *Note: Set `MODEL_NAME=groq/llama-3.3-70b-versatile` to use the free Groq API.*

### Running the Server
```bash
uvicorn main:app --reload
```

### Testing the `/chat` Endpoint
```bash
curl -s -X POST http://localhost:8000/chat \
-H "Content-Type: application/json" \
-d '{
  "messages": [
    {"role": "user", "content": "I need a mid-level .NET assessment."}
  ]
}'
```
