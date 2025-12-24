import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

df = pd.read_csv("Car_sales.csv")

print(df.head())
print(df.info())

print(df.columns)


df = df[['Model', 'Sales_in_thousands']]
df.dropna(inplace=True)

plt.figure(figsize=(12, 6))
plt.bar(df['Model'], df['Sales_in_thousands'])
plt.xticks(rotation=90)
plt.xlabel("Car Model")
plt.ylabel("Sales (in thousands)")
plt.title("Car Sales by Model")
plt.tight_layout()
plt.show()

top_5 = df.sort_values(by='Sales_in_thousands', ascending=False).head(5)
print(top_5)


plt.figure(figsize=(8, 8))
plt.pie(
    top_5['Sales_in_thousands'],
    labels=top_5['Model'],
    autopct='%1.1f%%',
    startangle=140
)
plt.title("Top 5 Car Models Sales Distribution")
plt.show()

fig = px.bar(
    df,
    x='Model',
    y='Sales_in_thousands',
    title='Car Sales by Model',
    labels={'Sales_in_thousands': 'Sales (in thousands)'}
)
fig.show()

fig = px.pie(
    top_5,
    names='Model',
    values='Sales_in_thousands',
    title='Top 5 Car Models Sales Share'
)
fig.show()