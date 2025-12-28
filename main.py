import random

import pgzrun
import pygame
from pgzero.actor import Actor


TILE_SIZE = 32
WIDTH = 800
HEIGHT = 576

velocity_y = 0
gravity = 0.5
jump_strength = -12
on_ground = False
frame_count = 0
score = 0
lives = 3
game_over = False

MENU = 0
PLAYING = 1
game_state = MENU

muted_sound = False
music_started = False

tiles = [None, 'tile_0011', 'tile_0253']
tile_rects = []

maze = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2, 2, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
]

player = Actor("player_idle_0")
player.pos = (2 * TILE_SIZE, 15 * TILE_SIZE)

monster = Actor("tile_0380")
monster_speed = 2


def spawn_monster():
    side = random.choice(["top", "bottom", "left", "right"])

    if side == "top":
        monster.x = random.randint(0, WIDTH)
        monster.y = -monster.height
    elif side == "bottom":
        monster.x = random.randint(0, WIDTH)
        monster.y = HEIGHT + monster.height
    elif side == "left":
        monster.x = -monster.width
        monster.y = random.randint(0, HEIGHT)
    else:
        monster.x = WIDTH + monster.width
        monster.y = random.randint(0, HEIGHT)


spawn_monster()

start_button = pygame.Rect((0, 0), (200, 50))
start_button.center = (WIDTH // 2, HEIGHT // 2)

exit_button = pygame.Rect((0, 0), (200, 50))
exit_button.center = (WIDTH // 2, HEIGHT // 2 + 60)

muted_button = pygame.Rect((0, 0), (200, 50))
muted_button.center = (WIDTH // 2, HEIGHT // 2 + 120)

projectiles = []
player_facing_right = True
can_shoot = True
shoot_cooldown = 0

current_state = "player_idle"

player_idle = [
    "player_idle_0",
    "player_idle_1",
    "player_idle_2",
    "player_idle_3",
    "player_idle_4",
    "player_idle_5",
    "player_idle_6",
    "player_idle_7",
    "player_idle_8",
]

player_run_right = [
    "player_run_right_0",
    "player_run_right_1",
    "player_run_right_2",
    "player_run_right_3",
    "player_run_right_4",
    "player_run_right_5",
]

player_run_left = [
    "player_run_left_0",
    "player_run_left_1",
    "player_run_left_2",
    "player_run_left_3",
    "player_run_left_4",
    "player_run_left_5",
]

monster_moving = [
    "tile_0380",
    "tile_0381",
    "tile_0382",
    "tile_0383",
    "tile_0384",
    "tile_0385",
    "tile_0386",
]


def create_tile_rects():
    global tile_rects
    tile_rects = []

    for row in range(len(maze)):
        for column in range(len(maze[row])):
            if maze[row][column] != 0:
                x = column * TILE_SIZE
                y = row * TILE_SIZE
                tile_rects.append(
                    pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
                )


create_tile_rects()

HITBOX_WIDTH = 18
HITBOX_HEIGHT = 28
HITBOX_OFFSET_X = 4
HITBOX_OFFSET_Y = 20


def get_player_rect():
    x = player.x - HITBOX_WIDTH / 2 + HITBOX_OFFSET_X
    y = player.y - HITBOX_HEIGHT / 2 + HITBOX_OFFSET_Y
    return pygame.Rect(x, y, HITBOX_WIDTH, HITBOX_HEIGHT)


def check_collision_horizontal(dx):
    player_rect = get_player_rect()
    player_rect.x += dx

    for tile_rect in tile_rects:
        if player_rect.colliderect(tile_rect):
            if dx > 0:
                return tile_rect.left - HITBOX_WIDTH / 2 + HITBOX_OFFSET_X
            if dx < 0:
                return tile_rect.right + HITBOX_WIDTH / 2 + HITBOX_OFFSET_X

    return player.x + dx


def check_collision_vertical():
    global velocity_y, on_ground

    player_rect = get_player_rect()
    player_rect.y += velocity_y
    on_ground = False

    for tile_rect in tile_rects:
        if player_rect.colliderect(tile_rect):
            if velocity_y > 0:
                player.y = (
                    tile_rect.top
                    - HITBOX_HEIGHT / 2
                    - HITBOX_OFFSET_Y
                )
                velocity_y = 0
                on_ground = True
                return

            if velocity_y < 0:
                player.y = (
                    tile_rect.bottom
                    + HITBOX_HEIGHT / 2
                    - HITBOX_OFFSET_Y
                )
                velocity_y = 0
                return

    player.y += velocity_y


def update():
    global music_started
    global score, lives, game_over
    global velocity_y, on_ground, frame_count
    global current_state, player_facing_right
    global can_shoot, shoot_cooldown

    if not muted_sound and not music_started:
        music.play("tool_the_pot")
        music_started = True

    if muted_sound and music_started:
        music.stop()
        music_started = False

    if game_state != PLAYING:
        return

    frame_count += 1
    moving = False
    dx = 0

    if keyboard.a:
        dx = -3
        current_state = "player_run_left"
        moving = True
        player_facing_right = False

    if keyboard.d:
        dx = 3
        current_state = "player_run_right"
        moving = True
        player_facing_right = True

    if not moving:
        current_state = "player_idle"

    if frame_count % 5 == 0:
        monster.image = monster_moving[
            (frame_count // 5) % len(monster_moving)
        ]

        if current_state == "player_run_left":
            frames = player_run_left
        elif current_state == "player_run_right":
            frames = player_run_right
        else:
            frames = player_idle

        player.image = frames[
            (frame_count // 5) % len(frames)
        ]

    if dx != 0:
        player.x = check_collision_horizontal(dx)

    player.left = max(player.left, 0)
    player.right = min(player.right, WIDTH)

    if keyboard.space and on_ground:
        velocity_y = jump_strength
        on_ground = False

    if keyboard.e and can_shoot:
        projectile = Actor("nightborne_power")
        projectile.pos = player.pos
        projectile.direction = 1 if player_facing_right else -1
        projectiles.append(projectile)
        can_shoot = False
        shoot_cooldown = 20

        if not muted_sound:
            sounds.laserlarge_002.play()

    if not can_shoot:
        shoot_cooldown -= 1
        if shoot_cooldown <= 0:
            can_shoot = True

    for projectile in projectiles[:]:
        projectile.x += projectile.direction * 8

        if projectile.x < 0 or projectile.x > WIDTH:
            projectiles.remove(projectile)
        elif projectile.colliderect(monster):
            projectiles.remove(projectile)
            spawn_monster()
            score += 1

    velocity_y += gravity

    dx_monster = player.x - monster.x
    dy_monster = player.y - monster.y
    distance = (dx_monster ** 2 + dy_monster ** 2) ** 0.5

    if distance > 0:
        monster.x += (dx_monster / distance) * monster_speed
        monster.y += (dy_monster / distance) * monster_speed

    if monster.colliderect(player):
        lives -= 1

        if not muted_sound:
            sounds.lowfrequency_explosion_001.play()

        spawn_monster()

        if lives <= 0:
            game_over = True
            return

    check_collision_vertical()


def draw():
    screen.clear()
    screen.blit("background", (0, 0))

    if game_state == MENU:
        screen.draw.rect(start_button, "white")
        screen.draw.text(
            "Iniciar",
            center=start_button.center,
            fontsize=32,
            color="white",
        )

        screen.draw.rect(exit_button, "white")
        screen.draw.text(
            "Sair",
            center=exit_button.center,
            fontsize=32,
            color="white",
        )

        screen.draw.rect(muted_button, "white")
        screen.draw.text(
            "Ligar sons" if muted_sound else "Desligar sons",
            center=muted_button.center,
            fontsize=32,
            color="white",
        )

    elif game_state == PLAYING:
        for row in range(len(maze)):
            for column in range(len(maze[row])):
                tile = tiles[maze[row][column]]
                if tile:
                    screen.blit(
                        tile,
                        (column * TILE_SIZE, row * TILE_SIZE),
                    )

        for projectile in projectiles:
            projectile.draw()

        if game_over:
            screen.draw.text(
                "GAME OVER",
                center=(WIDTH // 2, HEIGHT // 2),
                fontsize=60,
                color="red",
            )
        else:
            screen.draw.text(f"Score: {score}", (10, 10))
            screen.draw.text(f"Lives: {lives}", (10, 30))
            player.draw()
            monster.draw()


def on_mouse_down(pos):
    global game_state, muted_sound

    if game_state == MENU or game_over:
        if start_button.collidepoint(pos):
            game_state = PLAYING
            if not muted_sound:
                sounds.doorclose_001.play()

        elif exit_button.collidepoint(pos):
            exit()

        elif muted_button.collidepoint(pos):
            muted_sound = not muted_sound

pgzrun.go()
