# Nettoyage du jeu Algerian Forest Fires et conversion en ARFF (Weka)
# Utilisation : python nettoyage.py  (le CSV original doit être dans le même dossier)

lignes = open("Algerian_forest_fires_dataset_UPDATE.csv", encoding="utf-8").read().replace("\r", "").split("\n")
lignes = [l for l in lignes if l.strip()]            # 1. supprimer les lignes vides

entete = [h.strip() for h in lignes[0].split(",")]   # 2. enlever les espaces dans les noms de colonnes
donnees = []
for i, l in enumerate(lignes[1:]):
    v = [x.strip() for x in l.split(",")]            # 3. enlever les espaces dans les valeurs
    if len(v) == 13:                                  # 4. ligne cassée "14.6 9" : 13 champs au lieu de 14
        v = v[:9] + v[9].split() + v[10:]             #    on sépare DC=14.6 et ISI=9 (hypothèse)
    region = "Bejaia" if i < 122 else "Sidi"          # 5. 122 premières lignes = Bejaia, les 122 suivantes = Sidi
    donnees.append(dict(zip(entete, v), Region=region))

num = ["Temperature", "RH", "Ws", "Rain", "FFMC", "DMC", "DC", "ISI", "BUI", "FWI"]
# 6. on garde les 10 variables numériques + Region + Classes (day, month, year supprimées)

with open("algerian_clean.csv", "w") as f:
    f.write(",".join(num + ["Region", "Classes"]) + "\n")
    for d in donnees:
        f.write(",".join(str(float(d[c])) for c in num) + f",{d['Region']},{d['Classes']}\n")

with open("algerian_clean.arff", "w") as f:           # 7. écriture du fichier ARFF
    f.write("@relation algerian_forest_fires\n\n")
    for c in num:
        f.write(f"@attribute {c} numeric\n")
    f.write("@attribute Region {Bejaia,Sidi}\n@attribute Classes {fire,'not fire'}\n\n@data\n")
    for d in donnees:
        cl = "'not fire'" if d["Classes"] == "not fire" else "fire"
        f.write(",".join(str(float(d[c])) for c in num) + f",{d['Region']},{cl}\n")
print(len(donnees), "lignes écrites")
