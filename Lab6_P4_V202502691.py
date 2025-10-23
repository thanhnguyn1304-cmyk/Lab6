lst = list(map(int, input().split()))


# Take input of the list
def classify_mirror_balance(numbers):
    '''The function takes a list of the numbers and print our "Mirror',Balance or Unordered based on the feature of the list'''

    if numbers == numbers[::-1]:  # If the number of the first half equals the second half print Mirror
        print('Mirror')
    elif len(numbers) % 2 == 0 and sum(numbers[: len(numbers) // 2]) == sum(numbers[(len(numbers) // 2):]):
        print('Balance')  # If not mirror but the two halves have the same sum this where length is even

    elif len(numbers) % 2 != 0 and sum(numbers[: len(numbers) // 2]) == sum(numbers[(len(numbers) // 2) + 1:]):
        # If not mirror but the two halves have the same sum this where length is odd
        print('Balance')  # If not the two conditions above print Unordered
    else:
        print('Unordered')


classify_mirror_balance(lst)