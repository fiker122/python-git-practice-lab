def fizz_buzz(n):
    answer = []

    # Go through every number from 1 up to n.
    for number in range(1, n + 1):
        if number % 3 == 0 and number % 5 == 0:
            answer.append("FizzBuzz")
        elif number % 3 == 0:
            answer.append("Fizz")
        elif number % 5 == 0:
            answer.append("Buzz")
        else:
            answer.append(str(number))

    return answer


n = int(input("Enter n: "))
print(fizz_buzz(n))
