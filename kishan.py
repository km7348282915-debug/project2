import pandas as pd
di={"name":["ankit","dev","himanshu"],
    "roll_no":[1,2,3],
    "branch":["ETCE","cse","ds"]}
s1=pd.DataFrame(di,[1,2,3])
s1.to_csv("mydata.csv")
print(s1)
