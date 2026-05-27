from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
                
class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_a] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys[K_d] and self.rect.x < win_width - 80:
            self.rect.x += self.speed
        if keys[K_w] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys[K_s] and self.rect.y < win_height - 80:
            self.rect.y += self.speed

class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__(player_image, player_x, player_y ,player_speed)
        self.direction = 'left'

    def update(self):
        if self.rect.x <= 470:
            self.direction = 'right'
        if self.rect.x > win_width - 85:
            self.direction = 'left'
        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()
        self.color_1 = color_1
        self.color_2 = color_2
        self.color_3 = color_3
        self.wall_width = wall_width
        self.wall_height = wall_height
        self.image = Surface((self.wall_width, self.wall_height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    
    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

win_width = 700
win_height = 500

FPS = 120

window = display.set_mode((win_width, win_height))
clock = time.Clock()
display.set_caption('maze')

background = transform.scale(image.load('background.jpg'), (win_width, win_height))

font.init()
font = font.Font(None, 70)
win_text = font.render('Победа!', True, (255, 215, 0))
lose_text = font.render('LOSE!', True, (255, 0, 0))

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()

money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')
    
player = Player('hero.png', 5, win_height - 80, 4)
cyborg = Enemy('cyborg.png', win_width - 80, 280, 2)
treasure = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)

w1 = Wall(154, 205, 50 ,100, 20 ,450, 10)
w2 = Wall(154, 205, 50 ,100, 480 ,350, 10)
w3 = Wall(154, 205, 50 ,100, 20 ,10, 380)
w4 = Wall(154, 205, 50, 200, 130, 10, 200)
w5 = Wall(154, 205, 50, 200, 100, 10, 150) 
w6 = Wall(154, 205, 50, 200, 100, 200, 10)   
w7 = Wall(154, 205, 50, 300, 250, 10, 150)   
w8 = Wall(154, 205, 50, 450, 150, 150, 10)   
w9 = Wall(154, 205, 50, 500, 250, 10, 150)   
w10 = Wall(154, 205, 50, 300, 350, 200, 10)
w11 = Wall(154, 205, 50, 550, 350, 10, 130)  
w12 = Wall(154, 205, 50, 150, 300, 10, 100)

walls = sprite.Group()
for w in [w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12]:
    walls.add(w)

game = True
finish = False

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

    if not finish:
        window.blit(background, (0, 0))
        player.reset()
        player.update()

        cyborg.reset()
        cyborg.update()

        for wall in walls:
            wall.draw_wall()

        treasure.reset()

        # Проверка победы
        if sprite.collide_rect(player, treasure):
            finish = True
            window.blit(win_text, (200, 200))
            money.play()
       
        # Проверка поражения
        if sprite.spritecollide(player, walls, False) or sprite.collide_rect(player, cyborg):
            finish = True
            window.blit(lose_text, (200, 200))
            kick.play()
        
        display.update()
        
    else:  # Конец игры
        finish = False
        
        # Сброс 
        player.rect.x = 5
        player.rect.y = win_height - 80
        
        cyborg.rect.x = win_width - 80
        cyborg.rect.y = 280
        
        treasure.rect.x = win_width - 120
        treasure.rect.y = win_height - 80
        
        # Пересоздаем стены 
        walls.empty()
        w1 = Wall(154, 205, 50 ,100, 20 ,450, 10)
        w2 = Wall(154, 205, 50 ,100, 480 ,350, 10)
        w3 = Wall(154, 205, 50 ,100, 20 ,10, 380)
        w4 = Wall(154, 205, 50, 200, 130, 10, 200)
        w5 = Wall(154, 205, 50, 200, 100, 10, 150) 
        w6 = Wall(154, 205, 50, 200, 100, 200, 10)   
        w7 = Wall(154, 205, 50, 300, 250, 10, 150)   
        w8 = Wall(154, 205, 50, 450, 150, 150, 10)   
        w9 = Wall(154, 205, 50, 500, 250, 10, 150)   
        w10 = Wall(154, 205, 50, 300, 350, 200, 10)
        w11 = Wall(154, 205, 50, 550, 350, 10, 130)  
        w12 = Wall(154, 205, 50, 150, 300, 10, 100)
        
        walls.add(w1, w2, w3, w4, w5, w6, w7, w8, w9, w10, w11, w12)
        
        time.wait(3000)  
    
    clock.tick(FPS)