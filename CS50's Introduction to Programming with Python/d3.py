def main():
    yr = int(input("Year: "))
    if is_leap(yr):
        print(f"{yr} is a leap year")
    else:
        print(f"{yr} is not a leap year")
        # TODO: write code...


def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or year % 400 == 0
    
main()