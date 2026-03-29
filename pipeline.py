import pandas as pd

# load data
df = pd.read_csv('leads.csv')

# pipeline distribution
pipeline = df['status'].value_counts()

# high value leads
high_value = df[df['score'] > 70]

print("Pipeline Distribution:\n", pipeline)

print("\nHigh Value Leads:\n", high_value[['company', 'score']])

# save summary
pipeline.to_csv('pipeline_summary.csv')
