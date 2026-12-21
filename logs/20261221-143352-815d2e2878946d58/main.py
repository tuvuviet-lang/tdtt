n=list(map(int,input().split()))
list=[]
for i in n:
  if n[i]<n[i+1]:
    list.append(i)
print(list)