import os
if os.name == "nt":
    import ctypes
    ctypes.windll.user32.ShowWindow(ctypes.windll.kernel32.GetConsoleWindow(), 0)

import pygame
import sys
import time
import random

pygame.init()
pygame.display.set_caption("Programming With Uneeb")

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
font = pygame.font.SysFont("segoeui", 48, bold=True)

lyrics = [
    "Ho shaamil hua tu aise",
    "Dil mein sabar ho jaise",
    "Phir besabar main hoke",
    "Kaise jeeyon",
    "Yeh jaan le ke hai",
    ":)"
]

colors = [
    (255, 182, 193),
    (176, 224, 230),
    (255, 228, 181),
    (144, 238, 144),
    (255, 160, 122),
    (200, 10, 20),
]

durations = [1.2] * len(lyrics)

def typewriter_text(line, color, bg_color, char_delay=0.07, duration=1.2):
    screen.fill(bg_color)
    pygame.display.flip()
    text = ""
    for ch in line:
        text += ch
        text_surface = font.render(text, True, color)
        rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        screen.fill(bg_color)
        screen.blit(text_surface, rect)
        pygame.display.flip()
        time.sleep(char_delay)
    time.sleep(duration)
    for alpha in range(255, -1, -5):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        text_surface.set_alpha(alpha)
        screen.fill(bg_color)
        screen.blit(text_surface, rect)
        pygame.display.flip()
        time.sleep(0.02)

for i, line in enumerate(lyrics):
    bg = random.choice(colors)
    typewriter_text(line, (0, 0, 0), bg, char_delay=0.06, duration=durations[i])

time.sleep(1.0)
pygame.quit()
