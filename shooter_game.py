
from random import randint
from pygame import *

asteroids = sprite.Group()
class player(sprite.Sprite):
    def __init__(self, name, x, y, speed):
        super().__init__()
        self.name = transform.scale(image.load(name), (75, 100))
        self.s = speed
        self.rect = self.name.get_rect()
        self.rect.x = x
        self.rect.y = y
    def load_sprite(self):
            window.blit(self.name, (self.rect.x, self.rect.y))
    def moveit(self):
        keypress = key.get_pressed()
        if keypress[K_RIGHT] and self.rect.x <= 650:
            self.rect.x += 12
        if keypress[K_LEFT] and self.rect.x >= 0:
            self.rect.x -= 12
user = player('rocket.png', 2, 400, 200)

class Boss(sprite.Sprite):
    def __init__(self, x, y, health):
        super().__init__()
        self.image = transform.scale(image.load('ufo.png'), (200, 150))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.health = health
        self.speed = 2
        self.last_shot = time.get_ticks()

    def update(self, asteroid_group):
        self.rect.x += self.speed
        if self.rect.x >= 500 or self.rect.x <= 0:
            self.speed *= -1

        now = time.get_ticks()
        if now - self.last_shot > 1000:
            new_asteroid = Asteroid(self.rect.centerx, self.rect.bottom)
            asteroid_group.add(new_asteroid)
            self.last_shot = now
        
        window.blit(self.image, (self.rect.x, self.rect.y))

class combatant(sprite.Sprite):
    def __init__(self, enemy, x, y, speed):
        super().__init__()
        self.enemy = transform.scale(image.load(enemy), (75, 100))
        self.s = speed
        self.rect = self.enemy.get_rect()
        self.rect.x = x
        self.rect.y = y
    def load_enemy(self):
        window.blit(self.enemy, (self.rect.x, self.rect.y))
    def selfmoveit(self):
        global lost
        if self.rect.y <= 500:
            self.rect.y += randint(2, 7)
        else:
            self.rect.y = 0
            self.rect.x = randint(100, 500) 
            lost += 1
enemy = combatant('ufo.png', 2, 120, 50)
enemy1 = combatant('ufo.png', 2.5, 120, 50)
enemy2 = combatant('ufo.png', 0.2, 120, 50)
enemy3 = combatant('ufo.png', 0.5, 120, 50)

'''
class warhead(sprite.Sprite):
    def __init__(self, bullet, x, y, user, slope=0):
        super().__init__()
        self.bullet = transform.scale(image.load(bullet), (20, 40))
        self.rect = self.bullet.get_rect()
        self.rect.x = user.rect.x + 28
        self.rect.y = user.rect.y
        self.slope = slope
    def load_bullet(self):
        window.blit(self.bullet, (self.rect.x, self.rect.y))          
    def shoot(self):
        self.rect.y -= 15
        self.rect.x += self.slope
'''

class Asteroid(sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = transform.scale(image.load('asteroid.png'), (150, 150))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def load_asteroid(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

    def selfmoveit(self):
        self.rect.y += 5 
        if self.rect.y > 500:
            self.kill() 








class warhead(sprite.Sprite):
    def __init__(self, bullet, x, y, user, slope=0):
        super().__init__()

        self.image_orig = transform.scale(image.load(bullet), (20, 40))
        

        angle = 0
        if slope < 0: angle = 45   
        if slope > 0: angle = -45  
        

        self.bullet = transform.rotate(self.image_orig, angle)
        
        self.rect = self.bullet.get_rect()
        self.rect.x = user.rect.x + 28
        self.rect.y = user.rect.y
        self.slope = slope

    def load_bullet(self):
        window.blit(self.bullet, (self.rect.x, self.rect.y))          
    
    def shoot(self):
        self.rect.y -= 15
        self.rect.x += self.slope
missile = warhead('bullet.png', 25, 20, user)

window = display.set_mode((700,500))
display.set_caption('pew pew game')
background = transform.scale(image.load('galaxy.jpg'), (700,500))
clock = time.Clock()
FPS = 60

asteroids = sprite.Group()
bullets = sprite.Group()
bosses = sprite.Group()
boss_spawned = False
enemies = sprite.Group()
enemies.add(enemy)
enemies.add(enemy1)
enemies.add(enemy2)
enemies.add(enemy3)
mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
init()
win_font = font.SysFont('Arial', 70) 
my_font = font.SysFont('Arial', 36)
#my_font = font.Font(None, 36)
last_time = time.get_ticks()
shots_this_second = 0
current_sps = 0
life = 5
lost = 0
score = 0
bullets_fired = 0
game = True
while game:

    if time.get_ticks() - last_time > 1000:
        current_sps = shots_this_second  
        shots_this_second = 0            
        last_time = time.get_ticks()     


    window.blit(background,(0, 0))
    text_surface = my_font.render(f"kills: {score}", True, (255, 0, 0))
    window.blit(text_surface, (10, 10))
    text_lost = my_font.render(f"Missed: {lost}", True, (0, 255, 0))
    window.blit(text_lost, (10, 40))
    text_shots = my_font.render(f"Shots: {bullets_fired}", True, (255, 255, 0))
    window.blit(text_shots, (10, 70))
    text_sps = my_font.render(f"Shots Per Sec: {int(current_sps)}", True, (0, 255, 255))
    window.blit(text_sps, (10, 100))
    text_life = my_font.render(f"Life: {life}", True, (255, 255, 255))
    window.blit(text_life, (550, 10)) 
    hit = (sprite.groupcollide(enemies, bullets, True, True))
    for i in range(len(hit)):
        score += 1 
        new_alien = combatant('ufo.png', randint(0, 625), -100, randint(2, 7))
        enemies.add(new_alien)
    user.load_sprite()
    user.moveit()

    for new_enemy in enemies:
        new_enemy.load_enemy()
        new_enemy.selfmoveit()





    if score > 0 and score % 20 == 0 and not boss_spawned:
        mega_ufo = Boss(250, 50, 10) 
        bosses.add(mega_ufo)
        boss_spawned = True

    boss_hits = sprite.groupcollide(bosses, bullets, False, True)
    for b in boss_hits:
        b.health -= 1
        if b.health <= 0:
            b.kill()
            score += 10 
            boss_spawned = False 


    bosses.update(asteroids) 
    for a in asteroids:
        a.load_asteroid()
        a.selfmoveit()


    if sprite.spritecollide(user, asteroids, True):
        life -= 1 


    keypress = key.get_pressed()


    for e in event.get():
        if e.type == QUIT:
            game = False
        

        if e.type == KEYDOWN:
            if e.key == K_SPACE or e.key == K_UP or e.key == K_w:
                bullets_fired += 1
                shots_this_second += 1
                '''
                missile = warhead('bullet.png', 25, 20, user)
                bullets.add(missile)
                fire = mixer.Sound('fire.ogg')
                fire.play()
                '''
                chance = randint(1, 5)
                if chance == 1:
                    bullet1 = warhead('bullet.png', 25, 20, user, slope=-7)
                    bullet2 = warhead('bullet.png', 25, 20, user, slope=0)
                    bullet3 = warhead('bullet.png', 25, 20, user, slope=7)
                    bullets.add(bullet1, bullet2, bullet3)
                else:
                    missile = warhead('bullet.png', 25, 20, user, slope=0)
                    bullets.add(missile)
                fire = mixer.Sound('fire.ogg')
                fire.play()



    for bullet in bullets:
        bullet.load_bullet()
        bullet.shoot()

    if score == 300:
        win_text = win_font.render('YOU WIN!', True, (0, 255, 0)) 

        game_over = True

    display.update()
    clock.tick(FPS)

    if life <= 0:
        game = False
