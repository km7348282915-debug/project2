import pandas as pd
s1=pd.read_csv("mydata.csv")
s2=s1.fillna(3)
print(s2)
