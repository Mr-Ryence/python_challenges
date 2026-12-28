def prime(num):
     x = 1
     if(num<0):
          num=num*(-1)
          for i in range(2, num):
               if num % i == 0:
                    x = i
               else:
                     pass
          if x == 1:
                print("This is a prime number.")
          else:
               print("This is not a prime number.")
     else: 
          for i in range(2, num):
               if num % i == 0:
                    x = i
               else:
                    pass
          if x == 1:
               print("This is a prime number.")
          else:
               print("This is not a prime number.")


prime(int(input("Enter any number: ")))
