""" #Krijutame koos programmi, mis küsib kasutajalt, mis päev on homme (tööpäev või puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi
Kasutaja sisestab ühe sõna: 
#tööpäev"
või "puhkepäev" 

Kui sisestus on "tööpäev", siis kuvatakse ekraanile tekst:
Ma lähen magama, Head ööd!

Kui sisestuseks on "puhkepäev", siis kuvatakse ekraanil telst:
Vaata veel üks osa netflixist.
"""

#Alusta programi
#Küsi kasutajalt "Mis päev on homme: (tööpäev/puhkepäev)"
#Salvesta vastus muutujasse day.
#Kui day on võrdne sõnaga "tööpäev", siis väljasta ekraanile: "Ma lähen magama, head ööd!"
#Muidu, kui day on võrdne sõnaga "puhkepäev", siis väljasta ekraanile: "Veel üks osa Netflixist"
#Muidu (kui sisestus ei olnud õige), siis väljasta ekraanile: "vale väärtus".
#Lõpeta programm

""" day = input("Mis päev on homme= (tööpäev/puhkepäev): ")

if day == "tööpäev": 
    print("Ma lähen magama, head ööd!")

elif day == "puhkepäev": 
    print("Veel üks osa Netflixist!")

else:
    print("Vale väärtus")
 """
   

#Finantsnõustaja
""" Sa tahad osta endale uue Iphone 17 pro, aga sa oled otsustanud, et krediiti sa ei võta. Selle asemel oled sa palganud range ja vastutustubdliku finantsnõustaja programmi kujul.
See programm
-Küsib, kui palju sul praegu raha on
-Võrdleb seda iphone 17 pro hinnaga (näiteks 2500euri)
-ja annab sulle täiesti ratsionaalse emotsioonideta soovituse. """

""" print("Tere tulemast programmi `finantsnõustaja`!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")

money = int (input("kui palju sul praegu raha on? "))

if money < 2500:
    print("Ära osta, kogu veel raha!")

elif money == 2500: 
    print("Saad osta omale uue Iphone 17 Pro!")

else: 
    print("Saad osta omale uue Iphone 17 Pro ja raha jääb ülegi!") """


#Sammulugeja
""" Sul on eesmärk teha päevas 10000 sammu. Programm küsib kasutajalt, mitu sammu ta on juba teinud, arvutab täitmise protsendi ja annab tagasisidet.
- Kui protsent on < 50: " Alles poolel teel, liigu edasi!"
- Kui protsent on < 75: "Tubli, peaagu kohal!"
- Kui protsent on üle 100: " Väga tubli, eesmaärk saavutatud!" """

goal = 10000
steps = int (input ("mitu sammu oled täna teinud? "))

percent = (steps/goal)*100

print(f"{percent}%")

if percent < 50:
    print("Oled alles poolel teel, liigu edasi!")

elif percent  <75:
    print("Tubli, peaagu kohal, liigu natuke veel!")

elif percent < 100:
    print("Mõned sammud veel!")

else: 
    print("Väga tubli, eesmaärk saavutatud!")