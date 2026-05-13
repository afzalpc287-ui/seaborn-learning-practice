#Seaborn Figure Styles
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
plt.grid()
sns.set_style('darkgrid')
sns.barplot(x='day',y='total_bill',data=var)
plt.show()
#Removing Axis 
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
plt.figure(figsize=(3,12))
plt.grid()
sns.set_style('white')
sns.barplot(x='day',y='total_bill',data=var)
sns.despine()
plt.show()