# -*- coding: utf-8 -*-
"""
Created on Wed Aug 28 10:43:57 2024

@author: pxb20160
"""

#IMPORTS
import pandas as pd
import matplotlib.pyplot as plt
import statistics

#PREPARING DATAFRAME
df = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\PICKL-86.xlsx")
df = pd.DataFrame(df)
df = df.dropna(subset=['phase_idx'])
df = df.iloc[-100:] #Uses only the last 100 data points

#STATISTICAL ANALYSIS OF DATAFRAME
x = df[["Time in minutes"]].to_numpy().ravel()
y = df[["Blaze-CW-90percentile-1-900"]].to_numpy().ravel()
y_avg = statistics.mean(y)
y_stdev = statistics.stdev(y)

#AVERAGE PLOTS FOR Blaze-CW-90percentile-1-900
plt.plot(x, y, 'o', label=('original data'))
plt.axhline(y=y_avg, color='red', linestyle='-', label=('mean average'))
plt.axhline(y=y_avg+y_stdev, color='orange', linestyle='-', label=('1 standard deviation'))
plt.axhline(y=y_avg-y_stdev, color='orange', linestyle='-')
plt.ylabel("Blaze-CW-90percentile-1-900", fontsize=12)
plt.xlabel("Time in minutes", fontsize=12)
plt.legend()
plt.show()

print("Average PSD D90 is: ", y_avg)
print("Standard Deviation of the PSD D90 is: ", y_stdev)
