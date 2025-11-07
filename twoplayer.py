import pyautogui, pygame, time, random
pygame.init()
w, h = pyautogui.size()
spacewar = pygame.display.set_mode((w, h))
bullets = []
winner = None
gamestage = "Start"
font1 = pygame.font.SysFont("Rockwater", 30)
font2 = pygame.font.SysFont("Calibri", 70, True)
pygame.display.set_caption("Space War")
space = pygame.image.load("spacebg1.png")
space = pygame.transform.scale(space, (w, h))
ship1 = pygame.image.load("spaceship.png")
ship1 = pygame.transform.scale(pygame.transform.rotate(ship1, 90), (60, 60))
ship2 = pygame.image.load("spaceship2.png")
ship2 = pygame.transform.scale(pygame.transform.rotate(ship2, -90), (60, 60))
border = pygame.Rect(w//2 - 10, 0, 20, h)
redhit = pygame.USEREVENT + 1
orangehit = pygame.USEREVENT + 2
def draw(red, orange, bulletred, bulletorange, scorered, scoreorange):
    global winner
    spacewar.blit(space, (0, 0))
    # pygame.draw.rect(spacewar, (255, 0, 0), red)
    # pygame.draw.rect(spacewar, (255, 165, 0), orange)
    if gamestage == "Start":
        text1 = font1.render("Welcome to the game! WASD and arrow keys for movement and left and right ctrl key to shoot.", 1, "Yellow")
        spacewar.blit(text1, (50, h//2))
    elif gamestage == "play":
        spacewar.blit(ship1, (red.x, red.y))
        spacewar.blit(ship2, (orange.x, orange.y))
        pygame.draw.rect(spacewar, ("white"), border)
        for i in bulletred:
            pygame.draw.rect(spacewar, ("red"), i)
        for i in bulletorange:
            pygame.draw.rect(spacewar, ("orange"), i)
        redtxt = font1.render("Score - " + str(scorered), 1, "Red")
        spacewar.blit(redtxt, (50, 50))
        orangetxt = font1.render("Score - " + str(scoreorange), 1, "Red")
        spacewar.blit(orangetxt, (w - 250, 50))
                
    elif gamestage == "End":
        winnertxt = font2.render("The winner is: " + winner.upper(), 1, winner)
        spacewar.blit(winnertxt, (w//3, h//2))

        
        
    pygame.display.update()
def handlebullets(red, orange, bulletred, bulletorange):
    for i in bulletred:
        i.x += 10
        print(i.x)
        for j in bulletorange:
            if i.colliderect(j):
                print("HEllo")
                bulletred.remove(i)
                bulletorange.remove(j)
                break
        if i.x >= w:
            bulletred.remove(i)
        if i.colliderect(orange):
            bulletred.remove(i)
            print("collided orange")
            pygame.event.post(pygame.event.Event(orangehit))
    for i in bulletorange:
        i.x -= 10
        if i.x <= 0:
            bulletorange.remove(i)
        if i.colliderect(red):
            bulletorange.remove(i)
            print("Collide red") 
            pygame.event.post(pygame.event.Event(redhit))           
def shipmove(keypressed, red, orange):
    if keypressed[pygame.K_w] and red.y > 0:
        red.y -= 10
    if keypressed[pygame.K_s] and red.y < h - red.height:
        red.y += 10
    if keypressed[pygame.K_a] and red.x > 0:
        red.x -= 10
    if keypressed[pygame.K_d] and red.x < border.x - red.width:
        red.x += 10
    if keypressed[pygame.K_UP] and orange.y > 0:
        orange.y -= 10
    if keypressed[pygame.K_DOWN] and orange.y < h - orange.height:
        orange.y += 10
    if keypressed[pygame.K_LEFT] and orange.x > border.x + 20:
        orange.x -= 10
    if keypressed[pygame.K_RIGHT] and orange.x < w - orange.width:
        orange.x += 10
def main():  
    global gamestage, winner, scorered, scoreorange 
    red = pygame.Rect(100, h//2, 60, 60)
    orange = pygame.Rect(w-160, h//2, 60, 60)
    bulletsred, bulletsorange = [], []
    scorered = 0
    scoreorange = 0
    print(bulletsred, bulletsorange)
    while True:
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
            if e.type == pygame.KEYDOWN:
                if gamestage == "play" and e.key == pygame.K_RCTRL:
                    bullet = pygame.Rect(orange.x, orange.y + orange.height // 2, 20, 8)
                    bulletsorange.append(bullet)
                    # pygame.display.update()
                if e.key == pygame.K_LCTRL and gamestage == "play":
                    bullet = pygame.Rect(red.x + red.width, red.y + red.height // 2, 20, 8)
                    #print(bullet.x)
                    bulletsred.append(bullet)
                    #pygame.display.update()
                if e.key == pygame.K_SPACE and gamestage != "play":
                    gamestage = "play"
                    scorered = 0
                    scoreorange = 0
                    bulletsred = []
                    bulletsorange = []
                    
            if e.type == redhit:
                scoreorange += 1
            if e.type == orangehit:
                scorered += 1
        if gamestage == "play":
            keypressed = pygame.key.get_pressed()
            shipmove(keypressed, red, orange)
            handlebullets(red, orange, bulletsred, bulletsorange)
            print(pygame.time.get_ticks())
        draw(red, orange, bulletsred, bulletsorange, scorered, scoreorange)
        if pygame.time.get_ticks() >= 40000:
            gamestage = "End"
            if scorered < scoreorange:
                winner = "orange"
            elif scoreorange < scorered:
                winner = "red"
            else:
                winner = "no one, it's a tie"
            
        pygame.display.update()
main()
       

