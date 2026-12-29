def move_zeroes(nums):
    position = 0

    for number in nums:
        if number != 0:
            nums[position] = number
            position += 1

    while position < len(nums):
        nums[position] = 0
        position += 1

    return nums

numbers = list(map(int, input("n: ").split()))

move_zeroes(numbers)

print(numbers)