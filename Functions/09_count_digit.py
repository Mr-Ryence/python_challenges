def count_digit():
     num=int(input("Enter any number: "))
     count=0
     if(num==0):
          count="There are no digit."
     elif(num>0):
          while(num!=0):
               num=num//10
               count+=1   
     else: 
          num=num*(-1)
          while(num!=0):
               num=num//10
               count+=1
     print(f"Total number of digit is : {count}")
     
count_digit()
