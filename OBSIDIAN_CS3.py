from obsidian import Campaign, ParamSpace, Target
from obsidian.parameters import Param_Categorical, Param_Ordinal, Param_Continuous
import pandas as pd
#CAMPAIGN

#INITIALISATION
params = [
    Param_Continuous('Seed SS', 1.2, 1.5),
    Param_Continuous('Seed Mass (%)', 0, 5),
    Param_Ordinal('Seed Size', ['small', 'big']),
    Param_Continuous('Cooling Rate (°C/min)', 0, 0.5),
    Param_Continuous('Antisolvent Flow Rate (mL/min)', 3, 10)
    ]

X_space = ParamSpace(params)

target = [
    Target('DeltaD90', aim='min'),
    Target('Yield', aim='max'),
]

campaign = Campaign(X_space, target)
X0 = campaign.designer.initialize(16, 'LHS')




#ADD DATA
Z0 = pd.read_excel(r"I:\Science\SIPBS\cmac\Thomas Pickles\CS3\Bayesian.xlsx")
#Z0 = Z0.iloc[0:20, :] #SELECTING CERTAIN ITERATIONS

X0 = Z0[['Seed SS', 'Seed Mass (%)', 'Seed Size', 'Cooling Rate (°C/min)', 'Antisolvent Flow Rate (mL/min)']]
Y0 = Z0[['DeltaD90', 'Yield']]

normalized_Y0=(Y0-Y0.min())/(Y0.max()-Y0.min())
normalized_Z0 = pd.concat([X0, normalized_Y0], axis=1)
campaign.add_data(normalized_Z0)

cam = campaign.data



#OPTIMISATION
campaign.fit()
#X_suggest, eval_suggest = campaign.optimizer.suggest(acquisition = [{'NEHVI':{'ref_point':[-350, -20]}}, 'SF'])

#EXPLORATIVE SUGGESTIONS
#X_suggest, eval_suggest = campaign.suggest(m_batch=1)

#EXPLOITATIVE SUGGESTIONS/ OPTIMAL CONDITIONS FOR JOINT OBJECTIVE
X_suggest, eval_suggest = campaign.suggest(acquisition = ['Mean'])



df_suggest = pd.concat([X_suggest, eval_suggest], axis=1)


