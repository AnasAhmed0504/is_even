num = int(input('Enter a number: '))

if num < 10_000:
    print('This number is small.')

else:
    digit1 = num % 10
    digit2 = num % 100
    digit3 = num % 1000

    sum = digit1 + digit2 + digit3

    if sum %2 == 1:
        print('This is a great number.')

    else:
        if digit1 or digit2 or digit3 % 2 == 1:
            print('This is a good number.')

        else:
            print('This is a bad number.')

