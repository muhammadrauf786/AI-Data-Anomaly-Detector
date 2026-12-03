# AI Data Anomaly Detector

Finds logical inconsistencies in a dataset that standard statistical methods miss.

## What it does

- Uses an LLM to generate a set of logical rules based on the dataframe schema, then applies them rapidly with Pandas
- Flags specific rows that violate semantic logic — for example, a `UserAge` of 15 with an `Occupation` of "Retired Surgeon" is statistically normal but logically impossible
- Appends an `Anomaly_Reason` column explaining *why* each flagged row is suspicious

## Features

- **Logical rules engine:** LLM-generated rules from the dataframe schema
- **Row-level inspection:** Flags the exact rows that break semantic logic
- **Explanation column:** Every anomaly comes with a human-readable reason

## Tech Stack

- Python 3.9+ with Pandas
- `argparse` for the command-line interface
- `python-dotenv`, `openai`, `pandas`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI API key to a `.env` file
3. Run the scanner against your dataset — flagged rows are returned with an `Anomaly_Reason` column

## Project Structure

- `src/rule_generator.py` — LLM rule generation from the schema
- `src/anomaly_scanner.py` — applies the rules and flags rows

## License

MIT — see the LICENSE file.
