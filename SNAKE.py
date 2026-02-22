
import pygame
import random
import os

#initialize
pygame.init()
pygame.mixer.init()

#colors
white = (255, 255, 255)
red = (255, 0, 0)
green = (0, 255, 0)
black = (0, 0, 0)
blue = (0, 0, 255)
crimson = (220, 20, 60)

#window dimensions
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
display = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))

pygame.display.set_caption("SNAKE")
pygame.display.update()




#CLOCK 
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 55)

def text_screen(text, color, x, y):
    screen_text = font.render(text, True, color)
    display.blit(screen_text, [x,y])
def plot_snake(display, color, snk_list, snake_size):
    for x,y in snk_list:
        pygame.draw.rect(display, color, [x, y, snake_size, snake_size])

#welcome
def welcome():
    exit_game = False
    while not exit_game:
        display.fill(crimson)
        text_screen("Welcome To Rain Drop", black, 200, 250)
        text_screen("Press Space Bar To Play", black, 170, 290)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                exit_game = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    game_loop()
        pygame.display.update()
        clock.tick(60)

#creating game loop
def game_loop():
        #game specific variables
    exit_game = False
    game_over = False

    snake_x = 100
    snake_y = 100

    velocity_x = 0
    velocity_y = 0

    snake_size = 30

    food_x = random.randint(20, WINDOW_WIDTH - snake_size)
    food_y = random.randint(20, WINDOW_HEIGHT - snake_size)
  
    score = 0
    init_velocity = 5
    fps = 60
    
    snk_list = []
    snk_length = 1
    #check if high score file exists
    if not os.path.exists("high_score.txt"):
        with open("high_score.txt", "w") as f:
            f.write("0")
    with open("high_score.txt", "r") as f:
        high_score = f.read()


    while not exit_game:
        if game_over:
            with open("high_score.txt", "w") as f:
                f.write(str(high_score))
            bg = pygame.image.load("game_over.webp")
            bg = pygame.transform.scale(bg, (WINDOW_WIDTH, WINDOW_HEIGHT))
            display.blit(bg, (0, 0))
            text_screen("Game Over! Press Enter To Continue", crimson, 100, 250)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        exit_game = True
                if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_RETURN:
                            welcome()
        else:    

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit_game = True
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RIGHT:
                        velocity_x = init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_LEFT:
                        velocity_x = -init_velocity
                        velocity_y = 0
                    if event.key == pygame.K_UP:
                        velocity_y = -init_velocity
                        velocity_x = 0
                    if event.key == pygame.K_DOWN:
                        velocity_y = init_velocity
                        velocity_x = 0
    
            snake_x += velocity_x
            snake_y += velocity_y
            
            if abs(snake_x - food_x )<10 and abs(snake_y - food_y)<10:
                score += 10
                pygame.mixer.music.load("pow.mp3")
                pygame.mixer.music.play()
            
                food_x = random.randint(20, WINDOW_WIDTH - snake_size)
                food_y = random.randint(20, WINDOW_HEIGHT - snake_size)
                snk_length += 5
                if score>int(high_score):
                    high_score = score
                
                
            
            #adding background image
            bgimg = pygame.image.load("snakebg.jpg")
            bgimg = pygame.transform.scale(bgimg, (WINDOW_WIDTH, WINDOW_HEIGHT))
            display.blit(bgimg, (0, 0))
            
            
            
            text_screen("Score: " + str(score) + " High Score: " + str(high_score), red, 5, 5)
            pygame.draw.rect(display, red, [food_x, food_y, snake_size, snake_size])
            
            head = []
            head.append(snake_x)
            head.append(snake_y)
            snk_list.append(head)
            if len(snk_list)>snk_length:
                del snk_list[0]
            
            
            if snake_x<0 or snake_x>WINDOW_WIDTH or snake_y<0 or snake_y>WINDOW_HEIGHT:
                game_over = True
            if head in snk_list[:-1]:
                game_over = True
            if game_over:
                
                pygame.mixer.music.load("game_over.mp3")
                pygame.mixer.music.play()
 

                
            plot_snake(display, black, snk_list, snake_size)
        pygame.display.update()
        clock.tick(fps)



 
    pygame.quit()
    quit()
welcome()
game_loop()

