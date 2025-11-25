n_terms = int(input("Enter the number of Fibonacci terms you want: "))

a, b = 0, 1
count = 0

if n_terms <= 0:
    print("Please enter a positive integer.")
elif n_terms == 1:
    print("Fibonacci sequence up to", n_terms, ":")
    print(a)
else:
    print("Fibonacci sequence up to", n_terms, ":")
    while count < n_terms:
        print(a, end=" ")
        nth = a + b
        # update values
        a = b
        b = nth
        count += 1
    print()