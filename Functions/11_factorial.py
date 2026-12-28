def factorial(num): 
     fact=1
     if(num<0):
          fact="Not define."
     elif (num==0): 
          fact=1
     else: 
          for i in range(1, num+1): 
               fact=fact*i
     print(f"The factorial of {num} is {fact}")

factorial(int(input("Enter any number: ")))