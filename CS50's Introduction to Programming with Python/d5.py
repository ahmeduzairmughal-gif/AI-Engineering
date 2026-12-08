def main():
    units = int(input("Units used: "))
    if units < 0:
        print("Units can't be negative.")
    else:
        print(f"Bill: Rs {bill(units):,}")


def bill(units):
    if units <= 100:
        return units * 10
    elif units <= 300:
        return 100 * 10 + (units - 100) * 15
    else:
        return 100 * 10 + 200 * 15 + (units - 300) * 20


main()