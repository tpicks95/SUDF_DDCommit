# -*- coding: utf-8 -*-
"""
Created on Tue Nov  5 09:47:08 2024

@author: pxb20160
"""
import statistics
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np



#SET THE EXPERIMENT NAME OF EXPERIMENT JUST COMPLETED
eLN = "PICKL76"

#YIELD EXTRACTOR
#Preparing the dataframe
df = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\Lovastatin.xlsx", sheet_name = eLN)
df = pd.DataFrame(df)
df = df[(df["Conc (g/kg)"] <= 231)] #210 g/kg plus 10%
df = df[(df["Notes"] != "Blank")] #Removes HPLC blanks
conc_df = df["Conc (g/kg)"]
i_conc = 210
e1_conc = conc_df.iloc[-1]
e2_conc = conc_df.iloc[-2]
e3_conc = conc_df.iloc[-3]
e_conc = statistics.mean((e1_conc, e2_conc, e3_conc))
yield_conc = (i_conc - e_conc) / i_conc
print(yield_conc)