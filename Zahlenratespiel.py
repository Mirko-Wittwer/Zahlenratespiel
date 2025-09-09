# Importiert das 'random'-Modul, um Zufallszahlen erzeugen zu können.
import random

# Erzeugt eine zufällige Ganzzahl (Integer) zwischen 1 und 20 (beide inklusive)
# und speichert sie in der Variable 'geheimzahl'.
geheimzahl = random.randint(1, 20)

# Erstellt eine leere Liste, in der alle Versuche des Benutzers gespeichert werden.
erratene_Zahlen = []

# Gibt eine Startnachricht für den Spieler aus.
print("Ich habe mir eine Zahl zwischen 1 und 20 ausgedacht. Rate mal!")

# Startet eine Endlosschleife (wird nur durch 'break' beendet).
while True:
    try:
        # Code, der möglicherweise einen Fehler verursachen kann
        # Fordert den Benutzer auf, eine Zahl einzugeben und wandelt sie in eine Ganzzahl um.
        geratene_Zahl = int(input("Dein Tipp: "))
    except ValueError:
        # Code, der nur ausgeführt wird, WENN der Fehler auftritt
        print("Ups! Das war keine gültige Zahl")
        continue
    
    # Fügt die gerade geratene Zahl zur Liste der bisherigen Versuche hinzu.
    erratene_Zahlen.append(geratene_Zahl)

    # Vergleicht die geratene Zahl mit der Geheimzahl.
    if geratene_Zahl > geheimzahl:
        print("Die Geheimzahl ist kleiner!")
    elif geratene_Zahl < geheimzahl:
        print("Die Geheimzahl ist größer!")
    # Wenn die oberen Bedingungen nicht zutreffen, muss die Zahl richtig sein.
    else:
        print("Richtig geraten!")
        print(f"Du hast {len(erratene_Zahlen)} Versuche gebraucht.")
        # Beendet die 'while'-Schleife, da das Spiel vorbei ist.
        break

    # Gibt die Liste aller bisherigen Rateversuche aus (wird nicht nach dem erratenen Wert angezeigt).
    print(f"Deine Zahlen bisher: {erratene_Zahlen}")