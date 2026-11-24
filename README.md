# CS4200 Project 3
## Four in a Row
- Description:
Get four in a row

## How to run
1. Clone repository
```
git clone https://github.com/maranan8/four-in-a-row
```
2. Change directory
```
cd four-in-a-row/python
```
3. Run executable
```
python3 main.py
```

## Usage
1. Choose if you want to go first or second
2. Enter how long in seconds you want the bot to think for
3. When it is your turn, you can choose your move by entering an available space on the grid {A-H}{1-8}
4. Game ends when you or bot gets four spaces in a row

## Bot Algorithm
- Minimax algoritm: <description>
![alphabetapruning](./images/alphabetapruning.png)

## Sample Output
```
Would you like to go first? (y/n): y

How long should the computer think about its move (in seconds)? : 3

  1 2 3 4 5 6 7 8
A - - - - - - - -
B - - - - - - - -
C - - - - - - - -
D - - - - - - - -
E - - - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

Choose your next move: B4

  1 2 3 4 5 6 7 8
A - - - - - - - -
B - - - O - - - -
C - - - - - - - -
D - - - - - - - -
E - - - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

  1 2 3 4 5 6 7 8
A - - - - X - - -
B - - - O - - - -
C - - - - - - - -
D - - - - - - - -
E - - - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

Choose your next move: B3

  1 2 3 4 5 6 7 8
A - - - - X - - -
B - - O O - - - -
C - - - - - - - -
D - - - - - - - -
E - - - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

  1 2 3 4 5 6 7 8
A - - - X X - - -
B - - O O - - - -
C - - - - - - - -
D - - - - - - - -
E - - - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

Choose your next move: C4

  1 2 3 4 5 6 7 8
A - - - X X - - -
B - - O O - - - -
C - - - O - - - -
D - - - - - - - -
E - - - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

  1 2 3 4 5 6 7 8
A - - X X X - - -
B - - O O - - - -
C - - - O - - - -
D - - - - - - - -
E - - - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

Choose your next move: A3

Invalid move
Choose your next move: E2

  1 2 3 4 5 6 7 8
A - - X X X - - -
B - - O O - - - -
C - - - O - - - -
D - - - - - - - -
E - O - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

  1 2 3 4 5 6 7 8
A - X X X X - - -
B - - O O - - - -
C - - - O - - - -
D - - - - - - - -
E - O - - - - - -
F - - - - - - - -
G - - - - - - - -
H - - - - - - - -

You lost!
Game Over!
```