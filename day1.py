for i in range(3):
   for j in range(2):
       print(i, j)
# 0 0
# 0 1
# 1 0
# 1 1
# 2 0
# 2 1


for i in range(2):
   for j in range(1,4):
       print(j, end=" ")
   print()
# 1 2 3
# 1 2 3

for i in range(1,4):
   for j in range(1,3):
       print(i*j, end=" ")
   print()
# 1 2
# 2 4
# 3 6


for i in range(3):
   for j in range(3):
       if i == j:
           print("*", end=" ")
       else:
           print("-", end=" ")
   print()
# * - - 
# - * - 
# - - * 


for i in range(2):
   for j in range(3):
       print(j, i)
# 0 0
# 1 0
# 2 0
# 0 1
# 1 1
# 2 1       


for i in range(1,4):
   for j in range(i):
       print("*", end=" ")
   print()
# * 
# * * 
# * * *


for i in range(3):
   for j in range(3):
       print(i+j, end=" ")
   print()
# 0 1 2 
# 1 2 3 
# 2 3 4


for i in range(1,4):
   for j in range(1,4):
       if j <= i:
           print(j, end=" ")
   print()
# 1 
# 1 2 
# 1 2 3 


for i in range(3):
   for j in range(2,5):
       print(i*j)
# 0
# 0
# 0
# 2
# 3
# 4
# 4
# 6
# 8


for i in range(3):
   for j in range(1,4,2):
       print(i, j)
# 0 1
# 0 3
# 1 1
# 1 3
# 2 1
# 2 3 