import pandas as pd
from fetch_data import KEEP, tidy_data

def test_tidy_drops_missing_cases():
    row = {name: 1 for name in KEEP}
    bad_row = {**row, "cases": None}
    df = pd.DataFrame([row, bad_row])
    assert len(tidy_data(df)) == 1

import requests
from fetch_data import get_data

def test_get_data_handles_no_internet(monkeypatch):
    def fake_get(*args, **kwargs):
        raise requests.ConnectionError("no internet")

    monkeypatch.setattr(requests, "get", fake_get)
    assert get_data("http://example.com", {}) is None