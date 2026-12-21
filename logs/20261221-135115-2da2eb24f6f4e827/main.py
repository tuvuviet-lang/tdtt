a=int(input())
f1,f2=0,1
dem=1
while f2<a:
  f1,f2=f2,f1+f2
  dem+=1
if a==0:
  print("Nhap so nguyen duong")
  

print(f"{f2} {dem}")
  
  
