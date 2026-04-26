

print("Arstid soovitavad juua päevas 2 liitrit vett.")

goal = 2000
quantity = int (input ("Mitu klaasi vett oled täna juba joonud? "))

percent = ((quantity*250)/goal)*100

print(f"Oled joonud: {percent}" + "% " + "päevasest vajadusest")

if percent < 50:
    print("Joo rohkem vett, keha vajab seda!")

elif percent < 100:
    print("Tubli, jätka samas vaimus!")

else: 
    print("Suurepärane, oled oma päevase eesmärgi täitnud!")