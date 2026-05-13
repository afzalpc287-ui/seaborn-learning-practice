#countplot
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
sns.countplot(x='sex',data=var,hue='smoker',palette='Accent')
plt.show()