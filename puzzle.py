class PuzzlePiece:
    def __init__(self, x, y, piece, piece_size=60, peg_size=10):
        self.x = x
        self.y = y
        self.piece = piece  # [top, right, bottom, left]
        self.piece_size = piece_size
        self.peg_size = peg_size
        self.dragging = False
        self.offset_x = 0
        self.offset_y = 0

    def draw(self, screen):
        x, y = self.x, self.y
        piece_size = self.piece_size
        peg_size = self.peg_size

        # Draw piece base
        base_rect = pygame.Rect(x+peg_size, y+peg_size, piece_size-2*peg_size, piece_size-2*peg_size)
        pygame.draw.rect(screen, PIECE, base_rect, border_radius=0)
        # Top peg/hole
        if self.piece[0] == 1:
            pygame.draw.rect(screen, PEG, (x+piece_size//2-peg_size//2, y, peg_size, peg_size))
        elif self.piece[0] == -1:
            dent = pygame.Rect(x+piece_size//2-peg_size//2, y+peg_size, peg_size, peg_size)
            pygame.draw.rect(screen, HOLE, dent)
        # Right peg/hole
        if self.piece[1] == 1:
            pygame.draw.rect(screen, PEG, (x+piece_size-peg_size, y+piece_size//2-peg_size//2, peg_size, peg_size))
        elif self.piece[1] == -1:
            dent = pygame.Rect(x+piece_size-peg_size*2, y+piece_size//2-peg_size//2, peg_size, peg_size)
            pygame.draw.rect(screen, HOLE, dent)
        # Bottom peg/hole
        if self.piece[2] == 1:
            pygame.draw.rect(screen, PEG, (x+piece_size//2-peg_size//2, y+piece_size-peg_size, peg_size, peg_size))
        elif self.piece[2] == -1:
            dent = pygame.Rect(x+peg_size + (piece_size-2*peg_size)//2 - peg_size//2, y+piece_size-peg_size*2, peg_size, peg_size)
            pygame.draw.rect(screen, HOLE, dent)
        # Left peg/hole
        if self.piece[3] == 1:
            pygame.draw.rect(screen, PEG, (x, y+piece_size//2-peg_size//2, peg_size, peg_size))
        elif self.piece[3] == -1:
            dent = pygame.Rect(x+peg_size, y+piece_size//2-peg_size//2, peg_size, peg_size)
            pygame.draw.rect(screen, HOLE, dent)
import pygame

# --- Pygame visualization for puzzle grid ---
def draw_puzzle_grid(grid, piece_size=60, peg_size=10, spacing=12):
    # Colors
    global BG, PIECE, PEG, HOLE, BORDER
    BG = (30, 30, 30)
    PIECE = (100, 200, 255)
    PEG = PIECE
    HOLE = BG
    BORDER = (0, 0, 0)
    pygame.init()
    rows, cols = len(grid), len(grid[0])
    width, height = cols * (piece_size + spacing), rows * (piece_size + spacing)
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Puzzle Grid')
    clock = pygame.time.Clock()

    # Create PuzzlePiece objects
    pieces = []
    for r, row in enumerate(grid):
        for c, piece in enumerate(row):
            x = c * (piece_size + spacing)
            y = r * (piece_size + spacing)
            pieces.append(PuzzlePiece(x, y, piece, piece_size, peg_size))

    dragging_piece = None
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                for p in reversed(pieces):
                    rect = pygame.Rect(p.x, p.y, piece_size, piece_size)
                    if rect.collidepoint(mx, my):
                        dragging_piece = p
                        p.dragging = True
                        p.offset_x = mx - p.x
                        p.offset_y = my - p.y
                        # Bring to front
                        pieces.remove(p)
                        pieces.append(p)
                        break
            elif event.type == pygame.MOUSEBUTTONUP:
                if dragging_piece:
                    dragging_piece.dragging = False
                    dragging_piece = None
            elif event.type == pygame.MOUSEMOTION:
                if dragging_piece and dragging_piece.dragging:
                    mx, my = event.pos
                    dragging_piece.x = mx - dragging_piece.offset_x
                    dragging_piece.y = my - dragging_piece.offset_y

        screen.fill(BG)
        for p in pieces:
            p.draw(screen)
        pygame.display.flip()
                    #     dent = pygame.Rect(x+peg_size + (piece_size-2*peg_size)//2 - peg_size//2, y+piece_size-peg_size*2, peg_size, peg_size)
                    #     pygame.draw.rect(screen, HOLE, dent)
                    # # Left peg/hole
                    # if piece[3] == 1:
                    #     pygame.draw.rect(screen, PEG, (x, y+piece_size//2-peg_size//2, peg_size, peg_size))
                    # elif piece[3] == -1:
                    #     dent = pygame.Rect(x+peg_size, y+piece_size//2-peg_size//2, peg_size, peg_size)
                    #     pygame.draw.rect(screen, HOLE, dent)

        pygame.display.flip()
# from PIL import Image is used for image processing
from PIL import Image
from random import randint

# Load the image 'gradient.jpg'
image = Image.open('gradient.jpg')

# Convert image to RGB (in case it's not)
image = image.convert('RGB')

# Get image size
width, height = image.size

# Get all pixels as a list of tuples (R, G, B)
pixels = list(image.get_flattened_data())

# Optionally, reshape into 2D array (list of rows)
pixels_2d = [pixels[i * width:(i + 1) * width] for i in range(height)]

# Print the first 5 rows of pixels for demonstration
# for row in pixels_2d[:5]:
# 	print(row[:5])

def generate_random_layout(width, height):
    # Properly initialize a 2D grid of independent lists
    grid = [[[0, 0, 0, 0] for _ in range(width)] for _ in range(height)]
    for row in range(height):
        for col in range(width):
            # Top edge
            if row == 0:
                grid[row][col][0] = 0
            else:
                grid[row][col][0] = -grid[row-1][col][2]

            # Left edge
            if col == 0:
                grid[row][col][3] = 0
            else:
                grid[row][col][3] = -grid[row][col-1][1]

            # Bottom edge
            if row == height-1:
                grid[row][col][2] = 0
            else:
                value = 1 if randint(0, 1) == 1 else -1
                grid[row][col][2] = value
                grid[row+1][col][0] = -value  # Set the top of the piece below

            # Right edge
            if col == width-1:
                grid[row][col][1] = 0
            else:
                value = 1 if randint(0, 1) == 1 else -1
                grid[row][col][1] = value
                grid[row][col+1][3] = -value  # Set the left of the piece to the right

    return grid

grid = generate_random_layout(10,10)


# Uncomment to print grid in console
for row in grid:
    for piece in row:         
        print(piece, end=' ')
    print()

# Draw the grid in a Pygame window
draw_puzzle_grid(grid)