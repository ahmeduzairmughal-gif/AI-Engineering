day = input("Day: ").strip().lower()

match day:
    case "saturday" | "sunday":
        print("Weekend")
    case "monday" | "tuesday" | "wednesday" | "thursday" | "friday":
        print("Weekday")
    case _:
        print("That's not a day!")