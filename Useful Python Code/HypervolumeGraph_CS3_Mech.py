# -*- coding: utf-8 -*-
"""
Created on Wed Jan 22 16:22:14 2025

@author: pxb20160
"""


#IMPORTS
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\Mechanistic_suggestion.xlsx", sheet_name = "mech")
df = pd.DataFrame(df)
df = df.dropna(subset=['Exp Num'])
#df = df[(df["Exp Num"] > 1)]

#ALL EXPERIMENTS
#Screening (LHS)
df_LHS = df[df["Method"] == "LHS"]
x = df_LHS["Exp Num"].to_numpy().ravel()
y = df_LHS["Hypervolume"].to_numpy().ravel()
plt.plot(x, y, label='LHS')

#Mechanistic
Mech = df[df["Method"] == "Mech"]
x1 = Mech["Exp Num"].to_numpy().ravel()
y1 = Mech["Hypervolume"].to_numpy().ravel()
plt.scatter(x1, y1, label='Mech', marker='*', color = "g")

# Labels
plt.ylabel("Hypervolume", fontsize=12)
plt.xlabel("Number of experiments", fontsize=12)

# Fix x-ticks
plt.xticks(sorted(set(x) | set(x1)))  

# Legend and Show
plt.legend()
plt.show()