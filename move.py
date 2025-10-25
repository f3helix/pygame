from pygame import *
init()

size = 1000, 800
window = display.set_mode(size)
display.set_caption("Move the Square with Arrow Keys")
clock = time.Clock()

player = Rect(200, 200, 50, 50)
player_speed = 5

while True:
    for e in event.get():
        if e.type == QUIT:
            quit()

    window.fill((0, 0, 0))
    draw.rect(window, (0, 200, 0), player)
    keys = key.get_pressed()
    if keys[K_w]:
        player.y -= player_speed
    if keys[K_s]:
        player.y += player_speed
    if keys[K_a]:
        player.x -= player_speed
    if keys[K_d]:
        player.x += player_speed
        
    display.update()
    clock.tick(60)
