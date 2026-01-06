import pygame

# --- Pygame visualization for puzzle grid ---
def draw_puzzle_grid(grid, piece_size=60, peg_size=10, spacing=12):
    pygame.init()
    rows, cols = len(grid), len(grid[0])
    width, height = cols * (piece_size + spacing), rows * (piece_size + spacing)
    screen = pygame.display.set_mode((width, height))
    pygame.display.set_caption('Puzzle Grid')
    clock = pygame.time.Clock()

    # Colors
    BG = (30, 30, 30)
    PIECE = (100, 200, 255)
    PEG = PIECE #(0, 255, 0)
    HOLE = BG#(255, 0, 0) 
    BORDER = (0, 0, 0)
    # Draw a test rectangle to confirm drawing works

    screen.fill(BG)

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            for r, row in enumerate(grid):
                for c, piece in enumerate(row):
                    x = c * (piece_size + spacing)
                    y = r * (piece_size + spacing)
                    # Draw piece base
                    base_rect = pygame.Rect(x+peg_size, y+peg_size, piece_size-2*peg_size, piece_size-2*peg_size)
                    pygame.draw.rect(screen, PIECE, base_rect)

                    # Top peg/hole
                    if piece[0] == 1:
                        pygame.draw.rect(screen, PEG, (x+piece_size//2-peg_size//2, y, peg_size, peg_size))
                    elif piece[0] == -1:
                        dent = pygame.Rect(x+piece_size//2-peg_size//2, y+peg_size, peg_size, peg_size)
                        pygame.draw.rect(screen, HOLE, dent)
                    # Right peg/hole
                    if piece[1] == 1:
                        pygame.draw.rect(screen, PEG, (x+piece_size-peg_size, y+piece_size//2-peg_size//2, peg_size, peg_size))
                    elif piece[1] == -1:
                        dent = pygame.Rect(x+piece_size-peg_size*2, y+piece_size//2-peg_size//2, peg_size, peg_size)
                        pygame.draw.rect(screen, HOLE, dent)
                    # Bottom peg/hole
                    if piece[2] == 1:
                        pygame.draw.rect(screen, PEG, (x+piece_size//2-peg_size//2, y+piece_size-peg_size, peg_size, peg_size))
                    elif piece[2] == -1:
                        dent = pygame.Rect(x+peg_size + (piece_size-2*peg_size)//2 - peg_size//2, y+piece_size-peg_size*2, peg_size, peg_size)
                        pygame.draw.rect(screen, HOLE, dent)
                    # Left peg/hole
                    if piece[3] == 1:
                        pygame.draw.rect(screen, PEG, (x, y+piece_size//2-peg_size//2, peg_size, peg_size))
                    elif piece[3] == -1:
                        dent = pygame.Rect(x+peg_size, y+piece_size//2-peg_size//2, peg_size, peg_size)
                        pygame.draw.rect(screen, HOLE, dent)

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