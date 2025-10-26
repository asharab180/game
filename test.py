import pygame

def main():
    pygame.init()

    # --- Window setup ---
    screen_width, screen_height = 500, 500
    screen = pygame.display.set_mode((screen_width, screen_height))
    pygame.display.set_caption('Color Changing Sprite')

    # --- Define colors ---
    colors = {
        'red': pygame.Color('red'),
        'green': pygame.Color('green'),
        'blue': pygame.Color('blue'),
        'yellow': pygame.Color('yellow'),
        'white': pygame.Color('white'),
        'black': pygame.Color('black')
    }

    current_color = colors['white']

    # --- Sprite setup ---
    x, y = 30, 30
    sprite_width, sprite_height = 60, 60
    speed = 3

    clock = pygame.time.Clock()
    done = False

    # --- Game loop ---
    while not done:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                done = True

        pressed = pygame.key.get_pressed()

        # --- Movement controls ---
        if pressed[pygame.K_LEFT]:
            x -= speed
        if pressed[pygame.K_RIGHT]:
            x += speed
        if pressed[pygame.K_UP]:
            y -= speed
        if pressed[pygame.K_DOWN]:
            y += speed

        # --- Keep the sprite inside window bounds ---
        x = max(0, min(x, screen_width - sprite_width))
        y = max(0, min(y, screen_height - sprite_height))

        # --- Color-changing logic based on position ---
        if x == 0:
            current_color = colors['blue']
        elif x == screen_width - sprite_width:
            current_color = colors['yellow']
        elif y == 0:
            current_color = colors['red']
        elif y == screen_height - sprite_height:
            current_color = colors['green']
        else:
            current_color = colors['white']

        # --- Drawing ---
        screen.fill(colors['black'])
        pygame.draw.rect(screen, current_color, (x, y, sprite_width, sprite_height))

        # --- Optional: draw border lines to mark edges ---
        pygame.draw.rect(screen, colors['white'], (0, 0, screen_width, screen_height), 2)

        pygame.display.flip()
        clock.tick(90)

    pygame.quit()

if __name__ == '__main__':
    main()
