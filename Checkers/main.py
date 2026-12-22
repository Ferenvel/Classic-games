class Piece():

    def __init__(self, position:str, color:str, is_king=False):
        self.x = ord(position[0])
        self.y = int(position[1])
        self.color = color
        self.is_king = is_king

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

        return (moves, jumps)

    def update_pos(self, new_pos:str):
        self.x = ord(new_pos[0])
        self.y = int(new_pos[1])

    def pos_to_ascii(self):
        return f"{chr(self.x)}{self.y}"
    
class Board():
    
    def __init__(self):
        self.state = self.create_board()
        self.populate()

    def create_board(self, size=8):
        squares = {}
        for x in range(size):
            for y in range(size):
                if (x+y) % 2 == 0:
                    color = "b"
                else:
                    color = "w"
                squares[f"{chr(97+x)}{y+1}"] = [color, None]
        return squares

    def populate(self):
        board_positions = self.state.keys()

        for pos in board_positions:
            y = int(pos[1])
            if not (4<=y<=5) and self.state[pos][0] == "b":
                if y < 4:
                    checker = Piece(pos, "r")
                else:
                    checker = Piece(pos, "w")
                self.state[pos][1] = checker

    def move_piece(self, start, end):
        start_x = ord(start[0])
        start_y = int(start[1])
        end_x = ord(end[0])
        end_y = int(end[1])
        piece = self.state[start][1]

        self.state[end][1] = piece
        piece.update_pos(end)
        self.state[start][1] = None

        dist = start_y - end_y
        if dist < 0:
            dist *= -1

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
            

board = Board()