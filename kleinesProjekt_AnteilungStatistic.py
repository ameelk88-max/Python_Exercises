from decimal import Decimal
import matplotlib.pyplot as plt # py = python, Plot = Diagramm

gruppenBezeichnung = ["Informatiker","Marketing","Vertrieb"]
mitarbeiterAnzahl = [3,5,7]
gruppenGehalt = [2000,3000,4500]


inProgramm = True
while inProgramm:
    while True: # Der Nutzer wählt Option aus Main-Menü aus. Solange eingabe ungültig ist muss er nochmal auswählen
        try:
            option =int ( input("Wählen Sie bitte eine Option \n(1) Neue Gruppe hinzufügen \n(2) Gruppe anpassen \n(3) Alle Gruppeninformationen anzeigen\n(4) Statistik anzeigen\n "))
            break
        except ValueError:
             print("Error: Die Eingabe soll eine Zahl sein\n bitte Wählen Sie die Nummer der Option aus")
    match option:
       case 1:
        # Die neue Gruppe in die Liste einfügen
           neueGruppe = input ("Geben Sie die Bezeichnung der neuen Gruppe ein ")
           gruppenBezeichnung.append(neueGruppe) 
        # Die  Anzahl der Mitarbeiter in die Liste einfügen
           while True:
             try:
                 anzahl = int (input ("Wie viele Mitarbeiter Gibt es in dieser Gruppe? "))
                 mitarbeiterAnzahl.append (anzahl)
                 break
             except ValueError :
                     print("Error: ungültige Eingabe. Die Eingabe muss eine Zahl sein ")
              # Gehalt der Gruppe festlegen
           while True:
                try:
                     gehalt =  input ("Legen Sie Gehalt der Gruppe fest")
                     gruppenGehalt.append(gehalt)
                     break
                except :
                 print("Error: ungültige Eingabe. Die Eingabe muss eine Zahl sein ")     
       case 2: # Zweite Menü. (Gruppen Anpassen)  Anzahl der Mitarbeiter- Gehalt anpassen- und zurück optionen auflisten
           while True:
            try:
               option =int ( input("Wählen Sie bitte eine Option \n(1) Anzahl der Mitarbeiter anpassen \n(2) Gehalt anpassen \n(3) zurück\n "))
               break
            except :
               pass
           match option: # Zweite Menü. (Gruppen Anpassen)
               case 1: # Anzahl der Mitarbeiter einer Gruppe ändern
                   print ("Wählen Sie die gewünschte Gruppe aus")
                   for i in range (0,len(gruppenBezeichnung)): # liste alle Gruppen auf
                       print (f"({i+1})- {gruppenBezeichnung[i]} ")
                   try:
                       index = int (input()) -1 # index der Wahl bestimmen. -1 weil index bei 0 anfängt
                       # Anzahl der Mitarbeiter der Gruppe ändern
                       newNumber =int ( input (f" Die aktuelle Anzahl der Mitarbeiter der Gruppe ({gruppenBezeichnung[index]}): {mitarbeiterAnzahl[index]} \nGeben Sie die neue Anzahl der Mitarbeiter ein "))
                       mitarbeiterAnzahl[index] = newNumber
                       print ("Änderung erfolgreich")
                   except :
                       pass
                   
               case 2: # Gehal der Mitarbeiter einer Gruppe ändern
                   print ("Wählen Sie die gewünschte Gruppe aus")
                   for i in range (0,len(gruppenBezeichnung)): # liste alle Gruppen auf
                       print (f"({i+1})- {gruppenBezeichnung[i]} ")
                   try:
                       index = int (input()) -1 # index der Wahl bestimmen. -1 weil index bei 0 anfängt
                       # Anzahl der Mitarbeiter der Gruppe ändern
                       newGehalt =Decimal( input (f" Das aktuelle Gehalt der Mitarbeiter der Gruppe ({gruppenBezeichnung[index]}): {gruppenGehalt[index]} \nGeben Sie die neue Anzahl der Mitarbeiter ein "))
                       gruppenGehalt[index] = newGehalt ########### überprüfe ob die Einheit keinen Fehler macht######
                       print ("Änderung erfolgreich")
                   except :
                       pass 
               case _: # zurück zum Main Menü 
                   break
       case 3: # Alle Listen Anzeigen. Schreibe alle Elemente der Listen und formatiere sie
         print(f"{'Gruppe':<20}{'Mitarbeiter':<20}{'Gehalt':>20}")
         print("-" * 60)

         for name, anzahl, gehalt in zip(gruppenBezeichnung, mitarbeiterAnzahl, gruppenGehalt):
          print(f"{name:<20}{anzahl:<20}{gehalt:>20} €")
       
       case 4:
          option = int (input ("Welche Statistik möchten Sie sehen?\n(1)Kreisdiagramm: Gruppen und ihre Mitarbeiter\n(2)Balkendiagramm: Gruppen und ihre Gehälte"))

          if option ==1:
              plt.pie(mitarbeiterAnzahl, labels=gruppenBezeichnung,shadow=True,autopct="%1.2f%%")
              plt.show()
          elif option ==2:
              plt.bar(gruppenBezeichnung,gruppenGehalt,color="darkblue")
              plt.xlabel = "Gruppenbezeichnung"
              plt.ylabel = "GH"
              plt.show()
          else:
              print("Ungültige Eingabe")

