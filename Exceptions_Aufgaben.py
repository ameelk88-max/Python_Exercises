# 1. Zahleneingabe absichern
# Frage den Nutzer nach einer Zahl. Fange den ValueError ab, falls er Text eingibt, und frage so lange erneut, bis eine gültige Zahl kommt.

from matplotlib.pylab import eigh


while True:  # immer true. Wiederhole die Schleife immer
    try:  # wenn eingegeben Zahl ist ungültuig gib Fehler
        Zahl = float(input("Geben Sie eine Zahl ein "))
        isCorrect = True
        break  # Verlasse die Schleife
    except ValueError:
        print("ungültige Eingabe")

# 2. Sichere Division
# Schreibe eine Funktion teilen(a, b). Fange ZeroDivisionError ab und gib eine verständliche Meldung aus. Fange zusätzlich TypeError ab, falls
# jemand Text übergibt.


def Division(a, b):
    try:
        return float(a) / float(b)
    except ZeroDivisionError:
        print("Fehler: Division durch 0 ist unzulässig")
    except ValueError:
        print("Error: a und b müssen Zahlen sein")


# 3. Datei lesen
# Versuche, eine Datei zu öffnen und ihren Inhalt auszugeben. Fange FileNotFoundError ab. Nutze finally oder with, damit die Datei sicher geschlossen wird.

try:
    datei = open("Text.txt", "r")
    print(datei.read())
except FileNotFoundError:
    print(
        "Datei wurde nicht gefunden. Überprüfen Sie den Namen bitte und versuchen Sie es erneut"
    )
finally:  # Wichtig datei nachher schließen wegen Performance
    if datei:
        datei.close()

# 4. Eigene Exception
# Schreibe eine Klasse AlterFehler(Exception). Eine Funktion pruefe_alter(alter) soll diese Exception auslösen (raise), wenn das Alter kleiner als 0 oder
#  größer als 120 ist. Fange sie außerhalb der Funktion mit try/except ab.


class AlterFehler(
    Exception
):  # Von Exception erben um eigene Exception daraus zu erstellen
    pass  # brauche keine weiter Features die Exception nicht hat


def PrüfeAlter(alter):
    if alter < 0 or alter > 120:
        raise AlterFehler("Ungültiges Alter")


try:
    alter = int(input("Wie Alt bist du? "))
    PrüfeAlter(alter)
except AlterFehler:
    print("Das Alter ist ungültig.")

# 5. Liste und Index
# Erstelle eine Liste mit 5 Zahlen. Frage den Nutzer nach einem Index und gib das Element an dieser Stelle aus. Fange den IndexError ab (Index zu groß) und
# den ValueError (Eingabe ist keine Zahl). Gib bei jedem Fehler eine eigene Meldung aus

liste = ["item1", "item2", "item3", "item4", "item5"]

try:

    index = int(input("Geben Sie Index des gewünschten Item zum anzeigen"))
    print(liste[index])
except IndexError:
    print("Error: Index out of Range")
except ValueError:
    print("Error: Index must be a number between 0 and 4")

# 6. Eigene Exception mit Passwort
# Schreibe eine Klasse PasswortFehler(Exception). Eine Funktion pruefe_passwort(passwort) soll diese Exception auslösen, wenn das Passwort kürzer als 8
#  Zeichen ist. Frage das Passwort mit input() ab und fange den Fehler außerhalb der Funktion mit try/except ... as fehler ab. Gib bei Erfolg "Passwort ok" aus.


class PasswortFehler(Exception):
    pass


def prüfePassword(password):
    if len(password) < 8:
        raise PasswortFehler(f"Ungültiges Passwort {password}")
        print("Passwort muss mindestesnts aus 8 Ziffern bestehen")


try:
    eingabea = input("Geben Sie Passwort bitte ein")
    prüfePassword(eingabea)
except PasswortFehler:
    pass
else:
    print("Passwort ok")