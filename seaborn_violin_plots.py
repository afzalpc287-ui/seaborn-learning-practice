#violinplot
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
sns.violinplot(x='day',y='total_bill',data=var,hue='time',palette='Accent')
plt.show()
sns.violinplot(x='day',y='total_bill',data=var,hue="sex")
plt.show()
sns.violinplot(x='time',y='total_bill',data=var,color='y',inner='quart')
plt.show()
sns.violinplot(y='total_bill',data=var)
plt.show()