import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data1 = pd.read_csv("Language Spoken At Home.csv")
data2 = pd.read_csv("Age by Language Spoken.csv")

# print(data1.isna().sum().sum())
# print(data2.isna().sum().sum())

# print(data1.columns)
# print(data2.columns)

# Converting Strings to Integers
cols = ["United States!!Estimate", "United States!!Margin of Error"]

data1[cols] = data1[cols].replace(r"[±,]", "", regex=True).astype(int)
data2[cols] = data2[cols].replace(r"[±,]", "", regex=True).astype(int)

# Scatter Plot 1
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=data1,
    x="United States!!Estimate",
    y="United States!!Margin of Error",
    color="#2b5c8f",
    s=70,
    alpha=0.8,
)
plt.title("Language Estimates and Margin of Error")
plt.xlabel("Estimate")
plt.ylabel("Margin of Error")
plt.ticklabel_format(style="plain")
plt.xticks(rotation=30, ha="right")
plt.savefig("scatter_plot1.png", bbox_inches="tight")
plt.close()

# Scatter Plot 2
plt.figure(figsize=(8, 6))
sns.scatterplot(
    data=data2,
    x="United States!!Estimate",
    y="United States!!Margin of Error",
    color="#d95f02",
    s=70,
    alpha=0.8,
)
plt.title("Age Estimates and Margin of Error")
plt.xlabel("Estimate")
plt.ylabel("Margin of Error")
plt.ticklabel_format(style="plain")
plt.xticks(rotation=30, ha="right")
plt.savefig("scatter_plot2.png", bbox_inches="tight")
plt.close()
