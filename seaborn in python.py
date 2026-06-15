"""
seaborn is a python data visualization library built in top of pandas and matplotlib.

It has some built-in styles for data visualization

pip install seaborn

* In seaborn there are some built-in data sets for practice => 22 data sets
"""
# NOTE  :- all seaborn plots are built using pandas dataFrame.

import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd



datasets = sns.get_dataset_names() # return a list of all 22 datasets
# print(len(datasets))

# df = sns.load_dataset("iris")
# print(df.head())
x="survived"
y="pclass"
# fare
df = sns.load_dataset("titanic")
print(df.head())

sns.lineplot(x="survived",y="fare",data=df,hue="sex",palette="cubehelix")
plt.show()