# PROJECT 9 – SPORTS TOURNAMENT RANKING SYSTEM

## About the Project
The Sports Tournament Ranking System project is designed to track match statistics for participating teams, compute points and goal differences, and sort the league table. It ranks teams primarily by total points and uses goal difference as the tie-breaker.

## Technologies Used
- **Python** – Used to build the tournament points table and ranking program.
- **Lists & Tuples** – Used to store each team's stats tuple inside a standings list and unpack values when printing.
- **Loops** – Used to collect team records and display the ranked table.
- **Arithmetic Operators** – Used to calculate matches played, total points (`3*W + D`), and goal difference (`GF - GA`).
- **Sorting** – Used to rank teams in descending order with points and goal difference tie-breaking.

## Main Features
- Accepts the number of teams along with each team's name, wins, draws, losses, goals scored, and goals conceded.
- Calculates matches played, points (`Win = 3`, `Draw = 1`, `Loss = 0`), and net goal difference.
- Sorts standings in descending order so higher points rank first and goal difference breaks ties.
- Prints a formatted standings table with rank, team name, `P`, `W`, `D`, `L`, `GD`, and `Pts`.

## Algorithm
1. Start the program.
2. Read the number of teams and initialize an empty `standings` list.
3. Loop through each team to read name, wins, draws, losses, goals scored, and goals conceded.
4. Compute `played = w + d + l`, `pts = (w * 3) + d`, and `gd = gf - ga`.
5. Append `(pts, gd, name, played, w, d, l)` to `standings`.
6. Sort `standings` in descending order.
7. Unpack each tuple and print the formatted tournament points table.
8. Stop the program.

## Sample Output
Enter number of teams: 3

Team 1:
  Team Name: Hyderabad FC
  Wins: 3
  Draws: 1
  Losses: 1
  Goals Scored: 9
  Goals Conceded: 5

Team 2:
  Team Name: Bengaluru FC
  Wins: 3
  Draws: 1
  Losses: 1
  Goals Scored: 11
  Goals Conceded: 4

Team 3:
  Team Name: Chennaiyin FC
  Wins: 2
  Draws: 2
  Losses: 1
  Goals Scored: 7
  Goals Conceded: 6

=======================================================
Rank  Team            P    W    D    L    GD     Pts
=======================================================
1     Bengaluru FC    5    3    1    1    +7     10  
2     Hyderabad FC    5    3    1    1    +4     10  
3     Chennaiyin FC   5    2    2    1    +1     8   
=======================================================

## Conclusion
This project shows how league standings and tie-breakers can be computed and ranked cleanly. It demonstrates Python concepts such as tuples, lists, loops, sorting, and formatted table output.
