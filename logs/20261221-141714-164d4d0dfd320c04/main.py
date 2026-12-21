def classifyNumber(n):
  tong=0
  for i in range(1,n):
   if n%i==0:
     tong+=i
     return tong
n = int(input())
print(classifyNumber(n))
 if tong==n:
  print("0")
 elif tong<n:
  print("-1")
 elif tong>n:
  print("1")