# Programmieraufgaben 

 

# Procedure01: 

# Schreiben Sie das Programm „Procedure1“. Das Programm soll den String „Hallo Welt!“ durch Aufruf einer Procedure „Ausgabe“ ausgeben. 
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

 

 

# Procedure/Function05 

# Schreiben Sie eine Software „Temperatur“, mit der Sie beliebige Temperaturen der Skalen C°, K oder F° in eine andere frei wählbare Temperatur einer jeweils anderen Skala umrechnen können. Das Ergebnis der Umrechnung soll ausgegeben werden. Die Umrechnungsart soll über ein Menü auswählbar sein. Die Umrechnung der Werte soll beliebig oft erfolgen, so lange bis der Benutzer den Buchstaben ‚E‘ (eine Menüoption) eingibt. Zur Berechnung soll je nach Berechnungswunsch eine von sechs Proceduren oder Fuctions aufgerufen werden. Die Bezeichner der Procedures oder Functions sollen sein: 

# CnachF() 

# CnachK() 

# FnachC() 

# FnachK() 

# KnachC() 

# KnachF() 

# Die jeweilige Methode erhält bei ihrem Aufruf eine Variable vom Datentyp double und gibt nach Beendigung der Berechnung einen Wert vom Datentyp double zurück. Das Ergebnis soll in einer Variablen mit der Bezeichnung „Ergebnis“ gespeichert werden und am Ende durch den Aufruf der Methode writeln() ausgegeben werden. 

# CnachF: F = ((C * 9) / 5) + 32 

# CnachK: K = C + 273,15 

# FnachC: C = ((F - 32) * 5) / 9 

# FnachK: K = ((F - 32) * 5) / 9 + 273,15 

# KnachC: C = K - 273,15 

# KnachF: F = ((K - 273,15) * 9 / 5) + 32 

 

# Procedure/Function06 

# Schreiben Sie ein Pascal-Programm, das das Quadrat (hoch 2) und den Kubikwert  
# (hoch 3) einer gegebenen Zahl berechnet. Verwenden sie zwei Procedures oder Functions, um diese Berechnungen durchzuführen. 

 

 

# Procedure/Function07 

# Schreibe ein Pascal-Programm, das eine zufällige Liste von Ganzzahlen erstellt und sie in aufsteigender Reihenfolge sortiert. Verwende eine Prozedur oder Funktion, um die Sortierung durchzuführen. 

# Tipp: Schauen sie sich die Bubble-Sort Methode an und versuchen dies in Ihrem Programm umzusetzen: 

 

# BubbleSort: 

# „Der Bubble-Sort-Algorithmus vergleicht benachbarte Elemente in der Liste und tauscht sie, wenn sie in der falschen Reihenfolge sind. Dieser Prozess wird wiederholt, bis die gesamte Liste sortiert ist.“ 

 

# Procedure/Function08 

# Schreibe ein Pascal-Programm, das überprüft, ob eine gegebene Zeichenkette ein Palindrom ist. Verwende eine Procedure oder Function, um die Palindrom-Überprüfung durchzuführen 

 

# Beispiel für ein Palindrom: 

# „Otto“ 

# „Anna“ 

# „Dreh mal am Herd“ 

 

# Procedure/Function09 

# Entwickeln Sie ein Programm, das die Verwaltung von Büchern in einer Bibliothek verdeutlicht. Der Benutzer sollte Bücher hinzufügen, entfernen und anzeigen können. 

# Verwenden sie dabei ein „Switch-Case“ 

# Bestimmen sie wie groß die Kapazität an Büchern sein soll, die sie maximal hinzufügen können. Schauen sie sich dazu das Thema Konstante (const) in Pascal an! 

 