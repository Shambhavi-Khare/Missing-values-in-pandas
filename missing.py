import pandas as pd
 
Data={'Name':('Shubhi',None,'arunita'),
      'Age':(19,None,25),
      'Salary':(50000,None,30000)}


df=pd.DataFrame(Data)
print(df)

print(df.isnull().sum())
