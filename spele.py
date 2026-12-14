import pygame
import random
import math

pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS = 800
AUGSTUMS = 600

FONS = (20, 25, 40)
ZALS = (50, 220, 120)
DZELTENS = (255, 215, 0)
SARKANS = (240, 60, 60)
ZILS = (50, 180, 255)
BALTS = (255, 255, 255)
VIOLETS = (180, 80, 255)

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("MONĒTU MEDNIEKS 2.0")

pulkstenis = pygame.time.Clock()

fonts = pygame.font.SysFont("Arial", 25, bold=True)
lielais_fonts = pygame.font.SysFont("Arial", 50, bold=True)

# --- 2. SPĒLES MAINĪGIE ---
speletajs = pygame.Rect(380, 280, 40, 40)

moneta = pygame.Rect(
    random.randint(30, 750),
    random.randint(80, 550),
    25, 25
)

dimants = pygame.Rect(
    random.randint(30, 750),
    random.randint(80, 550),
    25, 25
)

ienaidnieki = [
    pygame.Rect(100, 100, 35, 35),
    pygame.Rect(650, 400, 35, 35)
]

punkti = 0
dzivibas = 3
atrums = 5
ienaidnieka_atrums = 2

dimanta_laiks = 0
speles_beigas = False
uzvara = False

# --- 3. FUNKCIJAS ---

def jauna_moneta():
    moneta.x = random.randint(20, PLATUMS - 40)
    moneta.y = random.randint(70, AUGSTUMS - 40)

def jauns_dimants():
    dimants.x = random.randint(20, PLATUMS - 40)
    dimants.y = random.randint(70, AUGSTUMS - 40)

def rakstit(teksts, x, y, krasa=BALTS):
    attels = fonts.render(teksts, True, krasa)
    ekrans.blit(attels, (x, y))

def restartet():
    global punkti, dzivibas, atrums
    global ienaidnieka_atrums, speles_beigas, uzvara

    speletajs.x = 380
    speletajs.y = 280

    punkti = 0
    dzivibas = 3
    atrums = 5
    ienaidnieka_atrums = 2

    ienaidnieki.clear()
    ienaidnieki.extend([
        pygame.Rect(100, 100, 35, 35),
        pygame.Rect(650, 400, 35, 35)
    ])

    jauna_moneta()
    jauns_dimants()

    speles_beigas = False
    uzvara = False

# --- 4. GALVENAIS CIKLS ---

darbojas = True

while darbojas:

    pulkstenis.tick(60)

    for notikums in pygame.event.get():

        if notikums.type == pygame.QUIT:
            darbojas = False

        if notikums.type == pygame.KEYDOWN:
            if notikums.key == pygame.K_r and speles_beigas:
                restartet()

    if not speles_beigas:

        # --- SPĒLĒTĀJA KUSTĪBA ---

        taustini = pygame.key.get_pressed()

        if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
            speletajs.x -= atrums

        if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
            speletajs.x += atrums

        if taustini[pygame.K_UP] or taustini[pygame.K_w]:
            speletajs.y -= atrums

        if taustini[pygame.K_DOWN] or taustini[pygame.K_s]:
            speletajs.y += atrums

        # Robežas
        speletajs.clamp_ip(ekrans.get_rect())

        # --- MONĒTU VĀKŠANA ---

        if speletajs.colliderect(moneta):
            punkti += 1
            jauna_moneta()

        # --- DIMANTA VĀKŠANA ---

        dimanta_laiks += 1

        if dimanta_laiks > 600:
            jauns_dimants()
            dimanta_laiks = 0

        if speletajs.colliderect(dimants):
            punkti += 5
            jauns_dimants()
            dimanta_laiks = 0

        # --- IENAIDNIEKU KUSTĪBA ---

        for ienaidnieks in ienaidnieki:

            dx = speletajs.centerx - ienaidnieks.centerx
            dy = speletajs.centery - ienaidnieks.centery

            distance = math.sqrt(dx ** 2 + dy ** 2)

            if distance > 0:
                ienaidnieks.x += int(
                    dx / distance * ienaidnieka_atrums
                )
                ienaidnieks.y += int(
                    dy / distance * ienaidnieka_atrums
                )

            # Sadursme ar ienaidnieku
            if speletajs.colliderect(ienaidnieks):
                dzivibas -= 1

                speletajs.x = 380
                speletajs.y = 280

                ienaidnieks.x = random.randint(50, 700)
                ienaidnieks.y = random.randint(80, 500)

                if dzivibas <= 0:
                    speles_beigas = True

        # --- GRŪTĪBAS PALIELINĀŠANA ---

        atrums = 5 + punkti // 10

        ienaidnieka_atrums = 2 + punkti // 10

        if punkti >= 30:
            uzvara = True
            speles_beigas = True

        # --- PAPILDU IENAIDNIEKI ---

        if punkti >= 10 and len(ienaidnieki) == 2:
            ienaidnieki.append(
                pygame.Rect(400, 100, 35, 35)
            )

        if punkti >= 20 and len(ienaidnieki) == 3:
            ienaidnieki.append(
                pygame.Rect(200, 450, 35, 35)
            )

    # --- 5. ZĪMĒŠANA ---

    ekrans.fill(FONS)

    # Dekoratīvas līnijas fonā
    for x in range(0, PLATUMS, 50):
        pygame.draw.line(
            ekrans, (30, 38, 55),
            (x, 0), (x, AUGSTUMS)
        )

    # Monēta
    pygame.draw.ellipse(
        ekrans, DZELTENS, moneta
    )

    # Dimants
    pygame.draw.polygon(
        ekrans, VIOLETS,
        [
            (dimants.centerx, dimants.top),
            (dimants.right, dimants.centery),
            (dimants.centerx, dimants.bottom),
            (dimants.left, dimants.centery)
        ]
    )

    # Spēlētājs
    pygame.draw.rect(
        ekrans, ZALS, speletajs, border_radius=10
    )

    # Spēlētāja acis
    pygame.draw.circle(
        ekrans, BALTS,
        (speletajs.centerx - 8, speletajs.centery - 5), 4
    )
    pygame.draw.circle(
        ekrans, BALTS,
        (speletajs.centerx + 8, speletajs.centery - 5), 4
    )

    # Ienaidnieki
    for ienaidnieks in ienaidnieki:
        pygame.draw.rect(
            ekrans, SARKANS,
            ienaidnieks, border_radius=8
        )

    # Informācija
    rakstit(f"Punkti: {punkti}", 15, 15)
    rakstit(f"Dzīvības: {dzivibas}", 180, 15, SARKANS)
    rakstit(f"Ienaidnieki: {len(ienaidnieki)}", 370, 15)

    rakstit("WASD / BULTINAS - KUSTIBA", 15, 565, ZILS)

    # --- 6. SPĒLES BEIGAS ---

    if speles_beigas:

        pygame.draw.rect(
            ekrans, (10, 15, 30),
            (150, 180, 500, 230),
            border_radius=20
        )

        if uzvara:
            teksts = lielais_fonts.render(
                "TU UZVARĒJI!", True, DZELTENS
            )
        else:
            teksts = lielais_fonts.render(
                "SPĒLE BEIDZĀS!", True, SARKANS
            )

        ekrans.blit(
            teksts,
            (PLATUMS // 2 - teksts.get_width() // 2, 220)
        )

        rakstit(f"Tavi punkti: {punkti}", 315, 290)
        rakstit("Nospied R, lai spēlētu vēlreiz", 215, 340, ZILS)

    pygame.display.flip()

pygame.quit()
