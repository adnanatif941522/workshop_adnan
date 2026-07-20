#WAP thst takes a list and a element as argumnets and returns the index of the element from the list

def search(l1,element):
    for i in range(len(l1)):
      if l1[i]==element:
        return l1.index(element)
      else:
        return "element does not exist"

l1=[1,2,3,5,7,9]
a=int(input("enter a number:"))
print(search(l1,a))