a_rows = 6
b_columns = 7
c_empty = "."
d_symbols = ("X", "O")
def e_new_board():
 return [[c_empty for _ in range(b_columns)] for _ in range(a_rows)]
def f_show(a_board):
 print()
 print(" ".join(str(b_number) for b_number in range(1, b_columns + 1)))
 for c_row in a_board:
  print(" ".join(c_row))
 print()
def g_drop(a_board, b_column, c_symbol):
 for d_row in range(a_rows - 1, -1, -1):
  if a_board[d_row][b_column] == c_empty:
   a_board[d_row][b_column] = c_symbol
   return d_row
 return -1
def h_wins(a_board, b_row, c_column, d_symbol):
 for e_row_step, f_column_step in ((0, 1), (1, 0), (1, 1), (1, -1)):
  g_total = 1
  for h_direction in (1, -1):
   i_r = b_row + e_row_step * h_direction
   j_c = c_column + f_column_step * h_direction
   while 0 <= i_r < a_rows and 0 <= j_c < b_columns and a_board[i_r][j_c] == d_symbol:
    g_total += 1
    i_r += e_row_step * h_direction
    j_c += f_column_step * h_direction
  if g_total >= 4:
   return True
 return False
def i_full(a_board):
 return all(b_cell != c_empty for b_cell in a_board[0])
def j_play():
 a_board = e_new_board()
 b_turn = 0
 while True:
  f_show(a_board)
  c_symbol = d_symbols[b_turn % 2]
  d_choice = input(f"Oyuncu {c_symbol}, sutun sec (1-{b_columns}): ")
  if not d_choice.isdigit() or not 1 <= int(d_choice) <= b_columns:
   print("Yanlis secim, yeniden cehd et.")
   continue
  e_column = int(d_choice) - 1
  f_row = g_drop(a_board, e_column, c_symbol)
  if f_row == -1:
   print("Bu sutun doludur.")
   continue
  if h_wins(a_board, f_row, e_column, c_symbol):
   f_show(a_board)
   print(f"Oyuncu {c_symbol} qalib gəldi!")
   break
  if i_full(a_board):
   f_show(a_board)
   print("Heç-heçə!")
   break
  b_turn += 1
if __name__ == "__main__":
 j_play()
