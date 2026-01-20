
# AI Code Review Assistant

LLM powered code review tool using AST + FastAPI.

## Run

pip install -r requirements.txt
python main.py

## Endpoint

POST /review
{
  "code": "<source>",
  "api_key": "sk-..."
}
