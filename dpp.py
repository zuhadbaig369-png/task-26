import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

d = pd.read_csv("deliveries.csv")

cols = d.columns

sns.heatmap(d.isnull(), cmap="spring")
plt.show()
d.dropna(inplace=True)

for col in cols:
    pd.get_dummies(d[cols]).head(4)

    m = pd.get_dummies(d[cols],drop_first=True)

    m.head(4)
    print(m.head(4))

m = pd.read_csv("matches.csv")

columns = m.columns

sns.heatmap(m.isnull(), cmap="spring")
plt.show()
m.dropna(inplace=True)

for column in columns:
    pd.get_dummies(m[columns]).head(4)

    n = pd.get_dummies(m[columns],drop_first=True)

    n.head(4)
    print(m.head(4))