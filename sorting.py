#sorting
# def sort_list_ascending(input_list):
#     return sorted(input_list)
# numbers=[5,6,8,2]
# sorted_numbers=sort_list_ascending(numbers)

# print("original:",numbers)
# print("sorted:",sorted_numbers)

a=[2,5,7,4,1,3]
def sort_list(a):
    for i in range(len(a)):
        for j in range(i+1,len(a)):
            if a[i]>a[j]:
                a[i],a[j]=a[j],a[i]
    return a
print("sorted list in ascending order:",sort_list(a)) 