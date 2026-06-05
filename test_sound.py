import pygame
import time

pygame.mixer.init()
pygame.mixer.music.load("alarm.wav")
pygame.mixer.music.play()

print("Playing sound...")
time.sleep(5)
