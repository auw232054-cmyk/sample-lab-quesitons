import pandas as pd
import numpy as np
new_file=pd.read_excel(r"C:\Users\LENOVO\Downloads\employee_data.xlsx")
print(new_file.head(5))
print(new_file.isnull().sum())
new_file['Department']=new_file['Department'].fillna('unknown')
new_file['Age']=new_file['Age'].fillna(new_file['Age'].mean())
new_file['Salary']=new_file['Salary'].fillna(new_file['Salary'].mean())
new_file['Experience']=new_file['Experience'].fillna(new_file['Experience'].mean())
new_file=new_file.drop_duplicates()
new_file.to_excel("cleaned_employee_data.xlsx",index=False)
print(new_file)