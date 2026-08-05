import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels.stats.api as sms
from scipy.stats import ttest_1samp, shapiro, levene, ttest_ind, mannwhitneyu, pearsonr, spearmanr, \
    kendalltau, f_oneway, kruskal

df = pd.read_csv(r"data/KAG_conversion_data.csv", encoding= 'unicode_escape')

# To understand the "check_df" function can be used to decide what should we do about the data.

def check_df(dataframe, head=5):
    print("########## Info #############")
    print(dataframe.info())
    print("########## Shape #############")
    print(dataframe.shape)
    print("########## Data Types #############")
    print(dataframe.dtypes)
    print("########## Head of Data #############")
    print(dataframe.head(head))
    print("########## Tail of Data #############")
    print(dataframe.tail(head))
    print("########## Null Values of Data #############")
    print(dataframe.isnull().sum())
    print("########## Describe of the Numerical Datas #############")
    print(dataframe.describe([0, 0.05, 0.50, 0.95, 0.99, 1]).T)

check_df(df)

# Let see the general distribution of the numerical variables

axList = df.hist(bins=20, figsize = (15, 15))
plt.show()

# Preparation of the Data

# dropna() command will help to drop the null values from the data.
print(df.shape)
print(df.isnull().sum())
df.dropna(inplace = True)

# Let check the data
print(df.describe().T)

#----------A/B Testing Model Process--------

# Assumption Control

####################################
# 1. Normal Distribution
####################################

# H0: Normal distribution assumption is true.
# H1: False.

# If p-value < 0.05, H0 = Reject
# If p-value > 0.05 H0 = Cannot Reject.

# Normal Distribution control for Id 939

test_stat, pvalue = shapiro(df.loc[df["xyz_campaign_id"] == 936, "Impressions"])
print("Test Stat = %.4f, p-value = %.4f" % (test_stat, pvalue))

# Normal Distribution control for Id 1178

test_stat, pvalue = shapiro(df.loc[df["xyz_campaign_id"] == 916, "Impressions"])
print("Test Stat = %.4f, p-value = %.4f" % (test_stat, pvalue))

# According to p-values, H0 = Reject

####################################
# Variance Homogeneity Assumption:
####################################

# H0: Variance is homogeneous.
# H1: Variance is not homogeneous.

# If p-value < 0.05, H0 = Reject
# If p-value > 0.05 H0 = Cannot Reject.

test_stat, pvalue = levene(df.loc[df["xyz_campaign_id"] == 936, "Impressions"],
                            df.loc[df["xyz_campaign_id"] == 916, "Impressions"])
print("Test Stat = %.4f, p-value = %.4f" % (test_stat, pvalue))

# According to p-values, H0 =  Cannot Reject

####################################
# Apply of the Hypothesis:
####################################

test_stat, pvalue = mannwhitneyu(df.loc[df["xyz_campaign_id"] == 936, "Impressions"],
                            df.loc[df["xyz_campaign_id"] == 916, "Impressions"])
print("Test Stat = %.4f, p-value = %.4f" % (test_stat, pvalue))

# If p-value < 0.05, H0 = Reject
# If p-value > 0.05 H0 = Cannot Reject.