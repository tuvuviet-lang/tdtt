a=int(input())
if a==0:
  print("Nhap so nguyen duong")
elif a==1:
  print("1 2")
else:
  f1,f2=0,1
  dem=1
  while f2<a:
    if a-f2<0: 
      f1,f2=f2,f1+f2
      dem+=1
      break
    
  print(f"{f2} {dem}")

    
  
  
