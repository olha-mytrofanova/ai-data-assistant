# AI Data Assistant

Upload any CSV file and ask questions about your data in plain English. Built with Python, Streamlit and Groq (LLaMA 3.3 70B).

## What it does
- Accepts any CSV file as input
- Shows a data preview with key stats (rows, columns, missing values)
- Answers natural language questions about the data with specific numbers and insights

## Tech stack
- Python 3
- Streamlit — web interface
- Groq API (LLaMA 3.3 70B) — AI analysis
- Pandas — data processing

## How to run

```bash
pip3 install streamlit groq pandas python-dotenv
```

Create a `.env` file with your Groq API key:

GROQ_API_KEY=your_key_here

Then run:
```bash
streamlit run app.py
```

## Example questions
- "Which channel has the best ROAS and should we increase budget there?"
- "What are the main trends in this dataset?"
- "Which category is underperforming and why?"