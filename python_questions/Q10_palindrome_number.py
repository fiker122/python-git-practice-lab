def is_palindrome(x):
    if x < 0:
        return False

    original = x
    reversed_number = 0

    while x > 0:
        last_digit = x % 10
        reversed_number = reversed_number * 10 + last_digit
        x = x // 10

    return original == reversed_number


number = int(input("Enter an integer: "))
print(is_palindrome(number))
