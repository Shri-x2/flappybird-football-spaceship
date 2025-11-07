import pygame, pyautogui
pygame.init()
gamestage = "Start"
w, h = pyautogui.size()
Winner = None
scorered = 0
scoreorange = 0
footy = pygame.display.set_mode((w, h))
pygame.display.set_caption("Football")
clock = pygame.time.Clock()
font1 = pygame.font.SysFont("Rockwater", 50)
font2 = pygame.font.SysFont("Calibri", 20, True)
field = pygame.transform.scale(pygame.image.load("footyfield.png"), (w, h))
player1 = pygame.transform.scale(pygame.transform.rotate(pygame.image.load("footballer.png"), 90), (60, 60))
player2 = pygame.transform.scale(pygame.transform.rotate(pygame.image.load("footballer2.png"), -90), (60, 60))
ball_img = pygame.transform.scale(pygame.image.load("goldball.png"), (30, 30))
ball2_img = pygame.transform.scale(pygame.image.load("goldball2.png"), (30, 30))
border = pygame.Rect(w // 2 - 10, 0, 20, h)
goal1 = pygame.Rect(w//2 - 20, h//2 - 100, 10, 200)
goal2 = pygame.Rect(w//2 + 10, h//2 - 100, 10, 200)

def draw(red, orange, ball_rect):
    global scorered, scoreorange
    footy.blit(field, (0, 0))
    pygame.draw.rect(footy, "white", border)
    pygame.draw.rect(footy, "yellow", goal1)
    pygame.draw.rect(footy, "red", goal2)
    if gamestage == "Start":
        text1 = font1.render("Welcome to the game! WASD and arrow keys for movement and left and right ctrl key to shoot.", 1, "Green")
        footy.blit(text1, (50, h//2))
        
    elif gamestage == "play":
        footy.blit(player1, (red.x, red.y))
        footy.blit(player2, (orange.x, orange.y))
        footy.blit(ball_img, (ball_rect.x, ball_rect.y))
        footy.blit(font2.render("Red Player Score: " + str(scorered), 1, "Red"), (50, 50))
        footy.blit(font2.render("Orange Player Score: " + str(scoreorange), 1, "Orange"), (w - 250, 50))
    elif gamestage == "End":
        text2 = font2.render("Game Over!", 1, "Blue")
        footy.blit(text2, (w//2 - text2.get_width()//2, h//2 - text2.get_height()//2))
        if scorered > scoreorange:
            Winner = "Red Player Wins!"
            footy.blit(Winner, (w//2 - text2.get_width()//2, h//2 + 30))
        elif scoreorange > scorered:
            Winner = "Orange Player Wins!"
            footy.blit(Winner, (w//2 - text2.get_width()//2, h//2 + 30))
        else:
            Winner = "It's a Draw!"
            footy.blit(text2, (w//2 - text2.get_width()//2, h//2 - text2.get_height()//2))
        footy.blit("Click space to restart", (w//2 - text2.get_width()//2, h//2 + 30))
    pygame.display.update()

def playermove(keys, red, orange):
    global gamestage
    if keys[pygame.K_w] and red.y > 0:
        red.y -= 10
    if keys[pygame.K_s] and red.y < h - red.height:
            red.y += 10
    if keys[pygame.K_a] and red.x > 0:
        red.x -= 10   
    if keys[pygame.K_d] and red.x < border.x - red.width:
        red.x += 10 
    if keys[pygame.K_UP] and orange.y > 0:
        orange.y -= 10
    if keys[pygame.K_DOWN] and orange.y < h - orange.height:  
        orange.y += 10
    if keys[pygame.K_LEFT] and orange.x > border.x + border.width:
        orange.x -= 10
    if keys[pygame.K_RIGHT] and orange.x < w - orange.width:
        orange.x += 10
    
    
def move_ball(ball_rect, vel, red, orange):
    global scorered, scoreorange
    ball_rect.x += vel[0]
    ball_rect.y += vel[1]

    if ball_rect.colliderect(goal1):
        scoreorange += 1
        vel[0] *= -1
    if ball_rect.colliderect(goal2):
        scorered += 1
        vel[0] *= -1

    if ball_rect.left <= 0 or ball_rect.right >= w:
        vel[0] *= -1
        ball_rect.left = max(ball_rect.left, 0)
        ball_rect.right = min(ball_rect.right, w)
    
    if ball_rect.top <= 0 or ball_rect.bottom >= h:
        vel[1] *= -1
        ball_rect.top = max(ball_rect.top, 0)
        ball_rect.bottom = min(ball_rect.bottom, h)
    
    if ball_rect.colliderect(red) or ball_rect.colliderect(orange):
        vel[0] *= -1
        if ball_rect.colliderect(goal1):
            scororange += 1
            ball_rect.center = (w // 2, h // 2)
        if ball_rect.colliderect(goal2):
            scorered += 1
            ball_rect.center = (w // 2, h // 2)

    if ball_rect.colliderect(border):
        vel[0] *= -1
        if ball_rect.centerx < border.centerx:
            ball_rect.right = border.left
        else:
            ball_rect.left = border.right



    
    

def main():
    global gamestage
    red = pygame.Rect(100, h // 2, 60, 60)
    orange = pygame.Rect(w - 160, h // 2, 60, 60)

    ball_rect = ball_img.get_rect(center=(w // 2, h // 2))
    ball_vel = [4, 5]

    running = True
    while running:
        clock.tick(60)
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                running = False
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_SPACE and gamestage != "play":
                    gamestage = "play"
        keys = pygame.key.get_pressed()
        if pygame.time.get_ticks() > 60000:
            gamestage = "End"
        playermove(keys, red, orange)
        move_ball(ball_rect, ball_vel, red, orange)
        draw(red, orange, ball_rect)

    pygame.quit()

if __name__ == "__main__":
    main()