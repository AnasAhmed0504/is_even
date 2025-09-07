num = int(input('Enter a number: '))

if num % 2 == 0:
    print(num % 10)

elif num % 2 == 1:
    if num < 1_000:
        print(num % 100)
    elif num < 1_000_000:
        print(num % 10_000)
    else:
        print(-num)