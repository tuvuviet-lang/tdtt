n=list(map(int,input().split()))
list=[]
for i in n:
    list.append(i)
    list.sort()
print(*list)