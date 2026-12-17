class CovidRecord:
    def __init__(self, country, cases, deaths, recovered):
        self.country = country
        self.cases = cases
        self.deaths = deaths
        self.recovered = recovered

    def death_rate(self):
        if self.cases == 0:
            return 0
        return round((self.deaths / self.cases) * 100, 2)

    def recovery_rate(self):
        if self.cases == 0:
            return 0
        return round((self.recovered / self.cases) * 100, 2)

class CovidAnalysis:
    def __init__(self, df):
        self.df = df

    def total_cases(self):
        return int(self.df["cases"].sum())

    def total_deaths(self):
        return int(self.df["deaths"].sum())

    def highest_average_continent(self):
        averages = self.df.groupby("continent")["cases"].mean()
        return averages.idxmax()

    def top_countries(self):
        return self.df.nlargest(10, "cases")