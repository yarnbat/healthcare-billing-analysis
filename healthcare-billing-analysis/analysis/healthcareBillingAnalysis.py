import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('data/healthcare_dataset.csv')
print(df.info())

df["Discharge Date"] = pd.to_datetime(df["Discharge Date"])
df["Date of Admission"] = pd.to_datetime(df["Date of Admission"])

#No missing data, dates have been converted to datetime format

#Defining high cost patients (top 20% by billing amount)
threshold = df["Billing Amount"].quantile(0.80)
df["high_cost"] = df["Billing Amount"] >= threshold

#Calculating length of stay
df["length_of_stay"] = (df["Discharge Date"] - df["Date of Admission"]).dt.days

#Analyzing length of stay vs high cost status
high_cost_los = df.groupby("high_cost", as_index= False)["length_of_stay"].agg(["mean" , "median", "count"])
print("Average length of stay for high cost patients:", high_cost_los)

"""It seems there isn't a significant difference in length of stay between high cost and non-high cost patients.
However, further analysis could be done to explore other factors influencing costs.
If both kind of patients have similar lengths of stay, perhaps the high costs are driven by other factors such as
treatments, procedures, or complications during the stay."""

admission_v_cost = df.groupby("Admission Type")["high_cost"].mean().reset_index().sort_values("high_cost", ascending=False)  
print("High cost by admission type:", admission_v_cost)

"""It also seems admission types do not have a significant impact on the likelihood of being a high cost patient.
Further analysis could explore specific procedures, diagnoses, or categories associated with high costs."""

condition_v_cost = df.groupby("Medical Condition")["high_cost"].mean().reset_index().sort_values("high_cost", ascending=False)
print("Top 10 conditions by high cost likelihood:", condition_v_cost)

"""Well, that didn't work either. Medical conditions don't seem to have a significant impact on high cost likelihood."""

blood_type_v_cost = df.groupby("Blood Type")["high_cost"].mean().reset_index().sort_values("high_cost", ascending=False)
print("High cost by blood type:", blood_type_v_cost)

"""That could have been fun, but blood type doesn't seem to influence high cost likelihood either.
Maybe I check by age now"""

#Separating Age Groups
df["age_group"] = pd.cut(df["Age"], bins=[0, 40, 60, 80, 120], labels=["<40", "40-59", "60-79", "80+"])

age_v_cost = df.groupby("age_group")["high_cost"].mean().reset_index().sort_values("high_cost", ascending=False)
print("High cost by age group:", age_v_cost)

"""Maybe it's more wise to remove the binary high cost variable and just analyze the billing amounts directly."""

avg_billing_by_age = df.groupby("age_group")["Billing Amount"].mean().reset_index().sort_values("Billing Amount", ascending=False)
print("Average billing amount by age group:", avg_billing_by_age)

"""It seems age does have a bit of an impact on billing amounts, with older age groups tending to have lowerer average bills.
On average, patients under 40 spend about $300 more than those 80 and older, with adults in between those ages relatively spending similar amounts.
However, difference are relatively small, suggesting age alone is not a major driver of billing amounts."""

avg_billing_by_admission = df.groupby("Admission Type")["Billing Amount"].mean().reset_index().sort_values("Billing Amount", ascending=False)
print("Average billing amount by admission type:", avg_billing_by_admission)

"""Elective admissions have the highest average billing amounts, followed by urgent and emergency admissions,
leading them by only a hundred dollars on average."""

avg_billing_by_condition = df.groupby("Medical Condition")["Billing Amount"].mean().reset_index().sort_values("Billing Amount", ascending=False).head(10)
print("Top 10 medical conditions by average billing amount:", avg_billing_by_condition)

"""Certain medical conditions do seem to lead to higher average billing amounts.
For example, Obesity and Diabetes are associated with the highest average bills,
potentially due to the complexity and chronic nature of these conditions requiring more extensive care.
Chronic conditions seem to be more expensive on average than the least expensive condition, Cancer.
Surprisingly, Cancer is the least expensive condition on average, possibly due to effective 
treatment protocols or shorter hospital stays, while asthma conditions also lead to higher costs"""


avg_billing_by_insurance = df.groupby("Insurance Provider")["Billing Amount"].mean().reset_index().sort_values("Billing Amount", ascending=False)
print("Average billing amount by insurance type:", avg_billing_by_insurance)

"""Here, Medicare seems to cost about $250 more on average than United Healthcare.
This could be due to differences in coverage, negotiated rates, or patient demographics 
associated with each insurance provider."""

#Analyzing cost per day

df["cost_per_day"] = df["Billing Amount"] / df["length_of_stay"].replace(0, np.nan)

avg_cost_per_day_by_age = df.groupby("age_group")["cost_per_day"].mean().reset_index().sort_values("cost_per_day", ascending=False)
print("Average cost per day by age group:", avg_cost_per_day_by_age)


"""Negliglible differences in cost per day by age group."""

avg_cost_per_day_by_admission = df.groupby("Admission Type")["cost_per_day"].mean().reset_index().sort_values("cost_per_day", ascending=False)
print("Average cost per day by admission type:", avg_cost_per_day_by_admission)

"""Negliglible differences in cost per day by admission type."""

avg_cost_per_day_by_condition = df.groupby("Medical Condition")["cost_per_day"].mean().reset_index().sort_values("cost_per_day", ascending=False).head(10)
print("Top 10 medical conditions by average cost per day:", avg_cost_per_day_by_condition)

"Negliglible differences in cost per day by medical condition."""

#Analyzing distribution of billing amounts


plt.figure(figsize=(10,6))
plt.hist(df["Billing Amount"], bins=50, color='skyblue', edgecolor='black')
plt.title("Distribution of Billing Amounts")
plt.xlabel("Billing Amount")
plt.ylabel("Number of Patients")
plt.grid(axis='y', alpha=0.75)
plt.show()

"""The distribution of billing amounts appears to be quite even."""

plt.figure(figsize=(10,6))
plt.hist(df["cost_per_day"].dropna(), bins=50, color='salmon', edgecolor='black')
plt.title("Distribution of Cost Per Day")
plt.xlabel("Cost Per Day")
plt.ylabel("Number of Patients")
plt.grid(axis='y', alpha=0.75)
plt.show()

"""The distribution of cost per day appears to have a long tail to the right, indicating that while most patients incur moderate daily costs,
there are a few patients with significantly higher daily costs, which could be due to intensive treatments or complications during their hospital stay."""


#Checking for variability in billing amounts within groups using IQR
def iqr_analysis(group, column):
    Q1 = group[column].quantile(0.25)
    Q3 = group[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    return lower_bound, upper_bound
iqr_billing_by_condition = df.groupby("Medical Condition").apply(lambda x: iqr_analysis(x, "Billing Amount")).reset_index()
iqr_billing_by_condition.columns = ["Medical Condition", "IQR_Billing_Amount"]
print("IQR analysis of billing amounts by medical condition:", iqr_billing_by_condition)

"""While there is some variability in billing amounts within medical conditions, the IQR analysis 
indicates that most conditions have a relatively narrow range of billing amounts."""

iqr_cost_per_day_by_condition = df.groupby("Medical Condition").apply(lambda x: iqr_analysis(x, "cost_per_day")).reset_index()
iqr_cost_per_day_by_condition.columns = ["Medical Condition", "IQR_Cost_Per_Day"]
print("IQR analysis of cost per day by medical condition:", iqr_cost_per_day_by_condition)

"""Similarly, the IQR analysis for cost per day also indicates that most medical conditions have a relatively narrow range of daily costs,
suggesting that while there are outliers, the majority of patients within each condition incur similar daily
costs."""

iqr_billing_by_age = df.groupby("age_group").apply(lambda x: iqr_analysis(x, "Billing Amount")).reset_index()
iqr_billing_by_age.columns = ["age_group", "IQR_Billing_Amount"]
print("IQR analysis of billing amounts by age group:", iqr_billing_by_age)

"""There is some variability in billing amounts within age groups, but the IQR analysis indicates that most age groups 
have a relatively narrow range of billing amounts."""

iqr_cost_per_day_by_age = df.groupby("age_group").apply(lambda x: iqr_analysis(x, "cost_per_day")).reset_index()
iqr_cost_per_day_by_age.columns = ["age_group", "IQR_Cost_Per_Day"]
print("IQR analysis of cost per day by age group:", iqr_cost_per_day_by_age)

"""And much of the same can be said for cost per day within age groups, with most age groups having a relatively narrow range of daily costs."""


