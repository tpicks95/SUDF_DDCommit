import pandas as pd
import numpy as np
from pymoo.indicators.hv import HV

# Load data
Z0 = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\Bayesian.xlsx", sheet_name="sheet2")
Y0 = Z0[['DeltaD90', 'Yield']]
normalized_Y0 = (Y0 - Y0.min()) / (Y0.max() - Y0.min())

# Inverting Yield so that we minimize both objectives
solutions = normalized_Y0[['DeltaD90', 'Yield']].copy()
solutions['Yield'] = -solutions['Yield']

# Reference point (slightly worse values than what is achievable in the unit cube)
reference_point = [1.1, 0.1]

# Create the hypervolume object
hv = HV(ref_point=reference_point)

# Calculate hypervolume for each row iteratively
hypervolume_values = []
for i in range(1, len(solutions) + 1):
    subset = solutions.iloc[:i].to_numpy()
    hypervolume_values.append(hv.do(subset))

# Store results in DataFrame
Z0['Hypervolume'] = hypervolume_values