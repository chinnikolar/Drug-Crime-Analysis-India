
# simple_analysis.py - run after placing full CSVs in data/
import pandas as pd
drug = pd.read_csv('data/drug_cases_india_sample.csv')
crime = pd.read_csv('data/crime_statistics_india_sample.csv')
pop = pd.read_csv('data/statewise_population_sample.csv')
df = drug.merge(crime, on=['State','Year']).merge(pop, on='State', how='left')
print(df.groupby('State')['Drug_Cases'].sum().sort_values(ascending=False))
