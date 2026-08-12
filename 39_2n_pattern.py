# WAP  in python to print the following pattern
# 1+2^2+3^3+4^4+......+n^n 
def sum(n):
     add=0
     for i in range(1, n+1, 1):
          add=add+(i**i)
     return add 
print(sum(5))