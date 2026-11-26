n = int(input("Enter number of teams: "))
standings = []

for i in range(n):
    print(f"\nTeam {i + 1}:")
    name = input("  Team Name: ")
    w = int(input("  Wins: "))
    d = int(input("  Draws: "))
    l = int(input("  Losses: "))
    gf = int(input("  Goals Scored: "))
    ga = int(input("  Goals Conceded: "))

    played = w + d + l
    pts = (w * 3) + d
    gd = gf - ga
    standings.append((pts, gd, name, played, w, d, l))

standings.sort(reverse=True)

print("\n=======================================================")
print("Rank  Team            P    W    D    L    GD     Pts")
print("=======================================================")
for idx, team in enumerate(standings):
    pts, gd, name, played, w, d, l = team
    print(f"{idx + 1:<5} {name:<15} {played:<4} {w:<4} {d:<4} {l:<4} {gd:<+6} {pts:<4}")
print("=======================================================")
