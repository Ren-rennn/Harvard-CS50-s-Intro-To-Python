color = input("Input Hogwarts Color: ").strip().casefold()

match color:
    case "red":
        print("Gryffindor")
    case "yellow":
        print("Hupplepuff")
    case "blue":
        print("Ravenclaw")
    case "green":
        print("Slytherin")
    case _:
        print("Invalid Color!!!")