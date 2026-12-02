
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

dreieckSeiten = [] # erstelle leere Liste
for i in range (0,3): # packe die Länge jeder Seite in der Liste ein
    if i==0: 
        dreieckSeiten.append( float  ( input ("Geben Sie die Länge einer der Seiten des Dreicks")))  
    else:
        dreieckSeiten.append ( float ( input ("Geben Sie die Länge einer anderen Seiten des Dreicks")))
# Weise die Werte den Variablen zu, weil es so leichter zu verstehen ist
a = dreieckSeiten[0]
b = dreieckSeiten[1]
c = dreieckSeiten[2]
# Vergleiche die Länge der Seiten
if a+b>c or a+c>b or b+c > a: # Überpüfen ob die 3 angegebenen Seiten ein Dreieck bilden können
    print("Das ist kein Dreieck ")
elif a==b==c: 
    print("Das Dreieck ist gleichseitig ")
elif a==b or a == c or b == c:
    print ("Das Dreieck ist Gleichschenklig ")
else: 
    print ("Das Dreieck ist beliebig ")

 
# Erstellen sie ein Programm, das folgende Zahlen auf dem Bildschirmausgibt: 

#        1	2	4	7	11	16	22	29	37 

# Tipp:    1      2       3        4        5       6       7       8 
Group = (0,1,2,3,4,5,6,7,8)
temp =1;
for i in range (9): # addiere alle Zahlen der Liste zum Wert der Variable temp
    temp += Group[i]
    print (temp)

# Schreiben Sie ein Programm, das die Noten von Schülern in einem Fach speichert und den Durchschnitt berechnet. 

# Der Nutzer soll dabei folgende Eingaben tätigen: 

# Anzahl der Schüler 

# Das Fach in die Noten geschrieben wurden 

# Noten der Schüler 

Fach = []
anzahlS = int ( input("Gib anzahl der Schüler/innen an"))

for i in range (0,anzahlS): # Notiz : range() nimmt nur Int Werte an
    note = int (input (f"Schreib die Note Vom {i +1} Schüler/in "))
    Fach.append(note)
    
durchschnitt =0
zähler = 0
for x in Fach: #Speichere die Summe der Noten in der Variable durchschnitt
     durchschnitt += Fach[zähler]
     zähler+=1

durchschnitt = durchschnitt / anzahlS # teile Durchschnitt durch die Anzahl der Schüler
print (durchschnitt)

# Schreiben Sie ein Programm, das das größte Element in einem List findet.
#  Das List und das größte Element sollen später als Ausgabe angezeigt werden. 

beispiel = [3,7,4,1,77,33,200,100]
größteNum = 0 #Speichert das größte  Element hier

for i in range (0,len(beispiel)): # vergleiche alle Elemente miteinander mithilfe von zewi for Schleifen
    for j in range (0,len(beispiel)):# wenn die Zahl größe als alle Elemente der Liste und gleichzeitig göße als das Gößte gespeicherte Zahl, wird die Neue Zahl zur größten Zahl
        if beispiel[i] > beispiel [j] and beispiel[i]> größteNum: 
            größteNum = beispiel[i]

print (größteNum)