# AI Text API

## Overview

AI Text API is a RESTful API built using FastAPI and Groq LLM. The application provides text summarization, language translation, and professional email generation capabilities through simple API endpoints.

## Features

* Text Summarization
* Language Translation
* Professional Email Generation
* Request Validation using Pydantic
* Exception Handling
* Logging
* Environment Variable Configuration
* Interactive API Documentation (Swagger UI)

## Tech Stack

* Python 3.12
* FastAPI
* Groq API
* Pydantic
* Uvicorn
* Python Dotenv

## Project Structure

```text
ai-text-api/
│
├── app/
│   ├── api/routes/
│   ├── schemas/
│   ├── services/
│   ├── core/
│   ├── utils/
│   └── main.py
│
├── logs/
├── tests/
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
└── run.py
```

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd ai-text-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key_here
MODEL_NAME=llama-3.1-8b-instant
APP_ENV=development
LOG_LEVEL=INFO
```

## Running the Application

```bash
python -m uvicorn app.main:app --reload
```

Application will run at:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### POST /summarize

Summarizes input text.

Request:

```json
{
  "text": "Artificial Intelligence is transforming industries..."
}
```

Response:

```json
{
  "summary": "AI is transforming industries through automation and improved decision-making."
}
```

---

### POST /translate

Translates text into a target language.

Request:

```json
{
  "text": "Hello, how are you?",
  "target_language": "Hindi"
}
```

Response:

```json
{
  "translated_text": "नमस्ते, आप कैसे हैं?"
}
```

---

### POST /generate-email

Generates a professional email.

Request:

```json
{
  "purpose": "Leave request for two days",
  "tone": "Formal",
  "recipient": "Manager"
}
```

Response:

```json
{
  "email": "Dear Manager, ..."
}
```

## Validation and Error Handling

* Request validation is implemented using Pydantic schemas.
* Custom exception handling is implemented for service-level errors.
* Meaningful error responses are returned to clients.

## Logging

Application logs are stored in:

```text
logs/app.log
```

## Author

Prabhanjan Shetty
