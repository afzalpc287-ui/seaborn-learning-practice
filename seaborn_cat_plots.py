#Cat Plot the mix plot we can use catplot funtion and define the which type of plot we want in kind parameter
import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
var=sns.load_dataset('tips')
print(var)
sns.catplot(x='size',y='tip',data=var,kind='bar',hue='sex',palette='Oranges')
plt.show()
sns.catplot(x='size',y='tip',data=var,kind='box',hue='sex',palette='Oranges')
plt.show()
sns.catplot(x='size',y='tip',data=var,kind='boxen',hue='sex',palette='Oranges')
plt.show()
sns.catplot(x='size',y='tip',data=var,kind='point',hue='sex',palette='Oranges')
plt.show()
sns.catplot(x='size',y='tip',data=var,kind='strip',hue='sex',palette='Oranges')
plt.show()
sns.catplot(x='size',y='tip',data=var,kind='swarm',hue='sex',palette='Oranges')
plt.show()
sns.catplot(x='size',y='tip',data=var,kind='violin',hue='sex',palette='Oranges')
plt.show()
