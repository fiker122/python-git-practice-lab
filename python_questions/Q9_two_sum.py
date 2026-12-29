def two_sum(nums, target):
    seen = {}

    for index, number in enumerate(nums):
        needed = target - number

        if needed in seen:
            return [seen[needed], index]

        seen[number] = index


numbers = list(map(int, input("Enter numbers: ").split()))
target = int(input("Enter target: "))

print(two_sum(numbers, target))