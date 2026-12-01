products = {
"rice": 75,
"milk": 90,
"bread": 55,
"egg": 15,
"apple": 180,
"oil": 190,
"sugar": 130,
"salt": 45,
"soap": 60,
"tea": 220 }
ordered_items={}
for key,value in products.items():
    print(f"{key}:{value}")

while True:
    product_order=(input("enter the product:"))
    if product_order.lower()=='done':
        break
    elif product_order not in products:
            print("invalid")
            continue
    product_qunatity=int(input("enter the amount:"))
    
    if product_qunatity<0: 
        continue
    if product_order in ordered_items:
        ordered_items[product_order]+=product_qunatity
    else:
        ordered_items[product_order]=product_qunatity
print(ordered_items)

