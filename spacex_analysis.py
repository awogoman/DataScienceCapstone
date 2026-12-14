import pandas as pd

spacex_df = pd.read_csv("spacex_launch_dash.csv")

# Create payload ranges in 1000 kg intervals
spacex_df['Payload Range'] = pd.cut(
    spacex_df['Payload Mass (kg)'],
    bins=range(0, 11000, 1000),
    include_lowest=True
)

# Calculate success rate for each payload range
payload_success = spacex_df.groupby(
    'Payload Range', observed=True
)['class'].agg(['mean', 'count'])
payload_success['mean'] *= 100
payload_success.columns = ['Success Rate (%)', 'Total Launches']
print("\nPayload Success Rates:")
print(payload_success.sort_values('Success Rate (%)', ascending=False))

# Calculate success rate for each booster version
booster_success = spacex_df.groupby(
    'Booster Version Category'
)['class'].agg(['mean', 'count'])
booster_success['mean'] *= 100
booster_success.columns = ['Success Rate (%)', 'Total Launches']
print("\nBooster Success Rates:")
print(booster_success.sort_values('Success Rate (%)', ascending=False))