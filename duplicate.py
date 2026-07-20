#duplicate

a=[]
x=int(input("enter the element you wnt to insert:"))
for i in range(x):
    n=(input(f"enter number{i+1}:")) 
    a.append(n)
for j in range(len(a)):
    count=0
    for k in range(j+1,len(a)):
        if a[j]==a[k]:
            count=count+1
    print(count)
    
   
 