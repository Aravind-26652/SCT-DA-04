import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("Marketing campaign dataset.csv")
df.head()
df.info()
df.shape
print(df.columns)
df.describe()
df.drop_duplicates(inplace=True)
df.isnull().sum()
#df.dropna(inplace=True)
df.groupby("channel_name")["media_cost_usd"].sum()
df["media_cost_usd"].mean()
df["media_cost_usd"].max()
df["media_cost_usd"].min()
plt.bar(df["channel_name"], df["media_cost_usd"])
plt.title("media cost by marketing channel")
plt.xticks(rotation=90)
plt.show()
df["ROI"]=(df["campaign_budget_usd"]-df["media_cost_usd"]/df["media_cost_usd"])*100