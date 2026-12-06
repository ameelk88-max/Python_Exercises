print ("Gruppe: ", end ="") 
print ("ss")


# =====================================
# WICHTIG: Dieser Code wurde mit Python 3.9 geschrieben.
# Bei neueren Versionen kann der matplotlib-Import Probleme machen.
# =====================================
# Balkendiagramm erstellen
import matplotlib.pyplot as plt

plyer = ["Amil", "Dany", "Fabian"]
wins = [7,3,4]
plt.bar(plyer,wins)
plt.title("Player Wins")
plt.ylabel("Wins")
plt.xlabel("Name")

plt.show()


a = open("Text.txt", "x")  # erstellt Datei falls nicht vorhanden

a = open("Text.txt", "r")  # "r" Datei lesen Modus.
# print (a.read()) #schreib was du gelesen hast
for line in a:
    print(line.strip(), end="-")


a.clsoe()

a = open("Text.txt", "w")  # Löscht DateiIhnhalt und gibt Schreibzugriff auf die Datei

a.write("Hyo")