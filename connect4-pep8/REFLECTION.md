# Reflection: Refactoring Connect 4 to PEP 8

## What the linter found
Running `flake8` on `connect4_original.py` reported **53 warnings**
(see `lint_before.txt`):

- **45 x E111**: indentation was 1 space instead of 4
- **6 x E302**: missing two blank lines before function definitions
- **1 x E305**: missing two blank lines after the last function
- **1 x E501**: one line was longer than 79 characters

After refactoring, `flake8` reports **0 warnings** on `connect4.py`
(see `lint_after.txt`).

## What I changed
- Changed indentation to 4 spaces
- Added two blank lines between functions
- Split the long `while` condition over two lines
- Renamed functions and variables from prefixed names such as `e_new_board`
  and `a_board` to descriptive `snake_case` names such as `new_board`
  and `board`
- Renamed constants to `UPPER_CASE` (`ROWS`, `COLUMNS`, `EMPTY`, `SYMBOLS`)
  and replaced the magic number 4 with `WIN_LENGTH`
- Added a module docstring and a docstring for every function

The game behaves exactly the same as before; only the style changed.

## What I learned
Style rules are not just cosmetic. After the refactor I could read the code
much faster, because names like `drop_disc` and `has_won` say what a function
does, while names like `g_drop` and `h_wins` forced me to read the body to
understand them. Consistent indentation and blank lines also make the
structure of the program visible at a glance. I also learned that a linter
catches small problems quickly and objectively, so I do not have to find
them by eye.

## What was difficult
The hardest part was renaming. The original names had letter prefixes and
were reused in different functions with different meanings (for example,
`a_board` and `b_column`), so I had to check carefully that each new name
matched its role. I also had to be careful not to change the behaviour of the
game while changing the style, so I ran both versions with the same moves to
confirm that the results were identical. Splitting the long `while` condition
over two lines without making it harder to read took a little thought too.
