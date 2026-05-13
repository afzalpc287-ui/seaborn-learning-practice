#Boxplot
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
sns.boxplot(x='day',y='total_bill',data=var,hue="sex",palette='plasma',
            showmeans=True,meanprops={'marker':'+','markeredgecolor':'g'},linewidth=3)
plt.show()