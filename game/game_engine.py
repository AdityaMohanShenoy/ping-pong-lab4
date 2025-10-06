import math
import pygame
from array import array
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100

        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ball = Ball(width // 2, height // 2, 7, 7, width, height)

        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # ---- Sound setup (no external .wav files needed) ----
        self._init_audio()

    # ============== AUDIO ==============
    def _init_audio(self):
        """Initialize mixer and synthesize simple tones as pygame Sounds."""
        self.snd_paddle = None
        self.snd_wall = None
        self.snd_score = None

        try:
            if not pygame.mixer.get_init():
                # Use a common sample rate; lower buffer helps latency
                pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=256)

            # Generate simple sine-wave beeps (frequency Hz, duration ms, volume 0..1)
            self.snd_paddle = self._make_beep(600, 90, 0.6)   # higher click
            self.snd_wall   = self._make_beep(400, 110, 0.6)  # lower bounce
            self.snd_score  = self._make_beep(800, 280, 0.7)  # longer chime
        except Exception:
            # Mixer might fail on some systems; game will run silently
            self.snd_paddle = self.snd_wall = self.snd_score = None

    def _make_beep(self, freq_hz: int, duration_ms: int, volume: float):
        """Return a pygame.mixer.Sound containing a sine wave beep."""
        sr = 44100  # sample rate
        n_samples = int(sr * (duration_ms / 1000.0))
        two_pi_f = 2.0 * math.pi * freq_hz

        # 16-bit signed little-endian samples
        samples = array("h", [0] * n_samples)
        amp = int(32767 * max(0.0, min(1.0, volume)))
        for i in range(n_samples):
            t = i / sr
            samples[i] = int(amp * math.sin(two_pi_f * t))

        snd = pygame.mixer.Sound(buffer=samples.tobytes())
        try:
            snd.set_volume(volume)
        except Exception:
            pass
        return snd

    def _play(self, snd):
        try:
            if snd is not None:
                snd.play()
        except Exception:
            pass

    # ============== INPUT ==============
    def handle_input(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

        # Basic window events
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit

    # ============== UPDATE ==============
    def update(self):
        # Move ball; if bounced on top/bottom, play wall sound
        if self.ball.move():  # returns True if wall bounce happened
            self._play(self.snd_wall)

        # Paddle collision; if hit, play paddle sound
        if self.ball.check_collision(self.player, self.ai):  # True on hit
            self._play(self.snd_paddle)

        # Scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self._play(self.snd_score)
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self._play(self.snd_score)
            self.ball.reset()

        # Simple AI tracking
        self.ai.auto_track(self.ball, self.height)

    # ============== RENDER ==============
    def render(self, screen):
        # Draw paddles & ball
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())

        # Center line
        pygame.draw.aaline(screen, WHITE, (self.width//2, 0), (self.width//2, self.height))

        # Scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width//4, 20))
        screen.blit(ai_text, (self.width * 3//4, 20))
