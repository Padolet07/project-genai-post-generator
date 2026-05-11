# LinkedIn Post Generator

A Streamlit app that generates LinkedIn posts using a few-shot prompt style. The app reads example posts from local JSON data, lets you choose a topic, length, and language, then generates a new post using Groq through LangChain.

## Features

- Topic-based post generation
- Length options: Short, Medium, Long
- Language options: English and Hinglish
- Few-shot examples from `data/processed_posts.json`
- Streamlit UI with a clean form and loading state

## Project Structure

```text
.
├── data/
│   ├── processed_posts.json
│   └── raw_posts.json
├── few_shot.py
├── llm_helper.py
├── main.py
├── post_generator.py
├── preprocess.py
├── requirements.txt
└── README.md
```

## Setup

Create and activate a virtual environment:

```powershell
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Create a `.env` file in the project root:

```text
GROQ_API_KEY=your_groq_api_key_here
```

Do not commit `.env` to GitHub because it contains your private API key.

## Run The App

Recommended:

```powershell
streamlit run main.py
```

This project also supports:

```powershell
python main.py
```

Then open:

```text
http://localhost:8501
```

## How It Works

`few_shot.py` loads example posts and filters them by topic, language, and length.

`post_generator.py` builds a prompt using the selected options and matching examples.

`llm_helper.py` configures the Groq LLM client.

`main.py` provides the Streamlit interface.

## Notes

- Keep `GROQ_API_KEY` private.
- Add more examples to `data/raw_posts.json` and process them if you want better style matching.
- The generated post quality depends heavily on the examples in the dataset.
