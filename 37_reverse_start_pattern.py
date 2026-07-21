num=int(input("Enter any number = "))
if(num<=0):
     print("Please enter only positive number.")
else: 
     ## first method
     for i in range(num, 0, -1):
          print(i*"*")