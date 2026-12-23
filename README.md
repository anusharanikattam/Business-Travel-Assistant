# Business Travel Assistant

Travel-policy questions (RAG) and hotel reimbursement estimates (tool).

## Execution Procedure

1. Open the `project04_travel_assistant` folder
2. Create a virtual environment
    > python -m venv .venv
3. Activate the virtual environment
    > .venv\Scripts\activate
4. Put your Groq API key in the `.env` file
5. Install the requirements
    > pip install -r requirements.txt
6. Run ingestion for RAG
    > python ingest.py
7. Run the app
    > python app.py
8. Open http://127.0.0.1:5000 in the browser

## Test cases

| Input | Expected |
| --- | --- |
| B, Metro, 3 nights, 3500 | Actual 10500, eligible 9000, excess 1500 |
| C, Other, 2 nights, 1200 | Actual 2400, eligible 2400, excess 0 |
| 0 nights | "Number of nights must be at least 1." |

## RAG demonstration questions

- When should I submit my expense claim?
- Are companion expenses reimbursable?
- Out of scope: What is today's flight fare?

## Boundary

Hotel reimbursement estimates only. No flights, currency conversion or actual payments.
