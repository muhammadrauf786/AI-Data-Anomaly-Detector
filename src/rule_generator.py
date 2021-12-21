"""
Day 062 - AI Data Anomaly Detector
src/rule_generator.py

Uses OpenAI to generate semantic validation rules based on dataset schema.
"""

import os
import sys
import json
import pandas as pd
import openai
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

def generate_rules_from_schema(df: pd.DataFrame, output_path: Path) -> dict:
    """
    Examines schema and sample data of DataFrame to generate semantic rules.
    Saves validation rules to rules.json.
    """
    schema_info = {
        col: str(dtype) for col, dtype in df.dtypes.items()
    }
    
    # Generate small sample slice
    sample = df.head(3).to_dict(orient="records")
    
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        # Fallback empty rules template
        default_rules = {
            "rules": [
                {
                    "rule_id": 1,
                    "description": "Age should match life stages logically",
                    "conditions": "Check age against occupational parameters"
                }
            ]
        }
        output_path.write_text(json.dumps(default_rules, indent=2), encoding="utf-8")
        return default_rules
        
    client = openai.OpenAI(api_key=key)
    
    system_prompt = (
        "You are a Data Quality Engineer.\n"
        "Examine the columns and sample data of a dataset. Create a set of logical semantic rules to catch anomalies.\n"
        "Rules should look for combinations that make NO sense (e.g. UserAge is 15 but Occupation is Retired).\n"
        "Return a JSON object containing exactly this structure:\n"
        "{\n"
        "  \"rules\": [\n"
        "    {\n"
        "      \"rule_id\": integer,\n"
        "      \"description\": string (e.g., 'Child retired mismatch'),\n"
        "      \"explanation\": string (why this combo is impossible)\n"
        "    }\n"
        "  ]\n"
        "}"
    )
    
    user_prompt = (
        f"Columns:\n{json.dumps(schema_info, indent=2)}\n\n"
        f"Sample Data:\n{json.dumps(sample, indent=2)}"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            response_format={"type": "json_object"}
        )
        rules = json.loads(response.choices[0].message.content.strip())
        output_path.write_text(json.dumps(rules, indent=2), encoding="utf-8")
        print(f"💾 Validation rules written to: {output_path}")
        return rules
    except Exception as e:
        print(f"⚠️ Failed to generate validation rules: {e}")
        return {"rules": []}
