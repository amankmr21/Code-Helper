# AI Code Helper (Developer Tool)

AI Code Helper is a Python CLI tool that uses the Groq API to analyze code and return:
- clear code explanation
- bug detection insights
- actionable improvements and optimizations

It demonstrates a practical developer workflow with structured prompting and a debugging mindset.

## Features
- Explain code logic in simple terms
- Detect likely bugs and edge cases
- Suggest fixes with reasoning
- Optimize snippets for readability and performance

## Tech Stack
- Python
- Groq API
- `python-dotenv` for environment configuration

## Project Structure
```text
Code Helper/
  main.py
  requirements.txt
  .env.example
  README.md
  assistant/
    __init__.py
    llm_client.py
    prompts.py
    workflows.py
    io_utils.py
```

## Setup
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your API key.

## Usage

Analyze a file:
```bash
python main.py --file path/to/snippet.py
```

Analyze direct code:
```bash
python main.py --code "def add(a,b): return a+b"
```

Save output to a file:
```bash
python main.py --file path/to/snippet.py --output report.md
```

## Resume Bullet
Developed an AI-powered code assistant using Groq API to analyze, debug, and optimize code through structured prompts.
