import random
import tkinter as tk


class GraPapierKamienNozyce:

  def __init__(self, root):
    self.root = root
    self.root.title("Zadanie 10.2 - Papier, Kamień, Nożyce")
    self.root.geometry("420x300")
    self.root.resizable(False, False)
    self.root.configure(bg="#f1f5f9")

    self.opcje = {"P": "Papier", "K": "Kamień", "N": "Nożyce"}
    self.punkty_gracza = 0
    self.punkty_komputera = 0

    # --- NAGŁÓWEK (Tkinter Label) ---
    self.etykieta_tytul = tk.Label(
        root,
        text="Wybierz swój ruch:",
        font=("Arial", 14, "bold"),
        bg="#f1f5f9",
        fg="#0f172a",
    )
    self.etykieta_tytul.pack(pady=(15, 10))

    # --- RAMKA NA PRZYCISKI (Tkinter Frame + menedżer geometrii grid) ---
    self.ramka_przyciskow = tk.Frame(root, bg="#f1f5f9")
    self.ramka_przyciskow.pack(pady=5)

    # Trzy przyciski dla wyborów P, K, N (Tkinter Button)
    self.btn_papier = tk.Button(
        self.ramka_przyciskow,
        text="Papier (P)",
        width=12,
        height=2,
        font=("Arial", 11, "bold"),
        bg="#e2e8f0",
        command=lambda: self.zagraj("P"),
    )
    self.btn_papier.grid(row=0, column=0, padx=6)

    self.btn_kamien = tk.Button(
        self.ramka_przyciskow,
        text="Kamień (K)",
        width=12,
        height=2,
        font=("Arial", 11, "bold"),
        bg="#e2e8f0",
        command=lambda: self.zagraj("K"),
    )
    self.btn_kamien.grid(row=0, column=1, padx=6)

    self.btn_nozyce = tk.Button(
        self.ramka_przyciskow,
        text="Nożyce (N)",
        width=12,
        height=2,
        font=("Arial", 11, "bold"),
        bg="#e2e8f0",
        command=lambda: self.zagraj("N"),
    )
    self.btn_nozyce.grid(row=0, column=2, padx=6)

    # --- ETYKIETA Z PRZEBIEGIEM I WYNIKIEM RUNDY (Tkinter Label) ---
    self.etykieta_wynik = tk.Label(
        root,
        text="Twój wybór: -\nWybór komputera: -\n\nKliknij przycisk, aby rozpocząć!",
        font=("Arial", 12),
        bg="#ffffff",
        fg="#1e293b",
        width=38,
        height=5,
        relief="solid",
        bd=1,
    )
    self.etykieta_wynik.pack(pady=15)

    # --- LICZNIK PUNKTÓW ---
    self.etykieta_punkty = tk.Label(
        root,
        text="Gracz: 0  |  Komputer: 0",
        font=("Arial", 11, "bold"),
        bg="#f1f5f9",
        fg="#475569",
    )
    self.etykieta_punkty.pack()

  def zagraj(self, wybor_gracza):
    wybor_komputera = random.choice(["P", "K", "N"])

    # Logika wygranej
    if wybor_gracza == wybor_komputera:
      rezultat = "REMIS!"
      kolor_tekstu = "#d97706"  # pomarańczowy
    elif (
        (wybor_gracza == "P" and wybor_komputera == "K")
        or (wybor_gracza == "K" and wybor_komputera == "N")
        or (wybor_gracza == "N" and wybor_komputera == "P")
    ):
      rezultat = "WYGRAŁEŚ!"
      kolor_tekstu = "#16a34a"  # zielony
      self.punkty_gracza += 1
    else:
      rezultat = "PRZEGRAŁEŚ!"
      kolor_tekstu = "#dc2626"  # czerwony
      self.punkty_komputera += 1

    # Aktualizacja etykiety z wyborem człowieka, komputera i wynikiem gry
    tekst_rundy = (
        f"Twój wybór: {self.opcje[wybor_gracza]} ({wybor_gracza})\n"
        f"Wybór komputera: {self.opcje[wybor_komputera]} ({wybor_komputera})\n\n"
        f"Wynik: {rezultat}"
    )
    self.etykieta_wynik.config(text=tekst_rundy, fg=kolor_tekstu)
    self.etykieta_punkty.config(
        text=f"Gracz: {self.punkty_gracza}  |  Komputer: {self.punkty_komputera}"
    )


if __name__ == "__main__":
  okno = tk.Tk()
  aplikacja = GraPapierKamienNozyce(okno)
  okno.mainloop()