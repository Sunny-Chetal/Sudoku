import sudoku_generator
import pygame

#Game Base
pygame.init()
soot_sprites = pygame.image.load("SudokuSootSprites.png")
smaller_soot_sprites = pygame.image.load("SmallerSudokuSootSprites.png")
screen = pygame.display.set_mode((800, 800))
caption = pygame.display.set_caption("Soot Sprite Sudoku")
clock = pygame.time.Clock()

#Button Class
class Button():
    def __init__(self, x, y, width, height, color, text, position):
        self.image = pygame.Surface([width, height])
        self.width = width
        self.height = height
        self.image.fill(color)
        self.color = color
        self.rect = self.image.get_rect()
        self.rect.center = (x, y)
        self.font = pygame.font.SysFont(None, 30)
        self.text = text
        self.button_text = self.font.render(self.text, True, ("white"))
        self.position = position
        self.clicked = False

    def work_button(self):
        screen.blit(self.image, (self.rect.x, self.rect.y))
        self.pos_text = self.button_text.get_rect(center=self.rect.center)
        screen.blit(self.button_text, self.pos_text)
        
        self.position = pygame.mouse.get_pos()
        if self.rect.collidepoint(self.position):
            while pygame.mouse.get_pressed()[0] == 1:
                return True



#Main Menu
def main_menu():
    while True:
        screen.fill("light blue")
        screen.blit(soot_sprites, soot_sprites.get_rect(topleft=(0, 0)))

        #Welcome Text
        welcome_font = pygame.font.Font(None, 70)
        select_font = pygame.font.Font(None, 50)
        button_font = pygame.font.Font(None, 24)
        welcome = welcome_font.render("Welcome to Soot Sprite Sudoku", True, (255, 255, 255))
        welcome_rect = welcome.get_rect(center=(400, 200))
        select = select_font.render("Select Difficulty", True, (255, 255, 255))
        select_rect = select.get_rect(center=(400, 400))
        screen.blit(welcome, welcome_rect)
        screen.blit(select, select_rect)

        # Difficulty Buttons
        main_menu_position = pygame.mouse.get_pos()
        easy_button = Button(225, 550, 150, 50, "pink", "Easy", main_menu_position)
        medium_button = Button(400, 550, 150, 50, "pink", "Medium", main_menu_position)
        hard_button = Button(575, 550, 150, 50, "pink", "Hard", main_menu_position)

        # Draw Buttons

        if easy_button.work_button():
            instructions("easy")
        if medium_button.work_button():
            instructions("medium")
        if hard_button.work_button():
            instructions("hard")

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        pygame.display.update()

#Instructons Screen
def instructions(difficulty):
    while True:
        screen.fill("light blue")
        screen.blit(soot_sprites, soot_sprites.get_rect(topleft=(0, 0)))

        #Instructions
        instructions_font = pygame.font.Font(None, 30)
        instructions = instructions_font.render("To sketch a number just tap the box and type.", True, (255, 255, 255))
        instructions_rect = instructions.get_rect(center=(400, 325))
        screen.blit(instructions, instructions_rect)
        instructions2 = instructions_font.render("  To fill the number press enter after typing.", True,(255, 255, 255))
        instructions_rect2 = instructions.get_rect(center=(400, 350))
        screen.blit(instructions2, instructions_rect2)

        instructions_position = pygame.mouse.get_pos()

        next = Button(400, 500, 150, 50, "pink", "Next", instructions_position)

        if next.work_button():
            play(difficulty)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        pygame.display.update()


# Play Screen
def play(difficulty):
    variable = 0
    while True:
        screen.fill("light blue")
        screen.blit(smaller_soot_sprites, smaller_soot_sprites.get_rect(topleft=(0, 0)))
        if variable < 1:
            board = sudoku_generator.Board(540, 540, screen, difficulty)
            variable += 1
        board.draw()


        play_position = pygame.mouse.get_pos()

        #Game Buttons
        reset = Button(225, 725, 150, 50, "pink", "Reset", play_position)
        restart = Button(400, 725, 150, 50, "pink", "Restart", play_position)
        exit = Button(575, 725, 150, 50, "pink", "Exit", play_position)

        #Draw Buttons
        reset.work_button()
        restart.work_button()
        exit.work_button()


        for event in pygame.event.get():
            if reset.work_button():
                board.reset_to_original()
            elif restart.work_button():
                main_menu()
            elif exit.work_button():
                pygame.quit()
            elif event.type == pygame.QUIT:
                pygame.quit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                col, row = pygame.mouse.get_pos()
                if 670 >= row >= 130 and 670 >= col >= 130:
                    row = (row-130)//60
                    col = (col-130)//60
                    board.select(row, col)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    board.sketch(1)
                elif event.key == pygame.K_2:
                    board.sketch(2)
                elif event.key == pygame.K_3:
                    board.sketch(3)
                elif event.key == pygame.K_4:
                    board.sketch(4)
                elif event.key == pygame.K_5:
                    board.sketch(5)
                elif event.key == pygame.K_6:
                    board.sketch(6)
                elif event.key == pygame.K_7:
                    board.sketch(7)
                elif event.key == pygame.K_8:
                    board.sketch(8)
                elif event.key == pygame.K_9:
                    board.sketch(9)
                elif event.key == pygame.K_RETURN:
                    for i in board.answers:
                        print(i)
                    print()
                    for i in board.board:
                        print(i)
                    board.place_num(board.selected.sketched_value)
                    if board.is_valid_board() == None:
                        continue
                    elif board.is_valid_board() == False:
                        lose()
                    elif board.is_valid_board() == True:
                        win()
                elif event.key == pygame.K_UP:
                    row = row -1
                elif event.key == pygame.K_DOWN:
                    row = row + 1
                elif event.key == pygame.K_LEFT:
                    col = col - 1
                elif event.key == pygame.K_RIGHT:
                    col = col + 1
                board.select(row, col)





        pygame.display.update()

#Player Win Screen
def win():
    while True:
        screen.fill("light blue")
        screen.blit(soot_sprites, soot_sprites.get_rect(topleft=(0, 0)))

        win_font = pygame.font.Font(None, 70)
        win = win_font.render("You Win!", True, (255, 255, 255))
        win_rect = win.get_rect(center=(400, 200))
        screen.blit(win, win_rect)

        subhead_font = pygame.font.Font(None, 50)
        subhead = subhead_font.render("You Earned Some Star Candies!", True, (255, 255, 255))
        subhead_rect = subhead.get_rect(center=(400, 300))
        screen.blit(subhead, subhead_rect)

        win_position = pygame.mouse.get_pos()

        exit = Button(400, 500, 150, 50, "pink", "Exit", win_position)
        if exit.work_button():
            pygame.quit()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        pygame.display.update()

#Player Lose Screen
def lose():
    while True:
        screen.fill("light blue")
        screen.blit(soot_sprites, soot_sprites.get_rect(topleft=(0, 0)))

        lose_font = pygame.font.Font(None, 70)
        lose = lose_font.render("Game Over!", True, (255, 255, 255))
        lose_rect = lose.get_rect(center=(400, 200))
        screen.blit(lose, lose_rect)

        subhead_font = pygame.font.Font(None, 50)
        subhead = subhead_font.render("You Didn't Get Any Star Candies!", True, (255, 255, 255))
        subhead_rect = subhead.get_rect(center=(400, 300))
        screen.blit(subhead, subhead_rect)

        lose_position = pygame.mouse.get_pos()

        restart = Button(400, 500, 150, 50, "pink", "Restart", lose_position)
        if restart.work_button():
            main_menu()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()

        pygame.display.update()


# #Main Function
def main():
    try:
        running = True
        #Game Running
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
            main_menu()
            clock.tick(60)
    finally:
        pygame.quit()

if __name__ == "__main__":
    main()