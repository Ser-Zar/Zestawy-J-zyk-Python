import random
import sys
import pygame

# --- KONFIGURACJA ---
SZEROKOSC = 600
WYSOKOSC = 700
FPS = 60
PROMIEN_PLATKA = 15
PREDKOSC_SPADANIA = 3
CZESTOTLIWOSC_POJAWIANIA = 900  # w milisekundach

# Ustaw na True dla wariantu z rosnącymi zaspami, False dla natychmiastowej przegranej w przypadku spadnięcia płatka na dół ekranu
TRYB_ZASPY = True
SZEROKOSC_KOLUMNY = 30


# Podejście obiektowe z użyciem pygame.sprite.Sprite
class PlatekSniegu(pygame.sprite.Sprite):

  def __init__(self, x, y, promien, predkosc):
    super().__init__()
    self.promien = promien
    self.predkosc = predkosc

    # Tworzenie przezroczystej powierzchni dla duszka (Sprite) i rysowanie koła
    self.image = pygame.Surface((promien * 2, promien * 2), pygame.SRCALPHA)
    pygame.draw.circle(
        self.image, (224, 242, 254), (promien, promien), promien
    )  # wypełnienie
    pygame.draw.circle(
        self.image, (56, 189, 248), (promien, promien), promien, 2
    )  # obrys

    self.rect = self.image.get_rect(center=(x, y))

  def update(self):
    # Ruch jednostajny w dół
    self.rect.y += self.predkosc


def main():
  pygame.init()
  ekran = pygame.display.set_mode((SZEROKOSC, WYSOKOSC))
  pygame.display.set_caption("Zadanie 9.1 - Padający śnieg (Pygame)")
  zegar = pygame.time.Clock()

  # Czcionki (pygame.font)
  czcionka_wynik = pygame.font.SysFont("arial", 22, bold=True)
  czcionka_koniec = pygame.font.SysFont("arial", 36, bold=True)
  czcionka_info = pygame.font.SysFont("arial", 18)

  # Własne zdarzenie (timer) do generowania płatków
  NOWY_PLATEK_EVENT = pygame.USEREVENT + 1
  pygame.time.set_timer(NOWY_PLATEK_EVENT, CZESTOTLIWOSC_POJAWIANIA)

  # Grupa duszków (pygame.sprite.Group)
  platki = pygame.sprite.Group()

  # Zmienne stanu gry
  wynik = 0
  gra_aktywna = True
  liczba_kolumn = SZEROKOSC // SZEROKOSC_KOLUMNY
  wysokosci_zasp = [0] * liczba_kolumn

  while True:
    # 1. OBSŁUGA ZDARZEŃ (pygame.event, pygame.mouse)
    for event in pygame.event.get():
      if event.type == pygame.QUIT:
        pygame.quit()
        sys.exit()

      # Generowanie nowego płatka przy górnej krawędzi
      if event.type == NOWY_PLATEK_EVENT and gra_aktywna:
        x = random.randint(PROMIEN_PLATKA, SZEROKOSC - PROMIEN_PLATKA)
        nowy = PlatekSniegu(x, -PROMIEN_PLATKA, PROMIEN_PLATKA, PREDKOSC_SPADANIA)
        platki.add(nowy)

      # Kliknięcie lewym przyciskiem myszy
      if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        if not gra_aktywna:
          # Restart gry po przegranej
          platki.empty()
          wysokosci_zasp = [0] * liczba_kolumn
          wynik = 0
          gra_aktywna = True
        else:
          pozycja_myszy = event.pos
          # Sprawdzamy od najnowszego płatka (na wierzchu)
          for platek in reversed(platki.sprites()):
            # Sprawdzamy kolizję punktu (myszy) z prostokątem płatka
            if platek.rect.collidepoint(pozycja_myszy):
              platek.kill()  # usuwa płatek z grupy
              wynik += 1
              break

    # 2. LOGIKA GRY
    if gra_aktywna:
      platki.update()

      for platek in list(platki):
        kolumna = min(
            liczba_kolumn - 1, max(0, platek.rect.centerx // SZEROKOSC_KOLUMNY)
        )
        poziom_podloza = (
            WYSOKOSC - wysokosci_zasp[kolumna] if TRYB_ZASPY else WYSOKOSC
        )

        # Sprawdzenie czy płatek dotarł do dołu lub do zaspy
        if platek.rect.bottom >= poziom_podloza:
          if not TRYB_ZASPY:
            gra_aktywna = False
          else:
            platek.kill()
            wysokosci_zasp[kolumna] += PROMIEN_PLATKA * 2
            # Warunek przegranej: zaspa urosła do samej góry
            if wysokosci_zasp[kolumna] >= WYSOKOSC:
              gra_aktywna = False

    # 3. RYSOWANIE (pygame.draw)
    ekran.fill((15, 23, 42))  # ciemnoniebieskie tło

    # Rysowanie zasp śnieżnych
    if TRYB_ZASPY:
      for i, wysokosc in enumerate(wysokosci_zasp):
        if wysokosc > 0:
          prostokat_zaspy = pygame.Rect(
              i * SZEROKOSC_KOLUMNY,
              WYSOKOSC - wysokosc,
              SZEROKOSC_KOLUMNY,
              wysokosc,
          )
          pygame.draw.rect(ekran, (255, 255, 255), prostokat_zaspy)
          pygame.draw.rect(ekran, (203, 213, 225), prostokat_zaspy, 1)

    # Rysowanie wszystkich płatków z grupy Sprite
    platki.draw(ekran)

    # Wyświetlanie wyniku
    tekst_wyniku = czcionka_wynik.render(
        f"Stopione płatki: {wynik}", True, (255, 255, 255)
    )
    ekran.blit(tekst_wyniku, (15, 15))

    # Ekran końca gry
    if not gra_aktywna:
      ramka = pygame.Rect(50, WYSOKOSC // 2 - 80, SZEROKOSC - 100, 160)
      pygame.draw.rect(ekran, (30, 41, 59), ramka)
      pygame.draw.rect(ekran, (239, 68, 68), ramka, 3)

      napis_koniec = czcionka_koniec.render("KONIEC GRY!", True, (239, 68, 68))
      napis_info = czcionka_info.render(
          f"Wynik: {wynik} | Kliknij myszą, aby zagrać ponownie",
          True,
          (255, 255, 255),
      )

      ekran.blit(
          napis_koniec,
          napis_koniec.get_rect(center=(SZEROKOSC // 2, WYSOKOSC // 2 - 25)),
      )
      ekran.blit(
          napis_info,
          napis_info.get_rect(center=(SZEROKOSC // 2, WYSOKOSC // 2 + 25)),
      )

    pygame.display.flip()
    zegar.tick(FPS)


if __name__ == "__main__":
  main()