#FacitGrid
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
fg=sns.FacetGrid(var,col='sex',hue='day',palette='summer')
fg.map(plt.bar,'total_bill','tip',edgecolor='r').add_legend()
plt.show()