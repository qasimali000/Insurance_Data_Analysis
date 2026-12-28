

# Insurance Data Analysis Tool with Local LLM (Ollama) & Streamlit

An interactive Python app that lets you analyze insurance datasets using natural language queries — powered by a local Large Language Model (LLM) from Ollama. No API keys or cloud services needed!

## Features

* Upload CSV or Excel insurance datasets
* Ask natural language questions to filter, aggregate, or plot data
* Supports operations like filtering rows, grouping and aggregating numeric data, and creating plots (bar, line, pie)
* Powered by Ollama LLM models running fully locally for privacy and zero API cost
* Interactive web UI built with Streamlit
* Easily extendable for more complex data analysis

## Demo

![Adobe Express - Demo 01](https://github.com/user-attachments/assets/4e31d19c-3898-42e9-98ec-1eb89b7e3212)


---

## Installation

1. Clone the repo:

```bash
git clone https://github.com/qasimali000/Insurance_Data_Analysis.git
cd Insurance_Data_Analysis
```

2. Create and activate a Python virtual environment (recommended):

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install required packages:

```bash
pip install -r requirements.txt
```

4. Install and set up [Ollama](https://ollama.com) and download a local model (e.g. `llama3`).

---

## Usage

Run the Streamlit app:

```bash
streamlit run main.py
```

* Upload your insurance CSV or Excel file or load the sample dataset.
* Enter natural language questions, e.g.
  *"Show average claim amount by state"*
  *"Filter claims where policy\_type is Health"*
  *"Plot claim\_amount by state as a bar chart"*
* Select Ollama model (default: llama3) and submit.
* See results instantly displayed.

---

## Sample Data

Use your own dataset or the included sample:

`sample_insurance_claims.csv`

---

## How It Works

* Uses **pandas** for data manipulation and aggregation
* Uses **plotly** for interactive plots inside Streamlit
* Uses **langchain\_ollama** to query local LLMs for natural language understanding
* LLM output is expected as JSON instructions for filtering, aggregating, or plotting
* The app applies these instructions to the dataframe and shows results dynamically

---

## Requirements

* Python 3.10+
* Streamlit
* pandas
* plotly
* langchain-ollama
* Ollama (local installation with downloaded models)

---

## Troubleshooting

* Ensure Ollama is installed and local models are running properly.
* Make sure your dataset columns match your queries.
* Check console logs for parsing errors or invalid LLM JSON output.

---

## Contributing

Contributions and improvements welcome! Feel free to open issues or PRs.

---

## License

[MIT](LICENSE)

---
