a=[]
dict={}
x=int(input("enter the element you wnt to insert:"))
for i in range(x):
    n=(input(f"enter number{i+1}:")) 
    a.append(n)

for j in a:
    if j in dict:
        dict[j]+=1
    else:
        dict[j]=1
for key,value in dict.items():
    