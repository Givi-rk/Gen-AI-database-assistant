# Database Engineer Chatbot and MySQL Table Name Generator
A Python application built using the Google Gemini API. It consists of two main components:

1. *Database Engineer Chatbot*
2. *MySQL Table Name Translator*

The chatbot acts as a Technical Database Engineer and answers only database-related questions. The translator converts informal table descriptions into valid MySQL table names using few-shot prompting.
## Features

### Database Engineer Chatbot

- Answers only questions related to:
  - SQL
  - MySQL
  - PostgreSQL
  - Database Design
  - Normalization
  - Indexing
  - Query Optimization
  - Transactions
- Rejects off-topic questions.
- Keeps responses professional and brief.
- Wraps SQL queries inside Markdown code blocks.

### MySQL Table Name Translator

- Converts natural language descriptions into MySQL table names.
- Uses few-shot prompting.
- Temperature set to *0.0* for deterministic output.
- Returns only the table name.
- Validates generated output.
- Retries up to three times if the output is invalid.\
## Installation
```
pip install -r requirements.txt
```
## Environment Variables

Create a .env file:

GEMINI_API_KEY=YOUR_API_KEY

## Running the Project

>[python chatbot_AI.py](chatbot_AI.py)

## Project Screenshot
[Database Related](chatbot.py)
![image1](./images/engineer.png)
[Translator](translator.py)
![image2](./images/translator.png)

