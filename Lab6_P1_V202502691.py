number = int(input())
numbers = list(map(int, input().split()))
# taking inputs


def list_operations(numbers):
    '''The function takes a list of numbers as input and prints out the sum of the numbers,
    the minimum, the maximum number and the reversed order of the list'''
    print(sum(numbers)) #sum
    print(min(numbers)) #smallest number
    print(max(numbers)) #highest number
    print(*reversed(numbers)) #reversed list with no bracket by using '*

list_operations(numbers) #calling the function
