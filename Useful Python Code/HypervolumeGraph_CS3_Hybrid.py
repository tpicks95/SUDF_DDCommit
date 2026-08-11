# -*- coding: utf-8 -*-
"""
Created on Wed Jan 22 16:22:14 2025

@author: pxb20160
"""


#IMPORTS
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\hybrid.xlsx", sheet_name = "combined_df")
df = pd.DataFrame(df)
df = df.dropna(subset=['Exp Num'])
#df = df[(df["Exp Num"] > 1)]

#ALL EXPERIMENTS
#Screening (LHS)
df_LHS = df[df["Method"] == "LHS"]
x = df_LHS["Exp Num"].to_numpy().ravel()
y = df_LHS["Hypervolume"].to_numpy().ravel()
plt.plot(x, y, label='LHS')

#gPROMS
df_gPROM = df[df["Method"] == "gPROMS"]
x1 = df_gPROM["Exp Num"].to_numpy().ravel()
y1 = df_gPROM["Hypervolume"].to_numpy().ravel()
plt.plot(x1, y1, label='gPROMS')

#Hybrid
df_Hybrid = df[df["Method"] == "Hybrid"]
x2 = df_Hybrid["Exp Num"].to_numpy().ravel()
y2 = df_Hybrid["Hypervolume"].to_numpy().ravel()
plt.scatter(x2, y2, label='Hybrid', marker='*', color = "g")

# Labels
plt.ylabel("Hypervolume", fontsize=12)
plt.xlabel("Number of experiments", fontsize=12)

# Fix x-ticks
plt.xticks(sorted(set(x) | set(x1) | set(x2))) 

# Legend and Show
plt.legend()
plt.show()