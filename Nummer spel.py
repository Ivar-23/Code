import random

computer_keuze = random.randint(1, 100)

print("Hallo welkom bij raad het nummer! \nIk bedenk een nummer tussen de 1 en 100.")
print("Selecteer de moeilijkheidsgraad! \n 1) Makkelijk (10 pogingen) \n 2) Gemiddeld (5 pogingen) \n 3) Moeilijk (3 pogingen)")

keuze_moeilijkheid = str(input("Maak een keuze: ")).lower()
       
if keuze_moeilijkheid in ["1", "makkelijk"]:
        print("Je hebt voor makkelijk gekozen! \nLaten we beginnen!")
        pogingen = 10

elif keuze_moeilijkheid in ["2", "gemiddeld"]:
    print("Je hebt voor gemiddeld gekozen! \nLaten we beginnen!")
    pogingen = 5

elif keuze_moeilijkheid in ["3", "moeilijk"]:
    print("Je hebt voor moeilijk gekozen! \nLaten we beginnen!")
    pogingen = 3

while pogingen > 0:

        speler_keuze = int(input("Doe een gok: "))

        if speler_keuze == computer_keuze:
         print("Je hebt gewonnen!")
         break
         
        elif speler_keuze < computer_keuze:
            pogingen -= 1
            print(f"Fout, het getal is kleiner dan {speler_keuze}") 
            
        elif speler_keuze > computer_keuze:
            pogingen -= 1
            print(f"Fout, het getal is groter dan {speler_keuze}")
         
        else:
         print("Verkeerde input!")
         break

print(f"Helaas, het getal was {computer_keuze}")
           