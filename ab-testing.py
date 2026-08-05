import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

