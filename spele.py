import math
import random
import pygame

pygame.init()

PLATUMS, AUGSTUMS = 800, 600
FONS = (20, 25, 40)
PANELIS = (14, 18, 30)
ZALS = (50, 220, 120)
DZELTENS = (255, 215, 0)
SARKANS = (240, 60, 60)
ZILS = (50, 180, 255)
BALTS = (255, 255, 255)
KASTE = (38, 50, 78)

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("HYPERMATH")
pulkstenis = pygame.time.Clock()

fonts = pygame.font.SysFont("Arial", 22, bold=True)
mazais = pygame.font.SysFont("Arial", 19, bold=True)
lielais = pygame.font.SysFont("Arial", 40, bold=True)
virsraksta_fonts = pygame.font.SysFont("Arial", 54, bold=True)

SPELES_ILGUMS = 60.0
IZGAISMOSANAS_ILGUMS = 0.25
ATB_W, ATB_H = 140, 65

speletajs = pygame.Rect(380, 300, 40, 40)
punkti = 0
rekords = 0
dzivibas = 3
atlikusais_laiks = SPELES_ILGUMS
sakuma_ekrans = True
speles_beigas = False
piemers = ""
izteiksme = ""
pareiza = 0
kastes = []
kludas = []
izgaismota_kaste = None
izgaismojuma_laiks = 0.0
izgaismojuma_krasa = ZALS


def jauns_piemers():
    global piemers, izteiksme, pareiza, kastes

    veids = random.choice(["reiz", "dal", "kap", "sakne"])

    if veids == "reiz":
        a, b = random.randint(2, 10), random.randint(2, 10)
        izteiksme = f"{a} × {b}"
        pareiza = a * b
    elif veids == "dal":
        dal, rez = random.randint(2, 10), random.randint(2, 10)
        izteiksme = f"{dal * rez} ÷ {dal}"
        pareiza = rez
    elif veids == "kap":
        baze = random.randint(2, 12)
        izteiksme = f"{baze}²"
        pareiza = baze ** 2
    else:
        sakne = random.randint(2, 12)
        izteiksme = f"√{sakne ** 2}"
        pareiza = sakne

    piemers = f"{izteiksme} = ?"
    nepareizas = set()
    while len(nepareizas) < 3:
        kand = pareiza + random.choice([-5, -3, -2, -1, 1, 2, 3, 5, 10])
        if kand > 0 and kand != pareiza:
            nepareizas.add(kand)

    vertibas = [pareiza] + list(nepareizas)
    random.shuffle(vertibas)
    vietas = [
        pygame.Rect(80, 140, ATB_W, ATB_H),
        pygame.Rect(PLATUMS - 80 - ATB_W, 140, ATB_W, ATB_H),
        pygame.Rect(80, AUGSTUMS - 90 - ATB_H, ATB_W, ATB_H),
        pygame.Rect(PLATUMS - 80 - ATB_W, AUGSTUMS - 90 - ATB_H, ATB_W, ATB_H),
    ]
    random.shuffle(vietas)
    kastes = [{"rect": r, "val": v, "ok": v == pareiza} for r, v in zip(vietas, vertibas)]
    if any(speletajs.colliderect(k["rect"]) for k in kastes):
        speletajs.center = (PLATUMS // 2, AUGSTUMS // 2 + 20)


def uzsakt_izgaismojumu(k, krasa):
    global izgaismota_kaste, izgaismojuma_laiks, izgaismojuma_krasa
    izgaismota_kaste = {"rect": k["rect"].copy(), "val": k["val"]}
    izgaismojuma_laiks = IZGAISMOSANAS_ILGUMS
    izgaismojuma_krasa = krasa


def beigt_speli():
    global speles_beigas, rekords
    speles_beigas = True
    if punkti > rekords:
        rekords = punkti


def kluda(izveleta):
    global dzivibas
    kludas.append(f"{izteiksme} = {pareiza}  (tava atbilde: {izveleta})")
    dzivibas -= 1
    speletajs.center = (PLATUMS // 2, AUGSTUMS // 2 + 20)
    if dzivibas <= 0:
        beigt_speli()
    else:
        jauns_piemers()


def restartet():
    global punkti, dzivibas, atlikusais_laiks, speles_beigas, izgaismota_kaste, izgaismojuma_laiks
    punkti, dzivibas = 0, 3
    atlikusais_laiks = SPELES_ILGUMS
    speles_beigas = False
    izgaismota_kaste = None
    izgaismojuma_laiks = 0.0
    kludas.clear()
    speletajs.center = (PLATUMS // 2, AUGSTUMS // 2 + 20)
    jauns_piemers()


def teksts(txt, x, y, krasa=BALTS, f=fonts):
    ekrans.blit(f.render(txt, True, krasa), (x, y))


jauns_piemers()
darbojas = True

while darbojas:
    dt = pulkstenis.tick(60) / 1000.0

    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False
        if notikums.type == pygame.KEYDOWN:
            if sakuma_ekrans and notikums.key in (pygame.K_RETURN, pygame.K_SPACE):
                sakuma_ekrans = False
                restartet()
            elif notikums.key == pygame.K_r and speles_beigas:
                restartet()

    if izgaismojuma_laiks > 0:
        izgaismojuma_laiks -= dt
        if izgaismojuma_laiks <= 0:
            izgaismojuma_laiks = 0.0
            izgaismota_kaste = None

    if not sakuma_ekrans and not speles_beigas:
        taustini = pygame.key.get_pressed()
        atrums = 5 + punkti // 5
        if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
            speletajs.x -= atrums
        if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
            speletajs.x += atrums
        if taustini[pygame.K_UP] or taustini[pygame.K_w]:
            speletajs.y -= atrums
        if taustini[pygame.K_DOWN] or taustini[pygame.K_s]:
            speletajs.y += atrums

        speletajs.clamp_ip(pygame.Rect(10, 105, PLATUMS - 20, AUGSTUMS - 150))
        atlikusais_laiks -= dt
        if atlikusais_laiks <= 0:
            atlikusais_laiks = 0.0
            beigt_speli()

        if not speles_beigas:
            for k in kastes:
                if speletajs.colliderect(k["rect"]):
                    if k["ok"]:
                        punkti += 1
                        uzsakt_izgaismojumu(k, ZALS)
                        jauns_piemers()
                    else:
                        uzsakt_izgaismojumu(k, SARKANS)
                        kluda(k["val"])
                    break

    ekrans.fill(FONS)

    if sakuma_ekrans:
        pygame.draw.rect(ekrans, PANELIS, (95, 85, 610, 430), border_radius=20)
        pygame.draw.rect(ekrans, ZILS, (95, 85, 610, 430), width=2, border_radius=20)

        nos_surf = virsraksta_fonts.render("HYPERMATH", True, DZELTENS)
        ekrans.blit(nos_surf, (PLATUMS // 2 - nos_surf.get_width() // 2, 112))

        teksts("NOTEIKUMI:", 130, 195, ZALS)
        teksts("• Risini ×, ÷, kvadrātus (²) un saknes (√) 60s laikā.", 130, 235, BALTS, mazais)
        teksts("• Kusties ar WASD vai bultiņām un ej uz pareizo atbildes lauku.", 130, 270, BALTS, mazais)
        teksts("• Mērķis: savāc maksimāli daudz pareizu atbilžu pirms beidzas laiks.", 130, 305, BALTS, mazais)
        teksts("• Tev ir 3 dzīvības; kļūdas risinājumi parādīsies beigu ekrānā.", 130, 340, SARKANS, mazais)

        teksts("Nospied ENTER vai SPACE, lai sāktu!", 195, 430, ZILS)
    else:
        pygame.draw.rect(ekrans, PANELIS, (0, 0, PLATUMS, 100))
        pygame.draw.rect(ekrans, PANELIS, (0, AUGSTUMS - 40, PLATUMS, 40))

        teksts(f"Pareizi: {punkti}", 15, 15, ZALS)
        teksts(f"Rekords: {rekords}", 175, 15, BALTS)
        teksts(f"Dzīvības: {dzivibas}", 345, 15, SARKANS)
        laika_krasa = SARKANS if atlikusais_laiks <= 10 else DZELTENS
        teksts(f"Laiks: {atlikusais_laiks:.1f}s", PLATUMS - 170, 15, laika_krasa)

        p_surf = lielais.render(piemers, True, DZELTENS)
        ekrans.blit(p_surf, (PLATUMS // 2 - p_surf.get_width() // 2, 44))

        for k in kastes:
            pygame.draw.rect(ekrans, KASTE, k["rect"], border_radius=12)
            pygame.draw.rect(ekrans, ZILS, k["rect"], width=3, border_radius=12)
            v_surf = fonts.render(str(k["val"]), True, BALTS)
            ekrans.blit(v_surf, (k["rect"].centerx - v_surf.get_width() // 2, k["rect"].centery - v_surf.get_height() // 2))

        if izgaismota_kaste and izgaismojuma_laiks > 0:
            r = izgaismota_kaste["rect"]
            pygame.draw.rect(ekrans, izgaismojuma_krasa, r, border_radius=12)
            pygame.draw.rect(ekrans, BALTS, r, width=3, border_radius=12)
            v_surf = fonts.render(str(izgaismota_kaste["val"]), True, PANELIS)
            ekrans.blit(v_surf, (r.centerx - v_surf.get_width() // 2, r.centery - v_surf.get_height() // 2))

        pygame.draw.rect(ekrans, ZALS, speletajs, border_radius=10)
        teksts("HYPERMATH — WASD / Bultiņas: savāc maksimāli daudz pareizu atbilžu!", 15, AUGSTUMS - 32, ZILS)

        if speles_beigas:
            pygame.draw.rect(ekrans, PANELIS, (90, 95, 620, 410), border_radius=18)
            pygame.draw.rect(ekrans, ZILS, (90, 95, 620, 410), width=2, border_radius=18)

            v_surf = lielais.render("SPĒLE BEIDZĀS!", True, DZELTENS)
            ekrans.blit(v_surf, (PLATUMS // 2 - v_surf.get_width() // 2, 112))
            teksts(f"Pareizi: {punkti}   |   Rekords: {rekords}", 255, 162, ZALS)

            teksts("Nepareizo atbilžu risinājumi:", 120, 202, SARKANS)
            if not kludas:
                teksts("Nav kļūdu — lielisks darbs!", 120, 236, ZALS, mazais)
            else:
                for idx, rinda in enumerate(kludas[-6:]):
                    teksts(rinda, 120, 234 + idx * 27, BALTS, mazais)

            teksts("Nospied R, lai spēlētu vēlreiz", 230, 455, ZILS)

    pygame.display.flip()

pygame.quit()
