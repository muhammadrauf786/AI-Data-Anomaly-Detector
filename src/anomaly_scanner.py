"""
Day 062 - AI Data Anomaly Detector
src/anomaly_scanner.py

Applies generated validation rules to data rows via OpenAI validation calls.
CLI entry point.
"""

import os
import sys
import json
import argparse
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .rule_generator import generate_rules_from_schema

load_dotenv()

class AnomalyScanner:
    def __init__(self, rules_path: Path):
        self.rules_path = rules_path
        self.rules = {}
        self._load_rules()
        
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            print("Warning: OPENAI_API_KEY not set. Operating in mock scanner mode.")
            self.client = None
        else:
            self.client = openai.OpenAI(api_key=key)

    def _load_rules(self):
        if self.rules_path.exists():
            try:
                self.rules = json.loads(self.rules_path.read_text(encoding="utf-8"))
            except Exception:
                self.rules = {"rules": []}

    def check_row_anomaly(self, row: dict) -> dict:
        """Asks OpenAI if this row violates any loaded validation rules."""
        if not self.client:
            # Mock anomalies detection for testing
            if row.get("Age", 0) < 18 and "Retired" in str(row.get("Occupation", "")):
                return {"is_anomaly": True, "reason": "User is underage but occupation is Retired."}
            return {"is_anomaly": False, "reason": ""}
            
        system_prompt = (
            "You are a Fraud Auditor and Data Quality Assistant.\n"
            f"Compare the row fields against these rules:\n{json.dumps(self.rules, indent=2)}\n\n"
            "Return a JSON object with exactly these fields:\n"
            "  'is_anomaly': boolean\n"
            "  'reason': string (empty if is_anomaly is false, else explanation of rule violation)"
        )
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": json.dumps(row)}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content.strip())
        except Exception as e:
            print(f"⚠️ OpenAI row audit failed: {e}")
            return {"is_anomaly": False, "reason": ""}

    def scan_dataset(self, df: pd.DataFrame) -> pd.DataFrame:
        """Scans each row and appends check results."""
        df = df.copy()
        df["Is_Anomaly"] = False
        df["Anomaly_Reason"] = ""
        
        for idx, row in df.iterrows():
            result = self.check_row_anomaly(row.to_dict())
            if result.get("is_anomaly"):
                df.at[idx, "Is_Anomaly"] = True
                df.at[idx, "Anomaly_Reason"] = result.get("reason", "")
                
        return df

def main():
    parser = argparse.ArgumentParser(description="AI Data Anomaly Detector")
    parser.add_argument("file", type=Path, help="CSV or JSON dataset file.")
    parser.add_argument("--rules", "-r", type=Path, default=Path("rules.json"), help="Path to rules.json.")
    parser.add_argument("--output", "-o", type=Path, default=Path("anomalies_detected.csv"), help="Output CSV dataset.")
    parser.add_argument("--generate-only", action="store_true", help="Only generate rules.json and exit.")
    
    args = parser.parse_args()
    
    df = pd.read_csv(args.file) if args.file.suffix.lower() == ".csv" else pd.read_json(args.file)
    
    if args.generate_only:
        generate_rules_from_schema(df, args.rules)
        print(f"🎉 Schema rules successfully generated. Review rules at: {args.rules}")
        sys.exit(0)
        
    # Generate rules if missing
    if not args.rules.exists():
        print("💡 rules.json not found. Generating default rules first...")
        generate_rules_from_schema(df, args.rules)
        
    print(f"🔍 Starting anomaly scan using rules: {args.rules}...")
    scanner = AnomalyScanner(args.rules)
    flagged_df = scanner.scan_dataset(df)
    
    flagged_df.to_csv(args.output, index=False)
    
    anomalies = flagged_df[flagged_df["Is_Anomaly"]]
    print(f"\n⚠️ Flagged {len(anomalies)} anomalies in dataset.")
    if not anomalies.empty:
        print(anomalies[["Is_Anomaly", "Anomaly_Reason"]].head(5))
        
    print(f"\n🎉 Completed scan. Flags written to: {args.output}")

if __name__ == "__main__":
    main()
