from math import sqrt

class Piece():

    def __init__(self, position:str, color:str, is_king=False):
        self.pos = position
        self.x = ord(position[0])
        self.y = int(position[1])
        self.color = color
        self.is_king = is_king
        self.moves = {}

    def get_moves(self, board):
        moves = []
        jumps = []
        possible_x = [1, -1]
        if self.is_king:
            possible_y = [1, -1]
        else:
            if self.color == "r":
                possible_y = [1]
            else:
                possible_y = [-1]

        for possi_x in possible_x:
            for possi_y in possible_y:
                new_x = self.x + possi_x
                new_y = self.y + possi_y
                new_pos = f"{chr(new_x)}{new_y}"

                if new_pos in board.state:
                    piece = board.state[new_pos][1]
                    if piece is None:
                        moves.append(new_pos)
                    else:
                        if piece.color != self.color:
                            new_x += possi_x
                            new_y += possi_y
                            new_pos = f"{chr(new_x)}{new_y}"

                            if new_pos in board.state:
                                if board.state[new_pos][1] is None:
                                    jumps.append(new_pos)

        self.moves = {"moves": moves, "jumps": jumps}

    def update_pos(self, new_pos:str):
        self.x = ord(new_pos[0])
        self.y = int(new_pos[1])
        self.pos = self.pos_to_str()

    def pos_to_str(self):
        return f"{chr(self.x)}{self.y}"
    
class Board():
    
    def __init__(self, size=8, should_populate=True, populated_rows=3):
        self.state = self.create_board(size)
        if should_populate:
            self.populate(populated_rows)

    def create_board(self, size):
        squares = {}
        for x in range(size):
            for y in range(size):
                if (x+y) % 2 == 0:
                    color = "b"
                else:
                    color = "w"
                squares[f"{chr(97+x)}{y+1}"] = [color, None]
        return squares

    def populate(self, populated_rows):
        board_positions = self.state.keys()
        rows = int(sqrt(len(board_positions)))
        reds = set(i for i in range(1, populated_rows+1))
        whites = set(i for i in range(rows, (rows - populated_rows), -1))

        for pos in board_positions:
            y = int(pos[1:])
            square = self.state[pos]

            if y in reds and square[0] == "b":
                square[1] = Piece(pos, "r")
            elif y in whites and square[0] == "b":
                square[1] = Piece(pos, "w")

    def move_piece(self, start, end):
        start_x = ord(start[0])
        start_y = int(start[1])
        end_x = ord(end[0])
        end_y = int(end[1])
        piece = self.state[start][1]

        self.state[end][1] = piece
        piece.update_pos(end)
        self.state[start][1] = None

        dist = abs(start_y - end_y)

        if dist > 1:
            mid_x = (start_x + end_x)//2
            mid_y = (start_y + end_y)//2
            mid_square = f"{chr(mid_x)}{mid_y}"
            self.state[mid_square][1] = None

        if piece.color == "r":
            if int(piece.y) == 8:
                piece.is_king = True
        else:
            if int(piece.y) == 1:
                piece.is_king = True

        print(f"piece moved from {start} to {end}")
            
    def display_board(self):
        keys = self.state.keys()
        length = int(sqrt(len(keys)))
        margin_space = 5
        squares = []
        display = []

        for i in range(length, 0, -1):
            y = str(i)
            row = [coord for coord in keys if y == coord[1:]]
            squares.append(row)

        for row in squares:
            new_row = []
            for coord in row:
                piece = self.state[coord][1]
                if piece is None:
                    new_row.append(" ")
                else:    
                    if piece.is_king:
                        new_row.append(piece.color.upper())
                    else:
                        new_row.append(piece.color)
            display.append(new_row)

        for i in range(len(display)):
            row_number = len(display) - i
            spaces = " " * (margin_space - len(str(row_number)))
            print(str(row_number) + (spaces) + str(display[i]))
        print("\n" + (" " * (margin_space + 2)), end="")

        ASCII = 97
        for i in range(len(display)):
            letter = ASCII + i
            print(chr(letter) + "    ", end="")
        print("\n")
    
    #TODO
    def get_all_moves(self):
        pass

def main():
    print("Welcole to Checkers!")
    checkers = Board()
    checkers.display_board()

main()