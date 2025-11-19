import json
import time

import pygame as pg
import pytmx
from pygame.sprite import collide_mask

pg.init()

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
FPS = 60
TILE_SCALE = 2

font = pg.font.Font(None, 36)

class Portal(pg.sprite.Sprite):
    def __init__(self, x, y):
        super(Portal, self).__init__()
        self.load_animation()
        self.current_animation = self.animation
        self.image = self.current_animation[0]
        self.mask = pg.mask.from_surface(self.image)
        self.current_image = 0
        self.rect = self.image.get_rect()
        self.timer = pg.time.get_ticks()
        self.interval = 200
        self.rect.x = x - 70
        self.rect.bottom = y + 50


    def load_animation(self):
        tile_size = 64
        tile_scale = 3

        self.animation = []
        num_image = 8

        spritesheet = pg.image.load(
            'C:\\Users\\User\\PycharmProjects\\Platformer\\sprites\\Green Portal Sprite Sheet.png').convert_alpha()
        for i in range(num_image):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.animation.append(image)

    def update(self):
        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image += 1
            if self.current_image >= len(self.current_animation):
                self.current_image = 0
            self.image = self.current_animation[self.current_image]
            self.timer = pg.time.get_ticks()


class Coins(pg.sprite.Sprite):
    def __init__(self, x, y):
        super(Coins, self).__init__()

        self.load_animation()
        self.current_animation = self.animation
        self.image = self.current_animation[0]
        self.current_image = 0
        self.rect = self.image.get_rect()
        self.timer = pg.time.get_ticks()
        self.interval = 200
        self.rect.x = x
        self.rect.y = y


    def load_animation(self):
        tile_size = 16
        tile_scale = 3

        self.animation = []
        num_image = 5

        spritesheet = pg.image.load(
            'C:\\Users\\User\\PycharmProjects\\Platformer\\sprites\\Coin_Gems\\MonedaD.png')
        for i in range(num_image):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.animation.append(image)


    def update(self, ):
        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image += 1
            if self.current_image >= len(self.current_animation):
                self.current_image = 0
            self.image = self.current_animation[self.current_image]
            self.timer = pg.time.get_ticks()


class Ball(pg.sprite.Sprite):
    def __init__(self, player_rect, direction):
        super(Ball, self).__init__()

        self.direction = direction
        self.speed = 15

        self.image = pg.image.load('C:\\Users\\User\\PycharmProjects\\Platformer\\sprites\\шар.png')
        self.image = pg.transform.scale(self.image, (30, 30))

        self.rect = self.image.get_rect()

        if self.direction == 'right':
            self.rect.x = player_rect.right
        elif self.direction == 'left':
            self.rect.x = player_rect.left
        self.rect.y = player_rect.centery


    def update(self,):
        if self.direction == 'right':
            self.rect.x += self.speed
        elif self.direction == 'left':
            self.rect.x -= self.speed


class Player(pg.sprite.Sprite):
    def __init__(self, map_width, map_height):
        super(Player, self).__init__()

        self.load_animation()
        self.current_animation = self.run_animation_right
        self.image = self.current_animation[0]
        self.current_image = 0
        self.rect = self.image.get_rect()
        self.rect.center = (200, 100)  # Начальное положение персонажа

        # Начальная скорость и гравитация
        self.velocity_x = 0
        self.velocity_y = 0
        self.gravity = 2
        self.is_jumping = False
        self.map_width = map_width * TILE_SCALE
        self.map_height = map_height * TILE_SCALE

        self.timer = pg.time.get_ticks()
        self.interval = 200
        self.hp = 10
        self.damage_timer = pg.time.get_ticks()
        self.damage_interval = 1000
    def get_damage(self):
        if pg.time.get_ticks() - self.damage_timer > self.damage_interval:
            self.hp -= 4
            self.damage_timer = pg.time.get_ticks()


    def load_animation(self):
        tile_size = 32
        tile_scale = 3

        self.idle_animation_right = []
        num_image = 5

        spritesheet = pg.image.load('C:\\Users\\User\\PycharmProjects\\Platformer\\sprites\\2 - Lil Wiz\\Idle_(32 x 32).png')
        for i in  range(num_image):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.idle_animation_right.append(image)
        self.idle_animation_left = [pg.transform.flip(image, True, False) for image in self.idle_animation_right ]

        self.run_animation_right = []
        num_image = 6
        spritesheet = pg.image.load('C:\\Users\\User\\PycharmProjects\\Platformer\\sprites\\2 - Lil Wiz\\Running_(32 x 32).png')
        for i in range(num_image):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.run_animation_right.append(image)
        self.run_animation_left = [pg.transform.flip(image, True, False) for image in self.run_animation_right]

    def update(self, platforms):


        keys = pg.key.get_pressed()
        if keys[pg.K_SPACE] and not self.is_jumping:
            self.jump()
        if keys[pg.K_a]:
            if self.current_animation != self.run_animation_left:
                self.current_animation = self.run_animation_left
                self.current_image = 0


            self.velocity_x = -10
        elif keys[pg.K_d]:
            self.velocity_x = 10
            if self.current_animation != self.run_animation_right:
                self.current_animation = self.run_animation_right
                self.current_image = 0

        else:
            if self.current_animation == self.run_animation_right:
                self.current_animation = self.idle_animation_right
                self.current_image = 0
            elif self.current_animation == self.run_animation_left:
                self.current_animation = self.idle_animation_left
                self.current_image = 0
            self.velocity_x = 0

        new_x = self.rect.x + self.velocity_x
        if 0 <= new_x <= self.map_width - self.rect.width:
            self.rect.x = new_x

        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        for platform in platforms:

            if platform.rect.collidepoint(self.rect.midbottom):
                self.rect.bottom = platform.rect.top
                self.velocity_y = 0
                self.is_jumping = False
            elif platform.rect.collidepoint(self.rect.midtop):
                self.rect.top = platform.rect.bottom
                self.velocity_y = 0
            elif platform.rect.collidepoint(self.rect.midright):
                self.rect.right = platform.rect.left

            elif platform.rect.collidepoint(self.rect.midleft):
                self.rect.left = platform.rect.right


        if pg.time.get_ticks() - self.timer > self.interval:
            self.current_image += 1
            if self.current_image >= len(self.current_animation):
                self.current_image = 0
            self.image = self.current_animation[self.current_image]
            self.timer = pg.time.get_ticks()

    def jump(self):
        self.velocity_y -= 40
        self.is_jumping = True



class Platform(pg.sprite.Sprite):
    def __init__(self, image, x, y, wight, height):
        super(Platform, self).__init__()

        self.image = pg.transform.scale(image, (wight * TILE_SCALE, height * TILE_SCALE))
        self.rect = self.image.get_rect()
        self.rect.x = x * TILE_SCALE
        self.rect.y = y * TILE_SCALE



class Crocodile(pg.sprite.Sprite):
    def __init__(self, map_width, map_height, start_pos, final_pos ):
        super(Crocodile, self).__init__()


        self.direction = 'right'
        self.load_animation()
        self.current_animation = self.run_animation_left
        self.image = self.current_animation[0]
        self.current_image = 0
        self.rect = self.image.get_rect()
        self.rect.bottomleft = start_pos # Начальное положение персонажа
        self.left_edge = start_pos[0]
        self.right_edge = final_pos[0] + self.image.get_width()

        # Начальная скорость и гравитация
        self.velocity_x = 0
        self.velocity_y = 0
        self.gravity = 2
        self.map_width = map_width * TILE_SCALE
        self.map_height = map_height * TILE_SCALE


        self.timer = pg.time.get_ticks()
        self.interval = 200


    def load_animation(self):
        tile_size = 32
        tile_scale = 4

        self.run_animation_right = []
        num_image = 6

        spritesheet = pg.image.load('C:\\Users\\User\\PycharmProjects\\Platformer\\sprites\\6 - Mr. Chomps\\Crawling_(32 x 32).png')
        for i in  range(num_image):
            x = i * tile_size
            y = 0
            rect = pg.Rect(x, y, tile_size, tile_size)
            image = spritesheet.subsurface(rect)
            image = pg.transform.scale(image, (tile_size * tile_scale, tile_size * tile_scale))
            self.run_animation_right.append(image)
        self.run_animation_left = [pg.transform.flip(image, True, False) for image in self.run_animation_right ]


    def update(self, platforms):
        if self.direction == 'right':
            self.velocity_x = 3
            if self.rect.right >= self.right_edge:
                self.direction = 'left'
                self.current_animation = self.run_animation_right
        elif self.direction == 'left':
            self.velocity_x = -3
            if self.rect.left <= self.left_edge:
                self.direction = 'right'
                self.current_animation = self.run_animation_left

        new_x = self.rect.x + self.velocity_x
        if 0 <= new_x <= self.map_width - self.rect.width:
            self.rect.x = new_x

        self.velocity_y += self.gravity
        self.rect.y += self.velocity_y

        for platform in platforms:

            if platform.rect.collidepoint(self.rect.midbottom):
                self.rect.bottom = platform.rect.top
                self.velocity_y = 0
            elif platform.rect.collidepoint(self.rect.midtop):
                self.rect.top = platform.rect.bottom
                self.velocity_y = 0
            elif platform.rect.collidepoint(self.rect.midright):
                self.rect.right = platform.rect.left

            elif platform.rect.collidepoint(self.rect.midleft):
                self.rect.left = platform.rect.right


            if pg.time.get_ticks() - self.timer > self.interval:
                self.current_image += 1
                if self.current_image >= len(self.current_animation):
                    self.current_image = 0
                self.image = self.current_animation[self.current_image]
                self.timer = pg.time.get_ticks()




class Game:
    def __init__(self):
        self.screen = pg.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pg.display.set_caption("Платформер")
        self.level = 1
        self.setup()

    #noinspection PyAttributeOutsideInit
    def setup(self):
        self.collected_coins = 0
        self.mode = 'game'
        self.clock = pg.time.Clock()
        self.is_running = False
        self.camera_x = 0
        self.camera_y = 0
        self.camera_speed = 4

        self.all_sprites = pg.sprite.Group()
        self.platform = pg.sprite.Group()
        self.enemies = pg.sprite.Group()
        self.balls = pg.sprite.Group()
        self.coins = pg.sprite.Group()
        self.portals = pg.sprite.Group()

        self.tmx_map = pytmx.load_pygame(f'C:\\Users\\User\\PycharmProjects\\Platformer\\map\\level_{self.level}.tmx')
        self.map_pixel_width = self.tmx_map.width * self.tmx_map.tilewidth * TILE_SCALE
        self.map_pixel_height = self.tmx_map.height * self.tmx_map.tileheight * TILE_SCALE


        self.player = Player(self.map_pixel_width, self.map_pixel_height)
        self.all_sprites.add(self.player)




        for layer in self.tmx_map:
            if layer.name == 'platforms':
                for x, y, gid in layer:
                    tile = self.tmx_map.get_tile_image_by_gid(gid)
                    if tile:
                        platform = Platform(tile, x * self.tmx_map.tilewidth, y * self.tmx_map.tileheight,
                                            self.tmx_map.tilewidth, self.tmx_map.tileheight)
                        self.platform.add(platform)
                        self.all_sprites.add(platform)
            elif layer.name == 'coins':
                for x, y, gid in layer:
                    tile = self.tmx_map.get_tile_image_by_gid(gid)
                    if tile:
                        coin = Coins( x * self.tmx_map.tilewidth * TILE_SCALE, y * self.tmx_map.tileheight * TILE_SCALE)
                        self.coins.add(coin)
                        self.all_sprites.add(coin)
                self.coins_amount = len(self.coins.sprites())  # новая строка

            elif layer.name == 'portal':
                for x, y, gid in layer:
                    tile = self.tmx_map.get_tile_image_by_gid(gid)
                    if tile:
                        portal = Portal(x * self.tmx_map.tilewidth * TILE_SCALE, y * self.tmx_map.tileheight * TILE_SCALE)
                        self.portals.add(portal)
                        self.all_sprites.add(portal)


        with open(f'C:\\Users\\User\\PycharmProjects\\Platformer\\map\\level{self.level}_enemies.json', 'r') as json_file:
            data = json.load(json_file)

        for enemy in data['enemies']:
            if enemy['name'] == 'crocodile':

                x1 = enemy['start_pos'][0] * TILE_SCALE * self.tmx_map.tilewidth
                y1 = enemy['start_pos'][1] * TILE_SCALE * self.tmx_map.tilewidth
                x2 = enemy['final_pos'][0] * TILE_SCALE * self.tmx_map.tilewidth
                y2 = enemy['final_pos'][1] * TILE_SCALE * self.tmx_map.tilewidth

                crocodile = Crocodile(self.map_pixel_width, self.map_pixel_height, [x1,y1], [x2,y2])
                self.enemies.add(crocodile)
                self.all_sprites.add(crocodile)
            elif enemy['name'] == 'crocodile2':

                x1 = enemy['start_pos'][0] * TILE_SCALE * self.tmx_map.tilewidth
                y1 = enemy['start_pos'][1] * TILE_SCALE * self.tmx_map.tilewidth
                x2 = enemy['final_pos'][0] * TILE_SCALE * self.tmx_map.tilewidth
                y2 = enemy['final_pos'][1] * TILE_SCALE * self.tmx_map.tilewidth

                crocodile2 = Crocodile(self.map_pixel_width, self.map_pixel_height, [x1,y1], [x2,y2])
                self.enemies.add(crocodile2)
                self.all_sprites.add(crocodile2)

        self.run()


    def run(self):
        self.is_running = True
        while self.is_running:
            self.event()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pg.quit()
        quit()

    def event(self):
        keys = pg.key.get_pressed()
        for event in pg.event.get():
            if event.type == pg.QUIT:
                self.is_running = False
            if event.type == pg.KEYDOWN:

                if event.key == pg.K_RETURN:
                    if event.key == pg.K_RETURN:  # нажатие на Enter (в pygame это pg.K_RETURN)
                        if self.player.current_animation in (self.player.run_animation_right,self.player.idle_animation_right):
                            direction = 'right'
                        else:
                            direction = 'left'
                    ball = Ball(self.player.rect, direction)
                    self.balls.add(ball)
                    self.all_sprites.add(ball)


            if self.mode == 'game over':
                if event.type == pg.KEYDOWN:
                    self.setup()

        keys = pg.key.get_pressed()

        # if keys[pg.K_LEFT]:
        #     self.camera_x += self.camera_speed
        # if keys[pg.K_RIGHT]:
        #     self.camera_x -= self.camera_speed
        # if keys[pg.K_UP]:
        #     self.camera_y += self.camera_speed
        # if keys[pg.K_DOWN]:
        #     self.camera_y -= self.camera_speed
    def update(self):
        if self.player.rect.top > self.tmx_map.width * self.tmx_map.tilewidth * TILE_SCALE:
            self.player.hp = 0


        self.balls.update()
        pg.sprite.groupcollide(self.balls, self.enemies, True, True)
        pg.sprite.groupcollide(self.balls, self.platform, True, False)
        self.player.update(self.platform)
        self.coins.update()
        self.portals.update()
        touch = pg.sprite.spritecollide(self.player, self.coins, True )

        for i in touch:
            self.collected_coins += 1
        touch = pg.sprite.spritecollide(self.player, self.portals, False, pg.sprite.collide_mask)
        if self.coins_amount == self.collected_coins:
            for i in touch:
                self.level += 1
                if self.level == 4:
                    quit()
                self.setup()

        for enemy in self.enemies.sprites():
            if collide_mask(self.player, enemy):
                self.player.get_damage()
        for enemy in self.enemies.sprites():
            if collide_mask(self.player, enemy):
                self.player.get_damage()
        if self.player.hp <= 0:
            self.mode = 'game over'
            return
        for enemy in self.enemies.sprites():
            enemy.update(self.platform)

        self.camera_x = self.player.rect.x - SCREEN_WIDTH // 2
        self.camera_y = self.player.rect.y - SCREEN_HEIGHT // 2
        self.camera_x = max(0, min(self.camera_x, self.map_pixel_width - SCREEN_WIDTH))
        self.camera_y = max(0, min(self.camera_y, self.map_pixel_height - SCREEN_HEIGHT))


    def draw(self):
        self.screen.fill('light blue')


        for sprite in self.all_sprites:
            self.screen.blit(sprite.image, sprite.rect.move(-self.camera_x, -self.camera_y))

        pg.draw.rect(self.screen, pg.Color("red"), (10,10,self.player.hp * 15, 15))
        pg.draw.rect(self.screen, pg.Color("black"), (10,10, 10 * 15, 15), 1,)
        if self.mode == 'game over':
            text = font.render('Вы проиграли', True, (255,0,0))
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(text, text_rect)
        pg.display.flip()


if __name__ == "__main__":
    game = Game()