import pandas as pd

df = pd.DataFrame({'Name': ['John', 'Jane', 'Peter'],
                   'Age': [30, 25, 40]})

df.to_excel('sample.xlsx', index=False)
