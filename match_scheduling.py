# Input1: Number of teams
# Input2: Name of the teams
# Input3: Number of matches between the same team
# Output: List of matches between the teams
# Do not use any built-in functions or libraries for combinations or permutations. Implement the logic manually.
"""
Input Format: 
Enter the number of teams: 3
Enter the name of team 1: TeamA
Enter the name of team 2: TeamB
Enter the name of team 3: TeamC
Enter the number of times each team should play against each other: 2

output format:
Match 1: TeamA vs TeamB
Match 2: TeamA vs TeamC
"""
# Function to generate matches
def generate_matches(teams, num_matches):
    matches = []
    for i in range(len(teams)):
        for j in range(i + 1, len(teams)):
            for k in range(num_matches):
                matches.append(f"{teams[i]} vs {teams[j]}")
    return matches
def main():
    num_teams = int(input("Enter the number of teams: "))
    teams = []
    for i in range(num_teams):
        team_name = input(f"Enter the name of team {i + 1}: ")
        teams.append(team_name)
    num_matches = int(input("Enter the number of times each team should play against each other: "))
    matches = generate_matches(teams, num_matches)
    for index, match in enumerate(matches):
        print(f"Match {index + 1}: {match}\n")
if __name__ == "__main__":
    main()