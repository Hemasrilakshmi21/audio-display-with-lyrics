import pygame
import time

pygame.mixer.init()
pygame.mixer.music.load("Chinni gundelo.mp3")
pygame.mixer.music.play()

lyrics = []

with open("lyrics.txt", "r", encoding="utf-8") as file:
    lines = [line.strip() for line in file if line.strip()]

i = 0
while i < len(lines):
    if lines[i].startswith("[") and lines[i].endswith("]"):
        try:
            timestamp = int(lines[i][1:-1])
            lyric = lines[i + 1]
            lyrics.append((timestamp, lyric))
            i += 2
        except (ValueError, IndexError):
            i += 1
    else:
        i += 1

start_time = time.time()

for timestamp, line in lyrics:
    while time.time() - start_time < timestamp:
        pass
    print(line)

while pygame.mixer.music.get_busy():
    time.sleep(0.1)
