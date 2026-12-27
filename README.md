# AI Data Anomaly Detector: Logical Row Checks, Honest Limits

A command line sketch that asks a language model to propose logical semantic rules from a dataframe schema, saves the rules, then asks the model to judge every row and appends Is_Anomaly and Anomaly_Reason columns.

Write-up with honest limits: https://muhammadrauf.com/ai-data-anomaly-detector-logical-anomalies/

## Honest scope

- Credit: rules saved to a file, generate only review pause, low temperature, JSON mode, result columns appended on a copy.
- Generated rules are prose only, identifier, description and explanation, so pandas cannot apply them. Every row is a separate model judgement.
- Without a key, mock ignores loaded rules and missing Age defaults to zero, so retired rows flag even when the real column is UserAge, verified. Fallback rule file is unlabelled.
- Provider failure and bad JSON return not anomaly, verified. Corrupt rules silently become empty, missing rules scan against empty policy, invented rule fields save verbatim, verified.
- String false verdict flags normal rows, verified. No rule identifier, confidence, calibration or unknown status in output.
- Duplicate headers collapse, timestamp samples crash serialisation, duplicate indexes move flags onto normal rows, all verified.
- Identical rows bill repeatedly, whole rows disclosed unredacted, long rows sent whole, verified. No cache, batching, timeout, retry or cost ceiling.
- One test, import style fails as committed, verified. Licence file was empty.

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Data-Anomaly-Detector.git
cd AI-Data-Anomaly-Detector
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, then:
python -m src.anomaly_scanner data.csv --generate-only --rules rules.json
# Review rules.json yourself, then:
python -m src.anomaly_scanner data.csv --rules rules.json --output anomalies_detected.csv
```

## Usage

Keep your original file and treat flags as unaudited suggestions. Confirm the key loaded, read the rules file, check whether it came from this dataset, and manually review flagged and unflagged samples before using output in an audit.

## Testing

Syntax checks passed on all four Python files on 28 December 2026. Generator and scanner executed directly with pandas and stubbed dependencies covering no key mode, UserAge, corrupt and missing rules, duplicate indexes and headers, timestamp samples, invented fields, provider failure, string false, bad JSON, missing reason, duplicates, long rows and missing values. Existing test suite not run, pytest, the model library and dotenv are not installed, and its import failure was verified separately. No live model called.

## Build order

1. Make rules executable and run them locally with pandas.
2. Validate rules and verdicts, add rule identifier, confidence and unknown status.
3. Pause for review whenever rules are generated, mark mock and failed rows.
4. Use positional assignment, redact columns, deduplicate and cache rows.
5. Record rules provenance and measure precision and recall on labelled rows.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep executable rules, failure states and privacy limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
