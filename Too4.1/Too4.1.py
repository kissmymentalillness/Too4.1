# #Ülesanne 1. Kordustega nimed 🔁
# #Antud on loend, kus nimed korduvad.
# #Koosta programm, mis väljastab nimed ilma kordusteta.

# nimi = ["Roman", "Misha", "Oleg", "Oleg", "Oleg", "Roman", "Misha", "Sonja", "Sonja"]
# unikaalsed = []
# for nimi in nimid:
#     if nimi not in unikaalsed:
#         unikaalsed.append(n)
# for nimi in unikaalsed:
# print(unikaalsed)

# # #2. Vanused 🎂
# # Koosta vanuste loend ja leia:
# # suurim vanus,
# # väikseim vanus,
# # kogusumma,
# # keskmine.

vanus = [15, 20, 16, 18, 15, 23, 16, 12, 15]
print("Suurim vanus:", max(vanus))
print("Väikseim vanus:", min(vanus))
print("Kogusumma:", sum(vanus))
keskmine = sum(vanus) / len(vanus)
print(("Keskmine vanus: {:.2f}".format(keskmine)))

# # 3. Tärnide lintdiagramm ⭐
# # Kasuta loendis olevaid arve ja joonista tärnidest diagramm. Näiteks loendi [18, 19, 32, 41, 52, 12] korral:
arvud = [18, 19, 32, 41, 52, 12]
for arv in arvud:
    print("*" * arv)

# #4. „Arvud“ 🤷‍♂️
# # Leia loendi suurim arv, jaga see loendi pikkusega ja pane tulemus suurima arvu asemele.

# arvud = [4, 12, 6, 2]
# suurim = max(arvud)
# indeks = arvud.index(suurim)
# pikkus = len(arvud)
# tulemus = suurim / pikkus
# arvud[indeks] = tulemus
# print(arvud)


#6 Jah/Ei vastus

import random 

vastused = ["Jah!", "Jah, kindlasti!", "Võib-Olla", "Ei!"]

kusimus = input("Esita oma küsimus: ")
print(random.choice(vastused))

#17.Töötajate andmed
#Koosta ise loendid töötajate nimede, palkade ja vanustega. Leia:
#suurima palgaga töötaja,
#keskmine palk,
#mitu töötajat teenib üle keskmise,
#keskmine vanus kahes grupis: palk ≤ keskmine ja palk > keskmine.
töötajad = ["Mari", "Johanes", "Peeter", "Gregor", "Vadim"]
palgad = [2100, 1500, 2800, 1800, 3200]
vanused = [34, 25, 41, 29, 38]

max_palk = max(palgad)
max_indeks = palgad.index(max_palk)
print(f"Suurima palgaga töötaja: {töötajad[max_indeks]} ({max_palk} €)")

keskmine_palk = sum(palgad) / len(palgad)
print(f"Keskmine palk: {keskmine_palk:.2f} €")
