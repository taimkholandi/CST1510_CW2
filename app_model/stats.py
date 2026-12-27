class CountryStats:
    def __init__(self, df):
        self.df = df

    def total_cases(self):
        return int(self.df["cases"].sum())

    def top_countries(self, n=10):
        return self.df.nlargest(n, "cases")