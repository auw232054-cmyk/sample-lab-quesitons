number=int(input("Enter the number:"))
total_count=0
even_count=0
odd_count=0
five_three_divisible=0
if number<0:
    print("invalid number")
else:
    for i in range(1,number+1):
       total_count+=i
       if i%2==0:
         even_count+=i
       else:
         odd_count+=1
       if i%3==0 and i%5==0:
          five_three_divisible+=i

evarage=total_count/number
print(total_count)
print(even_count)
print(odd_count)
print(evarage)