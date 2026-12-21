n=list(map(int,input().split()))
list=[]
for i in n:
  if s[i]<s[i+1]:
    list.append(i)
print(list)