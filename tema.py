import csv

glosar = {}


def adaugare_termen():
    termen = input("Introduceti termenul: ").strip().lower()
    if termen in glosar:
        print("Eroare,termenul exista deja")
        return
    definitie = input("Definitie: ")
    categorie = input("Categorie: ")
    exemplu = input("Exemplu: ")
    glosar[termen] = {
        "definitie": definitie,
        "categorie": categorie,
        "exemplu": exemplu
    }
    print(f"Termenul '{termen}' a fost adaugat.")

def cautare_exacta():
    termen = input("Introduceti termenul cautat: ").strip().lower()
    if termen in glosar:
        info = glosar[termen]
        print(f"\nTermen: {termen}")
        print(f"Definitie: {info['definitie']}")
        print(f"Categorie: {info['categorie']}")
        print(f"Exemplu: {info['exemplu']}")
    else:
        print("Termenul nu a fost gasit.")


def cautare_partiala():
    fragment = input("Introduceti fragmentul de text: ").strip().lower()
    gasit = False
    for termen, info in glosar.items():
        if fragment in termen:
            print(f"- {termen}: {info['definitie']} (Cat: {info['categorie']})")
            gasit = True
    if not gasit:
        print("Nu s-au gasit termeni care sa contina acest fragment")

def actualizare_termen():
    termen = input("Introduceti termenul de actualizat: ").strip().lower()
    if termen not in glosar:
        print("Eroare, termenul nu exista")
        return

    print("Ce doriti sa modificati? (definitie/categorie/exemplu)")
    camp = input().strip().lower()

    if camp in glosar[termen]:
        noua_valoare = input(f"Introduceti noua valore pentru {camp}: ")
        glosar[termen][camp] = noua_valoare
        print("Actualizare reusita")
    else:
        print("Camp invalid")


def stergere_termen():
    termen = input("Introduceti termenul de sters: ").strip().lower()
    if termen in glosar:
        del glosar[termen]
        print(f"Termenul '{termen}' a fost sters.")
    else:
        print("Eroare, termenul nu exista")


def afisare_glosar():
    if not glosar:
        print("Glosarul este gol.")
        return
    print("\nAfisare completa glosar")
    for termen, info in glosar.items():
        print(f"[{termen.upper()}]")
        print(f"  Definitie: {info['definitie']}")
        print(f"  Categorie: {info['categorie']}")
        print(f"  Exemplu: {info['exemplu']}\n")


def afisare_statistici():
    total = len(glosar)
    print(f"\nNumar total de termeni: {total}")

    categorii = {}
    for info in glosar.values():
        cat = info['categorie']
        categorii[cat] = categorii.get(cat, 0) + 1

    print("Termeni pe categorii:")
    for cat, nr in categorii.items():
        print(f" - {cat}: {nr}")


def salvare_csv():
    nume_fisier = input("Nume fisier pentru salvare (ex: glosar.csv): ")
    try:
        with open(nume_fisier, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(["termen", "definitie", "categorie", "exemplu"])
            for termen, info in glosar.items():
                writer.writerow([termen, info['definitie'], info['categorie'], info['exemplu']])
        print("Glosar salvat cu succes.")
    except Exception as e:
        print(f"Eroare la salvare: {e}")


def incarcare_csv():
    nume_fisier = input("Nume fisier pentru incarcare: ")
    try:
        with open(nume_fisier, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            glosar.clear()
            for row in reader:
                glosar[row['termen']] = {
                    "definitie": row['definitie'],
                    "categorie": row['categorie'],
                    "exemplu": row['exemplu']
                }
        print("Glosar incarcat cu succes.")
    except FileNotFoundError:
        print("Eroare: Fisierul nu a fost gasit.")
    except Exception as e:
        print(f"Eroare la incarcare: {e}")


def meniu():
    while True:
        print("\nGlosar interactiv")
        print("1. Adaugare termen")
        print("2. Cautare exacta")
        print("3. Cautare partiala")
        print("4. Actualizare termen")
        print("5. Stergere termen")
        print("6. Afisare completa")
        print("7. Statistici")
        print("8. Salvare CSV")
        print("9. Incarcare CSV")
        print("0. Iesire")

        optiune = input("Alegeti optiunea: ")

        if optiune == "1":
            adaugare_termen()
        elif optiune == "2":
            cautare_exacta()
        elif optiune == "3":
            cautare_partiala()
        elif optiune == "4":
            actualizare_termen()
        elif optiune == "5":
            stergere_termen()
        elif optiune == "6":
            afisare_glosar()
        elif optiune == "7":
            afisare_statistici()
        elif optiune == "8":
            salvare_csv()
        elif optiune == "9":
            incarcare_csv()
        elif optiune == "0":
            break
        else:
            print("Optiune invalida")

if __name__ == "__main__":
    meniu()