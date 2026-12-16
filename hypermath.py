import pygame
import random

pygame.init()
pygame.mixer.init()

PLATUMS, AUGSTUMS = 800, 600
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("HYPERMATH")

pulkstenis = pygame.time.Clock()

BALTS = (255, 255, 255)
ZILS = (50, 180, 255)
ZALS = (50, 220, 120)
SARKANS = (240, 60, 60)
DZELTENS = (255, 215, 0)
FONS = (20, 25, 40)

fonts = pygame.font.SysFont("Arial", 25, bold=True)
lielais = pygame.font.SysFont("Arial", 45, bold=True)

# Skaņas efekti
import os

mapes_cels = os.path.dirname(os.path.abspath(__file__))

pareiza_skana = pygame.mixer.Sound(
    os.path.join(mapes_cels, "correct.mp3")
)

nepareiza_skana = pygame.mixer.Sound(
    os.path.join(mapes_cels, "incorrect.mp3")
)
print("Correct sound loaded:", pareiza_skana)
print("Incorrect sound loaded:", nepareiza_skana)

speletajs = pygame.Rect(380, 300, 40, 40)

punkti = 0
dzivibas = 3
laiks = 60

sakums = True
beigas = False

atbildes = []
pareiza = 0
piemers = ""


def jauns_piemers():
    global pareiza, piemers, atbildes

    a = random.randint(1, 10)
    b = random.randint(1, 10)

    if random.choice([True, False]):
        piemers = f"{a} + {b} = ?"
        pareiza = a + b
    else:
        piemers = f"{a} x {b} = ?"
        pareiza = a * b

    nepareiza = pareiza + random.choice([-3, -2, -1, 1, 2, 3])

    atbildes = [pareiza, nepareiza]
    random.shuffle(atbildes)


def teksts(teksts, x, y, krasa=BALTS, fonts_izvele=fonts):
    attels = fonts_izvele.render(teksts, True, krasa)
    ekrans.blit(attels, (x, y))


def restartet():
    global punkti, dzivibas, laiks, beigas

    punkti = 0
    dzivibas = 3
    laiks = 60
    beigas = False

    speletajs.center = (400, 300)
    jauns_piemers()


jauns_piemers()
darbojas = True

while darbojas:

    dt = pulkstenis.tick(60) / 1000

    for notikums in pygame.event.get():

        if notikums.type == pygame.QUIT:
            darbojas = False

        if notikums.type == pygame.KEYDOWN:

            if sakums and notikums.key == pygame.K_SPACE:
                sakums = False
                restartet()

            elif beigas and notikums.key == pygame.K_r:
                restartet()

    if not sakums and not beigas:

        laiks -= dt

        if laiks <= 0:
            laiks = 0
            beigas = True

        taustini = pygame.key.get_pressed()

        atrums = 5

        if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
            speletajs.x -= atrums

        if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
            speletajs.x += atrums

        if taustini[pygame.K_UP] or taustini[pygame.K_w]:
            speletajs.y -= atrums

        if taustini[pygame.K_DOWN] or taustini[pygame.K_s]:
            speletajs.y += atrums

        speletajs.clamp_ip(ekrans.get_rect())

        for i, atbilde in enumerate(atbildes):

            if i == 0:
                kaste = pygame.Rect(100, 450, 200, 80)
            else:
                kaste = pygame.Rect(500, 450, 200, 80)

            if speletajs.colliderect(kaste):

                if atbilde == pareiza:
                    punkti += 1
                    pareiza_skana.play()
                else:
                    dzivibas -= 1
                    nepareiza_skana.play()

                if dzivibas <= 0:
                    beigas = True
                else:
                    speletajs.center = (400, 300)
                    jauns_piemers()

                break

    ekrans.fill(FONS)

    if sakums:

        teksts("HYPERMATH", 250, 150, DZELTENS, lielais)
        teksts("Atrisini matematikas uzdevumus!", 190, 250)
        teksts("Kusties ar WASD vai bultinam", 210, 310)
        teksts("Nospied SPACE, lai saktu!", 230, 400, ZALS)

    else:

        teksts(f"Punkti: {punkti}", 30, 20, ZALS)
        teksts(f"Dzivibas: {dzivibas}", 300, 20, SARKANS)
        teksts(f"Laiks: {int(laiks)}", 600, 20, DZELTENS)

        if not beigas:

            attels = lielais.render(piemers, True, BALTS)
            ekrans.blit(attels, (400 - attels.get_width() // 2, 150))

            pygame.draw.rect(ekrans, ZILS, (100, 450, 200, 80))
            pygame.draw.rect(ekrans, ZILS, (500, 450, 200, 80))

            teksts(str(atbildes[0]), 180, 475)
            teksts(str(atbildes[1]), 580, 475)

            pygame.draw.rect(ekrans, ZALS, speletajs)

        else:

            teksts("SPĒLE BEIDZĀS!", 230, 180, DZELTENS, lielais)
            teksts(f"Tavi punkti: {punkti}", 300, 270, ZALS)
            teksts("Nospied R, lai speletu velreiz", 190, 370, BALTS)

    pygame.display.flip()

pygame.quit()
