    
#formatted string
#str1="adnan" 
#str2="atif"
#print(f"my name is {str1} {str2}") 
#prime number using loop
a=int(input("enter a number:"))
i=1
prime=0
while i<=a:
    if a%i==0:
        prime=prime+1
        
if (prime==2):
    print("it is a prime number")
else:
    print("it is not a prime number")            
    