# Product Requirements Document (PRD)

**Project Title:** Day 062 - AI Data Anomaly Detector
**Category:** Python & Pandas - AI Data Engineering
**Target Audience:** Financial Auditors, QA Testers.

## 1. Executive Summary & Objective
The "AI Data Anomaly Detector" finds logical inconsistencies in a dataset that standard statistical z-score methods miss. For example, if a `UserAge` is 15 but `Occupation` is "Retired Surgeon", statistical methods won't catch it, but the LLM will flag it as a logical anomaly.

## 2. Core Features & Capabilities
- **Logical Rules Engine:** LLM generates a set of logical rules based on the dataframe schema, then Pandas applies them rapidly.
- **Row-Level Inspection:** Flags specific rows that violate semantic logic.
- **Explanation Column:** Appends a new column `Anomaly_Reason` explaining *why* the row is suspicious.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Rule generation and Pandas vectorization.
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_062_AI_Data_Anomaly_Detector/
├── Day_062_AI_Data_Anomaly_Detector_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── rule_generator.py
│   └── anomaly_scanner.py
└── tests/
    ├── __init__.py
    └── test_scanner.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Data Quality" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Init anomaly detector`.
  - **Commit 2:** Message: `Add LLM logical rule generation`.
  - **Commit 3:** Message: `Add pandas vectorization for fast scanning`.

## 5. Security & Edge Cases
- **False Positives:** The AI might generate overly strict rules. The user should be able to review and edit the `rules.json` file before the scan is executed.
