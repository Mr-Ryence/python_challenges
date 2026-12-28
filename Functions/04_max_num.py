def maximum(): 
     n1=int(input("Enter the first number : "))
     n2=int(input("Enter the second number : "))
     n3=int(input("Enter the third number : "))
     if(n1>n2 and n1>n3):
          max=n1
     elif(n2>n1 and n2>n3):
          max=n2
     else: 
          max=n3
     print(f"The maximum number is {max}.")
maximum()