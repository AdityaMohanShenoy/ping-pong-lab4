import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

    def move(self):
        """
        Move the ball. Return True if we bounced on the top/bottom wall.
        (Engine uses this to play the wall sound.)
        """
        self.x += self.velocity_x
        self.y += self.velocity_y

        wall_bounce = False
        if self.y <= 0:
            self.y = 0
            self.velocity_y *= -1
            wall_bounce = True
        elif self.y + self.height >= self.screen_height:
            self.y = self.screen_height - self.height
            self.velocity_y *= -1
            wall_bounce = True

        return wall_bounce

    def check_collision(self, player, ai):
        """
        Check paddle collisions. Return True if we hit either paddle.
        (Engine uses this to play the paddle sound.)
        """
        hit = False
        r = self.rect()

        if r.colliderect(player.rect()):
            # snap outside the paddle to prevent sticking
            self.x = player.x + player.width
            self.velocity_x *= -1
            hit = True
        elif r.colliderect(ai.rect()):
            self.x = ai.x - self.width
            self.velocity_x *= -1
            hit = True

        return hit

    def reset(self):
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(int(self.x), int(self.y), self.width, self.height)
