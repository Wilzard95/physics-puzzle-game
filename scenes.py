"""Small geometric illustrations for the game's friendly scenarios."""

import math
import pygame

SKIES = {"golf": (26, 65, 67), "football": (32, 54, 80), "ranch": (82, 57, 61),
         "pig": (67, 59, 78), "helicopter": (43, 62, 88), "duck": (36, 72, 83),
         "bakery": (88, 65, 84), "cat": (61, 58, 93), "panda": (46, 79, 65), "pigeon": (52, 64, 105)}


def background(screen, theme, rect):
    pygame.draw.rect(screen, SKIES[theme], rect, border_radius=16)
    # Background decorations are scenery; only the explicitly drawn fence blocks a path.
    for x, y in ((95, 215), (300, 185), (565, 230)):
        pygame.draw.ellipse(screen, (100, 124, 135), (x, y, 80, 15))
    if theme in ("helicopter", "duck", "bakery", "cat", "pigeon"):
        for x, h in ((155, 75), (260, 105), (405, 65), (545, 95)):
            pygame.draw.rect(screen, (39, 58, 76), (x, 645 - h, 48, h))
            for row in range(645 - h + 12, 630, 22):
                pygame.draw.rect(screen, (96, 119, 126), (x + 10, row, 8, 8))
                pygame.draw.rect(screen, (96, 119, 126), (x + 29, row, 8, 8))
        if theme == "duck":
            pygame.draw.ellipse(screen, (63, 126, 138), (360, 610, 230, 26))
    elif theme == "football":
        pygame.draw.rect(screen, (46, 77, 96), (45, 555, 750, 70))
        for row in range(565, 620, 12):
            for x in range(55 + (row % 3) * 4, 790, 18):
                pygame.draw.circle(screen, (108, 139, 151), (x, row), 2)
        pygame.draw.line(screen, (176, 199, 181), (60, 630), (780, 630), 2)
    elif theme == "ranch":
        pygame.draw.polygon(screen, (110, 82, 75), [(40, 610), (180, 465), (300, 610)])
        pygame.draw.polygon(screen, (101, 77, 75), [(200, 610), (365, 480), (520, 610)])
        pygame.draw.rect(screen, (143, 100, 82), (470, 565, 80, 66))
        pygame.draw.polygon(screen, (191, 132, 95), [(460, 565), (510, 532), (560, 565)])
    else:
        pygame.draw.ellipse(screen, (54, 105, 91), (45, 580, 400, 100))
        pygame.draw.ellipse(screen, (61, 114, 96), (340, 590, 440, 90))
        for x in (165, 420, 590):
            pygame.draw.rect(screen, (126, 101, 85), (x, 565, 9, 63))
            pygame.draw.circle(screen, (76, 140, 111), (x + 4, 552), 28)
            pygame.draw.circle(screen, (91, 154, 121), (x - 10, 563), 17)
        if theme == "pig":
            pygame.draw.ellipse(screen, (219, 160, 173), (460, 620, 110, 12))


def animal(screen, x, ground, kind):
    """Draw a calm animal beside its landing zone."""
    body = {"ranch": (181, 143, 112), "pig": (240, 166, 178), "duck": (247, 215, 110),
            "cat": (221, 190, 157), "panda": (235, 237, 226), "pigeon": (189, 196, 218)}[kind]
    pygame.draw.ellipse(screen, body, (x - 25, ground - 38, 48, 28))
    pygame.draw.circle(screen, body, (x + 19, ground - 35), 13)
    if kind in ("duck", "pigeon"):
        pygame.draw.polygon(screen, (255, 163, 73), [(x + 29, ground - 37), (x + 40, ground - 33), (x + 29, ground - 30)])
    else:
        pygame.draw.line(screen, body, (x - 13, ground - 15), (x - 13, ground), 5)
        pygame.draw.line(screen, body, (x + 10, ground - 15), (x + 10, ground), 5)
        if kind == "ranch":
            pygame.draw.line(screen, (235, 218, 191), (x + 10, ground - 44), (x + 4, ground - 52), 3)
            pygame.draw.line(screen, (235, 218, 191), (x + 25, ground - 44), (x + 31, ground - 52), 3)
        if kind == "cat":
            pygame.draw.polygon(screen, body, [(x + 9, ground - 43), (x + 11, ground - 54), (x + 17, ground - 45)])
            pygame.draw.polygon(screen, body, [(x + 22, ground - 44), (x + 30, ground - 52), (x + 30, ground - 40)])
        if kind == "panda":
            pygame.draw.circle(screen, (45, 54, 59), (x + 10, ground - 46), 5)
            pygame.draw.circle(screen, (45, 54, 59), (x + 27, ground - 46), 5)
    pygame.draw.circle(screen, (38, 38, 48), (x + 23, ground - 38), 2)


def target(screen, theme, x, ground, tolerance_px):
    gold = (255, 205, 123)
    pygame.draw.line(screen, gold, (x - tolerance_px, ground), (x + tolerance_px, ground), 6)
    if theme == "golf":
        pygame.draw.ellipse(screen, (17, 30, 36), (x - 12, ground - 4, 24, 8))
        pygame.draw.line(screen, gold, (x, ground), (x, ground - 60), 3)
        pygame.draw.polygon(screen, gold, [(x, ground - 60), (x + 26, ground - 50), (x, ground - 40)])
    elif theme == "football":
        pygame.draw.rect(screen, (236, 240, 235), (x - 24, ground - 55, 48, 55), 3)
        for gx in range(x - 16, x + 24, 10):
            pygame.draw.line(screen, (168, 183, 182), (gx, ground - 52), (gx, ground), 1)
    elif theme in ("ranch", "pig", "duck", "cat", "panda", "pigeon"):
        animal(screen, x, ground - 3, theme)
        if theme == "cat":
            pygame.draw.arc(screen, (211, 173, 115), (x - 30, ground - 22, 60, 28), math.pi, 2 * math.pi, 4)
    else:
        pygame.draw.rect(screen, (122, 155, 174), (x - 32, ground - 120, 64, 120), border_radius=4)
        pygame.draw.rect(screen, (27, 40, 55), (x - 17, ground - 36, 34, 36))
        for dx in (-20, 4):
            for dy in (15, 40, 65):
                pygame.draw.rect(screen, (236, 215, 150), (x + dx, ground - 120 + dy, 13, 12))
        pygame.draw.line(screen, gold, (x - tolerance_px, ground), (x + tolerance_px, ground), 5)


def launcher(screen, theme, x, ground, height_px, now):
    y = ground - height_px
    if theme == "helicopter":
        pygame.draw.ellipse(screen, (238, 177, 104), (x - 30, y - 33, 58, 24))
        pygame.draw.circle(screen, (145, 212, 214), (x + 12, y - 24), 7)
        pygame.draw.line(screen, (238, 177, 104), (x - 22, y - 23), (x - 46, y - 35), 5)
        pygame.draw.line(screen, (229, 235, 237), (x - 35, y - 39), (x + 35, y - 39), 3)
        pygame.draw.line(screen, (229, 235, 237), (x, y - 39), (x, y - 32), 3)
    elif theme in ("duck", "bakery", "panda", "pigeon"):
        pygame.draw.rect(screen, (216, 166, 98), (x - 20, y - 14, 40, 14), border_radius=4)
        for dx in (-12, 12):
            pygame.draw.circle(screen, (28, 37, 46), (x + dx, y), 6)
        pygame.draw.line(screen, (166, 208, 210), (x - 16, y - 15), (x + 16, y - 15), 2)
        pygame.draw.line(screen, (225, 225, 211), (x, y - 15), (x, y - 41), 2)
        pygame.draw.circle(screen, (239, 152, 137), (x, y - 51), 12)
    elif theme == "ranch":
        pygame.draw.circle(screen, (235, 195, 154), (x - 13, y - 30), 7)
        pygame.draw.line(screen, (209, 158, 106), (x - 24, y - 37), (x - 3, y - 37), 4)
        pygame.draw.rect(screen, (97, 126, 148), (x - 19, y - 23, 12, 22))
    elif theme == "pig":
        pygame.draw.ellipse(screen, (211, 182, 125), (x - 23, y - 13, 32, 12))
    elif theme == "cat":
        pygame.draw.ellipse(screen, (195, 146, 127), (x - 20, y - 10, 30, 10))


def projectile(screen, theme, point):
    x, y = point
    if theme in ("golf", "football"):
        pygame.draw.circle(screen, (247, 246, 231), point, 10)
        if theme == "football":
            pygame.draw.circle(screen, (38, 47, 54), point, 4)
            for angle in range(0, 360, 72):
                pygame.draw.circle(screen, (38, 47, 54), (x + round(7 * math.cos(math.radians(angle))), y + round(7 * math.sin(math.radians(angle)))), 2)
    elif theme == "ranch":
        pygame.draw.ellipse(screen, (239, 201, 143), (x - 12, y - 8, 24, 16), 3)
        pygame.draw.line(screen, (239, 201, 143), (x - 9, y + 5), (x - 16, y + 11), 2)
    elif theme == "pig":
        pygame.draw.ellipse(screen, (241, 197, 219), (x - 11, y - 9, 22, 18), 3)
        pygame.draw.line(screen, (241, 197, 219), (x - 7, y - 4), (x + 7, y + 4), 2)
        pygame.draw.line(screen, (241, 197, 219), (x - 7, y + 4), (x + 7, y - 4), 2)
    elif theme == "helicopter":
        pygame.draw.rect(screen, (233, 187, 120), (x - 9, y - 9, 18, 18))
        pygame.draw.line(screen, (140, 93, 67), (x, y - 9), (x, y + 9), 2)
    elif theme == "cat":
        pygame.draw.circle(screen, (241, 157, 164), point, 9)
        pygame.draw.arc(screen, (255, 229, 218), (x - 7, y - 7, 14, 14), 0, math.pi, 2)
    elif theme == "panda":
        pygame.draw.line(screen, (148, 210, 123), (x - 9, y + 7), (x + 9, y - 7), 6)
        pygame.draw.line(screen, (201, 236, 163), (x - 1, y), (x + 4, y + 5), 2)
    elif theme == "pigeon":
        pygame.draw.rect(screen, (244, 235, 205), (x - 10, y - 7, 20, 14), border_radius=2)
        pygame.draw.line(screen, (143, 143, 159), (x - 8, y - 5), (x, y + 1), 1)
        pygame.draw.line(screen, (143, 143, 159), (x + 8, y - 5), (x, y + 1), 1)
    else:
        pygame.draw.circle(screen, (243, 201, 119), point, 9)
        pygame.draw.circle(screen, (164, 114, 69), (x - 2, y - 2), 2)
