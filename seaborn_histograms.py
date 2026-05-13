#Histogram Chart
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
data=sns.load_dataset('penguins')
print (data)
sns.histplot(data.bill_length_mm,bins=[30,35,40,45,50,55,60],kde=True,color="g")
plt.title('Git Exercise Data')
plt.show()