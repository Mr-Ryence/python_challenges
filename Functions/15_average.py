
def average(*args):
     sum=0
     count=0
     for i in args: 
          sum+=i
          count+=1
     avg=sum/count
     return avg
print(f"The average of number is : ", average(10, 30, 4, 40))
print(f"The average of number is : ", average(10, 30, 4, 40, 16))
     