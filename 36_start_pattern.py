num=int(input("Enter any number = "))
## first method
# for i in range(1, num+1, 1):
#      print(i*"*")

## second method
if(num<=0):
     print("please enter only positive number.")
else: 
     i=1
     while(i<=num):
          print(i*"*")
          i+=1
