# -*- coding: utf-8 -*-
"""
Created on Wed Jan 22 16:22:14 2025

@author: pxb20160
"""


#IMPORTS
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\Bayesian.xlsx", sheet_name = "sheet2")
df = pd.DataFrame(df)
df = df.dropna(subset=['Exp Num'])
#df = df[(df["Exp Num"] > 1)]

#ALL EXPERIMENTS
# Screening (LHS)
df_LHS = df[df["DoE Method"] == "LHS"]
x = df_LHS["Exp Num"].to_numpy().ravel()
y = df_LHS["Hypervolume"].to_numpy().ravel()
plt.plot(x, y, label='LHS')

# Bayesian Optimization
df_BO = df[df["DoE Method"] == "BO1"]
x1 = df_BO["Exp Num"].to_numpy().ravel()
y1 = df_BO["Hypervolume"].to_numpy().ravel()
plt.scatter(x1, y1, label='Hybrid', marker='*', color = "g")

# Labels
plt.ylabel("Hypervolume", fontsize=12)
plt.xlabel("Number of experiments", fontsize=12)

# Fix x-ticks
plt.xticks(sorted(set(x) | set(x1)))  

# Set y-axis limits
plt.ylim(1.204, 1.205)

# Legend and Show
plt.legend()
plt.show()


#JUST BAYESIAN
df_BO = df[(df["DoE Method"] != "LHS")]
x1 = df_BO[["Exp Num"]].to_numpy().ravel()
y1 = df_BO[["Hypervolume"]].to_numpy().ravel()
plt.plot(x1, y1, label='Bayesian', color='orange')
plt.ylabel("Hypervolume", fontsize=12)
plt.xlabel("Number of experiments", fontsize=12)
plt.xticks(x1)
plt.show()