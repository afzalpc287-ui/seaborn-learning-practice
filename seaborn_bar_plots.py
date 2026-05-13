#Bar Chart
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
data=sns.load_dataset('exercise')
print (data)
sns.barplot(x=data.time ,y=data.pulse,hue=data.kind,ci=0,hue_order=['running','walking','rest'],palette='icefire')
plt.title('Git Exercise Data')
plt.show()