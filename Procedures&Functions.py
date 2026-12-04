# Programmieraufgaben 

# Procedure01: 

# Schreiben Sie das Programm „Procedure1“. Das Programm soll den String „Hallo Welt!“ durch Aufruf einer Procedure „Ausgabe“ ausgeben. 
from tokenize import Double


def Procedure01():
    print("Hallo World")
 
Procedure01()

# Procedure02: 

# Schreiben Sie das Programm „Print“. Das Programm soll die Ganzzahlen 1, 2, 3 und 4 nacheinander durch Aufruf der Procedure „Ausgabe“ ausgeben. 
def Print():
    print(1,2,3,4)

Print()
 

# Procedure/Function03 

# Entwickeln Sie prozedural einen Taschenrechner. Er soll die Grundrechenarten „+“, „-“, „*“ und „/“ ausführen können. 

# Grundrechenarten als Funktionen
def Addieren(a, b):
    return a + b

def Subtraktion(a, b):
    return a - b

def Multiplikation(a, b):
    return a * b

def Division(a, b):
    # Division durch 0 abfangen
    if b == 0:
        print("Fehler")
        return
    return a / b

# Eingaben als Kommazahlen einlesen
zahl1 = float(input("Geben Sie eine Zahl an: "))
Operator = input("Geben Sie den Rechenoperator an (+ - / *): ")[0]  # nur das erste Zeichen
zahl2 = float(input("Geben Sie eine Zahl an: "))

# Passende Funktion wählen
if Operator == "+":
    Ergebnis = Addieren(zahl1, zahl2)
elif Operator == "-":
    Ergebnis = Subtraktion(zahl1, zahl2)
elif Operator == "*":
    Ergebnis = Multiplikation(zahl1, zahl2)
elif Operator == "/":
    Ergebnis = Division(zahl1, zahl2)
else:
    Ergebnis = "Unbekannter Operator"

print(Ergebnis)
# Procedure/Function04 

# Entwickeln Sie ein Programm, das ein Bankkonto simuliert. Dem Benutzer soll folgendes Menü vorgegeben werden: 

# Geld einzahlen 

# Geld abheben 

# Kontostand abfragen 

# Beenden des Programms 

# Beim Abheben muss geprüft werden, ob das Konto genügend Deckung aufweist. Der Kontoauszug soll folgende Kommentare abgeben: 

 

# Weniger als 100 €: „Sie tun mir leid!“ 

# 100 € bis 999 €: „Gehaltserhöhung nötig, oder?“ 

# 1.000 € bis 10.000 €: „Bank überfallen?“ 

# Über 10.000 €: „Eigene Bank gegründet?“ 

# Entwickeln Sie das Programm prozedural oder funktional. 
# Procedure/Function04
simulation = True  # solange True, läuft das Programm
bankkontoStand = float( input ("Geben Sie an, wie viel Geld im Konsto stand sein soll "))  # float, damit auch Cent-Beträge gehen
# nötige Methoden erstellen. Sie machen die Rechnungen und zeigen anschließend den Kontostand
def GeldAbheben():
   global bankkontoStand  # sonst legt Python eine lokale Variable an
   betrag = float (input ("Wie viel Geld möchten Sie abheben"))
   # erst prüfen ob genug drauf ist, sonst gleich raus
   if betrag > bankkontoStand:
      print ("Nicht genug Deckung!")
      return
   bankkontoStand -= betrag
   print (f"Ihr neuer Bankkonto stand beträgt {bankkontoStand} ")
   LustigeKommentare()

def GeldEinzahlen():
   global bankkontoStand
   betrag = float (input ("Wie viel Geld möchten Sie einzahlen"))
   bankkontoStand += betrag  # war vorher -=, Einzahlen muss ja addieren
   print (f"Ihr neuer Bankkonto stand beträgt {bankkontoStand} ")
   LustigeKommentare()

def KontoStandAbfragen():
    print(bankkontoStand)  # nur lesen, deshalb kein global nötig
    LustigeKommentare()

def LustigeKommentare():
    # von unten nach oben prüfen, so fallen keine Grenzwerte (100, 1000) durch
    if bankkontoStand < 100: print ("Sie tun mir leid!")
    elif bankkontoStand < 1000: print ("Gehaltserhöhung nötig, oder?")
    elif bankkontoStand <= 10000: print ("Bank überfallen?")
    else: print ("Eigene Bank gegründet?")

def SimulationAus():
    global simulation
    schalter = int (input ("\n \n(1) Weitere Aktionen \n(2) Programm schließen"))
    if schalter == 2:
        simulation =False  # beendet die while-Schleife unten

while simulation: # mit while schleife Programm offen halten
    print("Wählen Sie bitte die Nummer der gewünschten Aktion")
    option = int (input ("(1)Geld Abheben \n(2)Geld einzahlen \n(3) Kontostand abfragen \n(4) Beenden "))
    # je nach Eingabe Methode aufrufen
    if option ==1:
        GeldAbheben()
        SimulationAus()

    elif option ==2:
        GeldEinzahlen()  # Klammern waren vergessen, sonst wird nichts aufgerufen
        SimulationAus()
    elif option ==3:
        KontoStandAbfragen()
        SimulationAus()
    elif option ==4:
        simulation = False  # direkt beenden, ohne Nachfrage
    else:
        print("ungültige Angabe. Versuch es nochmal")

 

# BubbleSort: 

# „Der Bubble-Sort-Algorithmus vergleicht benachbarte Elemente in der Liste und tauscht sie, wenn sie in der falschen Reihenfolge sind. Dieser Prozess wird wiederholt, bis die gesamte Liste sortiert ist.“ 

 

# Procedure/Function05

# Schreibe ein Programm, das überprüft, ob eine gegebene Zeichenkette ein Palindrom ist. Verwende eine Procedure oder Function, um die Palindrom-Überprüfung durchzuführen 

 

# Beispiel für ein Palindrom: 

# „Otto“ 

# „Anna“ 

# „Dreh mal am Herd“ 

    

 

# Procedure/Function09 

# Entwickeln Sie ein Programm, das die Verwaltung von Büchern in einer Bibliothek verdeutlicht. Der Benutzer sollte Bücher hinzufügen, entfernen und anzeigen können. 

# Verwenden sie dabei ein „Switch-Case“ 

# Bestimmen sie wie groß die Kapazität an Büchern sein soll, die sie maximal hinzufügen können. Schauen sie sich dazu das Thema Konstante (const) in Pascal an! 

 