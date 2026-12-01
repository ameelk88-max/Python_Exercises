# #Programmieraufgaben
# #If01: 

# #Schreiben sie ein Programm, welches folgende Aufgabe löst: 
# #Ein Paketdienst berechnet 3,00 Euro Versandkosten bis zu einem Gewicht von 10 Kilo 

# #(inklusive). Darüber sind für jedes Kilo zusätzlich 0,25 Euro zu bezahlen. Schreiben Sie 

# ein Programm, das den Anwender nach dem Gewicht der Sendung fragt und dann die 
# Versandkosten ausgibt.  

# Beispiel: 

# Gewicht der Sendung: 11 

# Versandkosten: 3,25 Euro 
    
def Versandkosten(Fixkosten: float, kiloKosten: float):
    Anzahl = float(input("Wie viel Kilo wiegt das Paket? ")) # float () so castet man die Werte bei Python

    if Anzahl > 10:
        print((Anzahl - 10) * kiloKosten + Fixkosten)
    else:
        print("Deine Bestellung kostet 3 Euro")


Versandkosten(3.00, 0.25)

# If02: 

# Schreiben Sie ein Programm, das die Längen von drei Seiten eines Dreiecks überprüft und die Art des Dreiecks ausgibt (z.B., gleichseitig, gleichschenklig oder beliebig). 

# Arten des Dreiecks: 

# Gleichseitig: alle Seiten eines Dreiecks sind gleich lang  
# (a=5cm, b=5cm, c=5cm) 

# Gleichschenklig: zwei Seiten (beide Schenkel) sind gleich lang. Die dritte Seite wird Basis genannt 
# (a=5cm, b=5cm, c=10cm) 

# Beliebig: alle Seiten haben eine unterschiedliche Länge  
# (a=5cm, b=8cm, c=3cm) 

# Der Nutzer soll alle drei Seiten eingeben können. Anschließend soll nach der Überprüfung die passende Ausgabe erfolgen. 
