import sys
import pandas as pd
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from anomaly_scanner import AnomalyScanner

def test_mock_anomaly_detection(tmp_path):
    rules_file = tmp_path / "rules.json"
    rules_file.write_text('{"rules": []}', encoding="utf-8")
    
    # Underage retired person (should trigger mock rules)
    df = pd.DataFrame({
        "Age": [15, 30],
        "Occupation": ["Retired Surgeon", "Software Engineer"]
    })
    
    scanner = AnomalyScanner(rules_file)
    res = scanner.scan_dataset(df)
    
    assert res.at[0, "Is_Anomaly"] is True
    assert "Retired" in res.at[0, "Anomaly_Reason"]
    assert res.at[1, "Is_Anomaly"] is False
