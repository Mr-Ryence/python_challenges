def simple_interest():
    p = int(input("Enter the principal value: "))
    t = int(input("Enter the time in year: "))
    r = float(input("Enter the rate in percentage : "))
    if p < 0 or t < 0:
        print("Please enter valid value.")
    elif r <= 0:
        print("Please enter valid rate value.")
    else:
        si = (p * r * t) / 100
        Total = p + si
        print(f"The principal value is : {p}")
        print(f"The simple interest is {si}")
        print(f"The Total amount you have to pay {Total}")


simple_interest()
