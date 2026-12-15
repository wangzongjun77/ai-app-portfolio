import pandas as pd

df=pd.read_csv('scores.csv')
print(df)
print(df['score'].mean())
di=df.to_dict()
print(di)
to_df=pd.DataFrame(di)
print(to_df)