#stripplot
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
m={'Male':'O','Female':'^'}
sns.stripplot(x='day',y='total_bill',data=var,hue='sex',palette='Accent',linewidth=1,edgecolor='black')
plt.show()