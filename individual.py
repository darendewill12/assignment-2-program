print("<<<WELCOME TO MY SCORE SYSTEM FOR INDIVIDUALS>>>")

individuals = {
    "Alex": 0, 
    "Alina": 0,
    "Masha": 0,
    "Anastasia": 0,
    "Polina": 0,
    "Anton": 0,
    "Dima": 0,
    "Kirill": 0,
    "Maksym": 0,
    "Tim": 0,
    "Igor": 0,
    "Sasha": 0,
    "Sato": 0,
    "Shizy": 0,
    "Subaru": 0,
    "Mikasa": 0,
    "Lyiza": 0,
    "Rimuru": 0,
    "SS": 0,
    "Asta": 0,
}


def get_points(position):
    if position == 1:
        return 12
    elif position == 2:
        return 9
    elif position == 3:
        return 7
    elif position == 4:
        return 5
    elif position == 5:
        return 4
    elif position == 6 or position == 7:
        return 3
    elif position >= 8 and position <= 10:
        return 2
    elif position >= 11 and position <= 15:
        return 1
    elif position >= 16 and position <= 20:
        return 0
    else:
        return None


def add_score():
    name = input("Enter competitor name: ")
    position = int(input("Enter finishing position (1-20): "))

    points = get_points(position)

    if points is None:
        print("Invalid position")
        return

    if name not in individuals:
        individuals[name] = 0

    individuals[name] += points
    print(name, "earned", points, "points")


def show_scores():
    print("\nIndividual Scores:")
    for name in individuals:
        print(name, ":", individuals[name])


while True:
    print("\n1. Add Individual Score")
    print("2. Show Scores")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_score()
    elif choice == "2":
        show_scores()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
