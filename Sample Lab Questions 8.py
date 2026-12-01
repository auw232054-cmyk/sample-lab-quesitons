import numpy as np
sales = np.array([
[120, 150, 135, 170],
[ 80, 95, 110, 105],
[200, 180, 220, 240]])
total_product_sales=(np.sum(sales,axis=1))
total_month_sales=(np.sum(sales,axis=0))
print(total_product_sales)
print(total_month_sales)
print(max(total_product_sales))
print(min(total_month_sales))
new_array=sales.copy()
new_array[new_array<100]=0
print('new array after changing=',new_array)
print('the original array=',sales)
