"""
Created on Mon Jul  7 12:40:45 2025
"""
#================================================================================
# ONE SAMPLE Z TEST
#================================================================================

import pandas as pd
df  =  pd.read_csv("D:\\My Classes\\ExcelR\\Sessions ExcelR\\Revised_DS\\Day 11 - Hypothesis Testing -  One Sample and Two sample Z test\\Bulbs_Lifespan.csv")
df

df["Lifespan (Hours)"].describe()


from statsmodels.stats.weightstats import ztest

# Given data
population_mean = 1000  # Hypothesized population mean
alpha = 0.05  # Level of significance

# Step 1: Perform a one-sample Z-test
z_stat, p_value = ztest(df["Lifespan (Hours)"], 
                        value=population_mean, alternative='smaller') # greater --> >, two-sided


z_stat

#===============================================================
if p_value < alpha:
    print("Ho is rejected and H1 is accepted")
else:
    print("H1 is rejected and Ho is accepted")

#===============================================================



#================================================================================
# TWO SAMPLE Z TEST
#================================================================================

import pandas as pd
df  =  pd.read_csv("D:\\My Classes\\ExcelR\\Sessions ExcelR\\Revised_DS\\Day 11 - Hypothesis Testing -  One Sample and Two sample Z test\\ecommerce_two_sample_ztest_dataset.csv")
df

df["Group"].value_counts()


em_group = df['Purchase_Value'][df["Group"] == "Email Marketing"]
sm_group = df['Purchase_Value'][df["Group"] == "Social Media Ads"]

from statsmodels.stats.weightstats import ztest

# Perform the two-sample Z-test
z_stat, p_value = ztest(em_group, sm_group, alternative='two-sided')
z_stat

if p_value < alpha:
    print("Ho is rejected and H1 is accepted")
else:
    print("H1 is rejected and Ho is accepted")

#===============================================================




