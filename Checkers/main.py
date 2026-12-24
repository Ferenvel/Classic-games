class Piece():
    """
    Base class for a Checker piece

    methods:
        __init__(position, color, is_king): Initializes all the piece's values
        get_moves(board): Returns a dict containing all the piece's moves and jumps in separate lists
        update_pos(new_pos): Updates the piece's self.pos, self.x and self.y using the new_pos (written in chess notation)

    returns:
        An instance of Piece with the specified position and color
    """

    def __init__(self, position:str, color:str, is_king=False):
        """
        Initializes all the piece's values

        args:
            position(str): The piece's position written in chess notation (e.g. "a1")
            color(str): The piece's color. Can be either "r" for red or "w" for white
            is_king(bool): Boolean representing whether the piece is a king or not

        returns:
            None
        """
        self.pos = position
        self.x = ord(position[0])
        self.y = int(position[1])
        self.color = color
        self.is_king = is_king

    def get_moves(self, board):
        """
        Gets all the moves a piece can do, taking into account whether or not the piece is a king

        args:
            board(Board.state): A list from the Board class that contains all the pieces 
                                in a dictionary, with the position serving as their index
            
        returns:
            A dict with the following key-value pairs:
                "moves": A list of all the normal moves the piece can do (excludes jumps)
                "jumps": A list containing all the possible jumps the piece can do
        """
        moves = []
        jumps = []
        possible_x = [1, -1]
        if self.is_king:
            possible_y = [1, -1]
        else:
            if self.color == "r":
                possible_y = [1]
            elif self.color == "w":
                possible_y = [-1]

        for possi_x in possible_x:
            for possi_y in possible_y:
                new_x = self.x + possi_x
                new_y = self.y + possi_y
                new_pos = f"{chr(new_x)}{new_y}"

                if new_pos in board:
                    piece = board[new_pos]["piece"]
                    if piece is None:
                        moves.append(new_pos)
                    elif piece.color != self.color:
                        new_x += possi_x
                        new_y += possi_y
                        new_pos = f"{chr(new_x)}{new_y}"

                        if new_pos in board and board[new_pos]["piece"] is None:
                            jumps.append(new_pos)

        return {"moves": moves, "jumps": jumps}

    def update_pos(self, new_pos:str):
        """
        Updates the piece's position

        args:
            new_pos(str): A string containing the new position in chess notation (e.g. a1)

        returns:
            None
        """
        self.x = ord(new_pos[0])
        self.y = int(new_pos[1])
        self.pos = new_pos
    
class Board():
    """
    Base class representing the board for Checkers

    methods:
        __init__(size, should_populate, populated_rows): Initializes all the board's values
        create_board(size): Creates an empty board based on the given size. Returns a dict
        populate(populated_rows): Populates the board with Checker pieces, assigning pieces
                                  to each color based on populated_rows
        move_piece(start, end): Moves a piece from the start position to the end position
        add_piece(pos, color): Adds a Piece of a given color on the given position (pos).
                               Also adds the piece to a list of all the pieces of that same color.
        remove_piece(pos): Removes a piece from the given position. Also removes that piece from 
                           the corresponding piece list based on the piece's color
        display_board(): Displays the current board state on the terminal with numbers representing 
                         each row, and letters representing each column. The pieces are represented
                         by their color, with the letter being capitalized if the piece is a king.
        get_all_moves(color): Returns the moves of all the pieces of the given color
        get_forced_jumps(color): Uses the return from get_all_moves() and returns only the possible jumps.
                                 If there aren't any jumps, returns the same dict from get_all_moves.
    
    returns:
        An instance of Board with the specified size and populated board
    """
    
    def __init__(self, size=8, should_populate=True, populated_rows=3):
        self.state = self.create_board(size)
        self.size = size
        self.red_pieces = []
        self.white_pieces = []
        if should_populate:
            self.populate(populated_rows)

    def create_board(self, size):
        board = {}
        for x in range(size):
            for y in range(size):
                if (x+y) % 2 == 0:
                    color = "b"
                else:
                    color = "w"
                board[f"{chr(97+x)}{y+1}"] = {"color": color, "piece": None}
        return board

    def populate(self, populated_rows):
        board_positions = self.state.keys()
        reds = set(i for i in range(1, populated_rows+1))
        whites = set(i for i in range(self.size, (self.size - populated_rows), -1))

        for pos in board_positions:
            y = int(pos[1:])
            square = self.state[pos]

            if y in reds and square["color"] == "b":
                square["piece"] = Piece(pos, "r")
                self.red_pieces.append(square["piece"])

            elif y in whites and square["color"] == "b":
                square["piece"] = Piece(pos, "w")
                self.white_pieces.append(square["piece"])

    def move_piece(self, start, end):
        start_x = ord(start[0])
        start_y = int(start[1])
        end_x = ord(end[0])
        end_y = int(end[1])
        piece = self.state[start]["piece"]

        self.state[end]["piece"] = piece
        piece.update_pos(end)
        self.state[start]["piece"] = None

        dist = abs(start_y - end_y)

        if dist > 1:
            mid_x = (start_x + end_x)//2
            mid_y = (start_y + end_y)//2
            mid_square = f"{chr(mid_x)}{mid_y}"
            self.remove_piece(mid_square)

        if piece.color == "r":
            if piece.y == 8:
                piece.is_king = True
        else:
            if piece.y == 1:
                piece.is_king = True

        print(f"piece moved from {start} to {end}")

    def add_piece(self, pos, color):
        piece = Piece(pos, color)
        self.state[pos]["piece"] = piece

        if piece.color == "r":
            self.red_pieces.append(piece)
        elif piece.color == "w":
            self.white_pieces.append(piece)

    def remove_piece(self, pos):
        piece = self.state[pos]["piece"]
        if piece.color == "r":
            self.red_pieces.remove(piece)
        elif piece.color == "w":
            self.white_pieces.remove(piece)
        self.state[pos]["piece"] = None

    def display_board(self):
        keys = self.state.keys()
        margin_space = 5
        squares = []
        display = []

        for i in range(self.size, 0, -1):
            y = str(i)
            row = [coord for coord in keys if y == coord[1:]]
            squares.append(row)

        for row in squares:
            new_row = []
            for coord in row:
                piece = self.state[coord]["piece"]
                if piece is None:
                    new_row.append(" ")
                else:
                    if piece.is_king:
                        new_row.append(piece.color.upper())
                    else:
                        new_row.append(piece.color)
            display.append(new_row)

        for i in range(self.size):
            row_number = self.size - i
            spaces = " " * (margin_space - len(str(row_number)))
            print(str(row_number) + (spaces) + str(display[i]))
        print("\n" + (" " * (margin_space + 2)), end="")

        ASCII = 97
        for i in range(len(display)):
            letter = ASCII + i
            print(chr(letter) + "    ", end="")
        print("\n")
    
    def get_all_moves(self, color):
        moves = {}
        if color == "r":
            pieces = self.red_pieces
        elif color == "w":
            pieces = self.white_pieces

        for piece in pieces:
            piece_moves = piece.get_moves(self.state)
            if not (piece_moves["moves"] == [] and piece_moves["jumps"] == []):
                moves[piece.pos] = piece_moves

        return moves

    def get_forced_jumps(self, color):
        moves = self.get_all_moves(color)
        jumps = {}

        for piece in moves:
            if moves[piece]["jumps"] != []:
                jumps[piece] = moves[piece]["jumps"]

        if len(jumps) > 0:
            return jumps
        else:
            return moves

def main():
    print("Welcome to Checkers!")
    checkers = Board()
    checkers.display_board()

main()