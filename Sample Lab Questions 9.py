import pandas as pd
import numpy as np
data = {
"Name": ["Amina", "Maya", "Lina", "Nora", "Sara"],
"Quiz": [18, 12, 16, 9, 15],
"Midterm": [25, 19, 28, 15, 22],
"Final": [45, 31, 40, 25, 38]
}
data_table=pd.DataFrame(data)
print(data_table)
data_table['total']=data_table['Quiz']+data_table['Midterm']+data_table['Final']
data_table['average']=data_table['total']/3
data_table['status']=np.where(data_table['total']>=50,'pass','fail')
passed_students=data_table[data_table['status']=='pass']
print(data_table)
print(passed_students)
data_table.to_excel("path",index=False)
