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
eLN = "PICKL-96"

#YIELD EXTRACTOR
#Preparing the dataframe
df = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\Lovastatin.xlsx", sheet_name = eLN)
df = pd.DataFrame(df)
df = df[(df["Conc (g/kg)"] <= 231)] #210 g/kg plus 10%
df = df[(df["Notes"] != "Blank")] #Removes HPLC blanks
conc_df = df["Conc (g/kg)"]

i_mass = 52.5
e1_conc = conc_df.iloc[-1]
e2_conc = conc_df.iloc[-2]
e3_conc = conc_df.iloc[-3]
e_conc = statistics.mean((e1_conc, e2_conc, e3_conc))
e_mass = e_conc*0.5

yield_mass = (i_mass - e_mass) / i_mass
print(yield_mass)