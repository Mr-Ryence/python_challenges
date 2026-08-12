def s_sum(n):
     sum=0
     for i in range(1, n+1, 1):
          sum=sum+(i*i)
     return sum
print(s_sum(10))