import pandas as pd
import numpy as np 
import matplotlib.pyplot as plt
import seaborn as sns

data=pd.read_csv("penguins.csv")
data.head()
data.isnull().sum()
data.isnull().any()
sns.heatmap(data.isnull())
data['Culmen Depth (mm)'] = data.fillna(data['Culmen Depth (mm)'].mean())
data['Culmen Depth (mm)']=data.fillna(data['Culmen Length (mm)'].mean())
data['Flipper Depth (mm)']=data.fillna(data['Flipper Length (mm)'].mean())
data['Body Mass (g)']=data.fillna(data['Body Mass (g)'].mean())
data['Delta 13 C (o/oo)']=data.fillna(data['Delta 13 C (o/oo)'].mean())
data['Delta 15 C (o/oo)']=data.fillna(data['Delta 15 C (o/oo)'].mean())
data['Gender']=data.fillna(data['Gender'].value_counts().index[0])
data=data.drop('Comments',axis=1)
data.isnull().sum()