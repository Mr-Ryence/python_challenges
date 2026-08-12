num=int(input("Enter any number: "))
if(num<0):
     print("please enter only positive number.")
else: 
     for i in range(num, 0, -1):
          print(i*"*");