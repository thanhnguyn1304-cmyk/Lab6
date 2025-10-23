nums = list(map(int,input().split()))
rm_index = int(input())
to_append = int(input())
to_insert_front = int(input())
target = int(input())
new_value = int(input())
#Taking inputs
def edit_list(nums, rm_index, to_append, to_insert_front, target, new_value):
    '''The function takes a list and remove, append, insert, replace transformation as inputs and print a new list with elements seperated by spaces'''

    try: # remove the number at the wanted index but need to pass when index is out of range
        nums.pop(rm_index)
    except IndexError:
        pass
    nums.append(to_append) #append at last
    nums.insert(0,to_insert_front) #insert at index 0 of the list
    try: # change target to new value but need to pass if target not in list
        nums[nums.index(target)]=new_value
    except:
        pass
    print(*nums) #print out input
edit_list(nums, rm_index, to_append, to_insert_front, target, new_value)