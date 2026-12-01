numbers = [12, 7, -4, 12, 18, 5, -3, 8, 18]
non_negatives=[]
uniques=[]
even_sum=0
negative_count=0
for i in numbers:
    if i<0:
        continue
    else:
        non_negatives.append(i)
for i in non_negatives:
    if i in uniques:
        continue
    else:
        uniques.append(i)
for i in non_negatives:
    if i%2==0:
      even_sum+=i
for i in numbers:
    if i<0:
        negative_count+=1
print("numbers in requiered index:",numbers[1:8:2])
print("sum of even numbers:",even_sum)
print("amount of negative numbers:",negative_count)
print("list of all non negative numbers:",non_negatives)
print("list of all unique numbers:",uniques)