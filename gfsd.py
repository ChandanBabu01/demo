a=int(input("Enter Number"))
def is_prime(n):
    if n <= 1:
        print("not prime")
        return
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            print("not prime")
            return
    print("prime")

is_prime(a)