#Line Chart
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
data=sns.load_dataset('exercise')
print (data)
sns.lineplot(x='time',y='pulse',data=data,hue='kind',markers=['o','>','^'],style='kind',palette='Accent',dashes=False)
plt.grid()
plt.title('Git Exercise Data')
plt.show()
