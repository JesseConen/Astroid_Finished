import pygame
import random


class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, 40, 40)
        self.speed = 5

    def handle_input(self):
        keys = pygame.key.get_pressed()
        dx = dy = 0

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            dx -= self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            dx += self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            dy -= self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            dy += self.speed

        return dx, dy

    def move(self, dx, dy, screen_w, screen_h):
        self.rect.x += dx
        self.rect.y += dy
        self.rect.clamp_ip(pygame.Rect(0, 0, screen_w, screen_h))

    def draw(self, screen):
        pygame.draw.rect(screen, (60, 160, 255), self.rect)


class Coin:
    def __init__(self, screen_w, screen_h):
        self.r = 12
        self.screen_w = screen_w
        self.screen_h = screen_h
        self.pos = pygame.Vector2(0, 0)
        self.respawn()

    def respawn(self):
        self.pos.x = random.randint(self.r, self.screen_w - self.r)
        self.pos.y = random.randint(self.r, self.screen_h - self.r)

    def collides_with_player(self, player_rect):
        coin_rect = pygame.Rect(int(self.pos.x - self.r), int(self.pos.y - self.r), self.r * 2, self.r * 2)
        return coin_rect.colliderect(player_rect)

    def draw(self, screen):
        pygame.draw.circle(screen, (255, 220, 60), (int(self.pos.x), int(self.pos.y)), self.r)


class Game:
    def __init__(self):
        pygame.init()
        self.W, self.H = 640, 360
        self.screen = pygame.display.set_mode((self.W, self.H))
        pygame.display.set_caption("Collect the Coin (tiny pygame game)")

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 32)

        self.reset()

    def reset(self):
        self.player = Player(self.W // 2 - 20, self.H // 2 - 20)
        self.coin = Coin(self.W, self.H)
        self.score = 0

    def draw_ui(self):
        text = self.font.render(f"Score: {self.score}   (R to reset, ESC to quit)", True, (240, 240, 240))
        self.screen.blit(text, (10, 10))

    def run(self):
        running = True
        while running:
            dt = self.clock.tick(60) 

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        self.reset()

            dx, dy = self.player.handle_input()
            self.player.move(dx, dy, self.W, self.H)

            if self.coin.collides_with_player(self.player.rect):
                self.score += 1
                self.coin.respawn()

            self.screen.fill((20, 20, 30))
            self.coin.draw(self.screen)
            self.player.draw(self.screen)
            self.draw_ui()
            pygame.display.flip()

        pygame.quit()


if __name__ == "__main__":

    Game().run()
