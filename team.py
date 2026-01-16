print("<<<WELCOME TO MY SCORE SYSTEM FOR TEAM>>>")

teams = {
    "Team A": 0,
    "Team B": 0,
    "Team C": 0,
    "Team D": 0
}


def get_points(position):
    if position == 1:
        return 10
    elif position == 2:
        return 7
    elif position == 3:
        return 5
    else:
        return None


def add_team_score():
    team = input("Enter team name: ")
    position = int(input("Enter position (1-3): "))

    points = get_points(position)

    if points is None:
        print("Invalid position")
        return

    if team in teams:
        teams[team] += points
        print(team, "earned", points, "points")
    else:
        print("Team not found")


def show_scores():
    print("\nTeam Scores:")
    for team in teams:
        print(team, ":", teams[team])


while True:
    print("\n1. Add Team Score")
    print("2. Show Scores")
    print("3. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_team_score()
    elif choice == "2":
        show_scores()
    elif choice == "3":
        break
    else:
        print("Invalid choice")
