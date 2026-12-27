import pandas as pd
from app_model.stats import CountryStats

def test_total_and_top_country():
    df = pd.DataFrame({"country": ["A", "B", "C"], "cases": [5, 20, 10]})
    stats = CountryStats(df)

    assert stats.total_cases() == 35
    assert stats.top_countries(1).iloc[0]["country"] == "B"