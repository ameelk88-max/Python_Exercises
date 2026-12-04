# Aufgabe 1: Bankkonto (mittel)

# Schreibe eine Klasse Konto mit:

# Instanzvariablen inhaber und kontostand (Startwert 0)
# Klassenvariable anzahl_konten, die bei jedem neuen Konto um 1 steigt
# Methoden einzahlen(betrag) und abheben(betrag); abheben soll nichts tun und eine Meldung ausgeben, wenn nicht genug Geld da ist
# Methode info(), die Inhaber und Kontostand ausgibt
# Eine @classmethod aus_text(text), die ein Konto aus "Anna,100" erzeugt (Inhaber, Startguthaben)

import decimal
from mimetypes import init
from multiprocessing.pool import INIT

# Aufgabe 1: Bankkonto (mittel)

# Schreibe eine Klasse Konto mit:

# Instanzvariablen inhaber und kontostand (Startwert 0)
# Klassenvariable anzahl_konten, die bei jedem neuen Konto um 1 steigt
# Methoden einzahlen(betrag) und abheben(betrag); abheben soll nichts tun und eine Meldung ausgeben, wenn nicht genug Geld da ist
# Methode info(), die Inhaber und Kontostand ausgibt
# Eine @classmethod aus_text(text), die ein Konto aus "Anna,100" erzeugt (Inhaber, Startguthaben)

from mimetypes import init
from multiprocessing.pool import INIT


class Konto:
    anzahlKonten = (
        0  # Beim Erzeugen von Objekten um 1 erhöhen. Gehört der Klasse selbst
    )

    def __init__(self, inhaber, kontostand):  # Konstruktor
        self.inhaber = inhaber
        self.kontostand = kontostand
        self.anzahlKonten += 1

    def Einzahlen(self, betrag):  # Kontostand steigt um den Wert des Betrags
        self.kontostand += betrag

    def Abheben(
        self, betrag
    ):  # Prüft ob es genug Geld auf dem Konto gibt, dann Geld abheben
        if self.kontostand < betrag:
            print("Nicht genung Geld")
        else:
            self.kontostand -= betrag

    def Info(self):
        print(
            f"Der Inhaber ist {self.inhaber} und sein Kontostand beträgt: {self.kontostand}"
        )

    @classmethod  # Methode gehört zu der Klasse
    def aus_text(cls, nameAndGehalt):  # Methode def
        a, b = nameAndGehalt.split(",")  # Speichere Gehalt und name in a und b
        return cls(
            a, decimal.Decimal(b)
        )  # erzeuge objekt. Notiz cls steht für Konto also die Klasse


laura = Konto.aus_text("Laura, 2500")
print(laura.kontostand)
newKonto = Konto("Amil", 5000)
newKonto.Info()
newKonto.Abheben(50044)
print(newKonto.kontostand)


#  Aufgabe 2: Tiere mit Vererbung (mittel bis schwer)

# Elternklasse Tier mit name, alter und der Methode laut(), die "..." ausgibt
# Klassenvariable anzahl, die mitzählt, wie viele Tiere insgesamt erzeugt wurden (auch Unterklassen!)
# Unterklassen Hund und Katze, die laut() überschreiben
# Hund bekommt zusätzlich die Instanzvariable rasse und nutzt dafür super().__init__(...)
# Katze bekommt zusätzlich lebensfreude (Zahl 1 bis 10) und eine Methode streicheln(), die lebensfreude um 1 erhöht (maximal 10)
# Eine @classmethod zeige_anzahl() in Tier


class Tier:
    anzahl = 0

    def __init__(self, name, alter):
        self.name = name
        self.alter = alter
        Tier.anzahl += 1

    def laut(self):
        print("...")

    @classmethod
    def zeige_anzahl(cls):  # cls fehlte: Klassenmethoden brauchen cls als ersten Parameter
        print(Tier.anzahl)

class Hund(Tier):
    def __init__(self, name, alter, rasse):
        super().__init__(name, alter)  # Werte aus dem Konstruktor des Vererbers bekommen
        self.rasse = rasse

    def laut(self):
        print("hao hao!")

    # pass gelöscht, wird nicht gebraucht

class Katze(Tier):
    def __init__(self, name, alter, lebensfreude):
        super().__init__(name, alter)  # Werte aus dem Konstruktor des Vererbers bekommen
        self.lebensfreude = lebensfreude

    def laut(self):
        print("Meo Meo!")

    def streicheln(self):
        if self.lebensfreude < 10:  # nur erhöhen, solange unter 10
            self.lebensfreude += 1

lulu = Katze("Lulu",2,5)
print (lulu.alter)
lulu.laut()