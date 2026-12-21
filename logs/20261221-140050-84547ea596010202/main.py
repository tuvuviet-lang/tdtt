a=int(input())
if a==0:
  print("Nhap so nguyen duong")
else:
  f1,f2=0,1
  dem=1
  while f2<a:
      f1,f2=f2,f1+f2
    if f2<a:
      dem+=1
print(f"{f2} {dem}")
  
  
