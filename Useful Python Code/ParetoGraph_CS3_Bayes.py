# -*- coding: utf-8 -*-
"""
Created on Thu Mar 27 08:44:19 2025

@author: pxb20160
"""
#INSTALLING LIBRARIES
import pandas as pd
import matplotlib.pyplot as plt

#LOADING DATA
df = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\Bayesian.xlsx", sheet_name = "sheet2")
df = pd.DataFrame(df)
df = df.dropna(subset=['Exp Num'])

# PLOT
#Screening (LHS)
df_LHS = df[df["Method"] == "LHS"]
x = df_LHS["Yield"].to_numpy().ravel()
y = df_LHS["DeltaD90"].to_numpy().ravel()
plt.scatter(x, y, label='LHS', alpha=0.7)

#Bayesian
BO = df[df["Method"] == "BO"]
x1 = BO["Yield"].to_numpy().ravel()
y1 = BO["DeltaD90"].to_numpy().ravel()
plt.scatter(x1, y1, label='BO', color = "r", alpha=0.7)

#Bayesian
BO_best = df[df["Exp Num"] == 21]
x2 = BO_best["Yield"].to_numpy().ravel()
y2 = BO_best["DeltaD90"].to_numpy().ravel()
plt.scatter(x2, y2, label='BO', marker='*', color = "g", s=250)

plt.ylabel("DeltaD90 (um)", fontsize=12)
plt.xlabel("Yield", fontsize=12)

plt.legend()
plt.grid(True)
plt.show()