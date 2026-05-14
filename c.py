
nums=[1,2,3,4,4,1,7]       
dic={}
for i in nums:
    dic[i]=dic.get(i,0) +1
for i in dic.values():
    if i>1:
        print(True)
print(False)