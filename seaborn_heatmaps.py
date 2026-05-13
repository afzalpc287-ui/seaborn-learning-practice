#HeatMap
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
y={'fontsize':10,'color':'r'}
var=np.linspace(1,10,20).reshape(4,5)
print(var)
sns.heatmap(var,cmap='PuOr',annot=True,annot_kws=y,linewidths=5,linecolor='black',cbar=False)
plt.show()
data=sns.load_dataset('anagrams')
print(data)
x=data.drop(columns='attnr').head(5)
print(x)
sns.heatmap(x,vmin=1,vmax=10,annot=True,annot_kws=y,linewidths=5,linecolor='black',xticklabels=False,yticklabels=False,)
plt.xlabel('Java')
plt.ylabel("Python")
plt.show()