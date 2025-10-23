size1 = int(input())
lst1 = list(map(int, input().split()))
size2 = int(input())
lst2 = list(map(int, input().split()))
#taking inputs, two size of the list and two lists
def merged_median(a: list, b: list):
    '''The function takes 2 lists as inputs and return the median as a float with one decimal place'''
    c = [] #create c first to avoid NoneType error I got earlier
    c.extend(a) #merge a into c
    c.extend(b) #merge b into c
    c.sort() #sort in ascending order
    a = c #call it c because i was calling it a earlier, I don't want to mess up the code
    if (size1+size2)%2 == 0: #check to see if the size is even, if yes we take the mean of the two numbers with the index (size1+size2)//2 and (size1 +size2)//2 -1 as the median
        return f"{(a[len(a)//2]+a[len(a)//2-1])/2:.1f}"
    else:
        return f'{a[len(a)//2]:.1f}' #if it's odd we take median with the number of index = len of list //2

print(merged_median(lst1, lst2))
