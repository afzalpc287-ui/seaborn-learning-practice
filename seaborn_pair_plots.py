#pairplot
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips').head(20)
print(var)
sns.pairplot(var,hue='sex',hue_order=['Female','Male'],markers=['*','^'],palette="Accent")
plt.show()