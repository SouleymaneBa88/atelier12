pointage_apprenant=[]


def afficher_menu():
    print("\n --Gestion de pointage--")
    print("1. Ajouter d'apprenant")
    print("2. Afficher la liste des apprenants presents")
    print("3. Afficher le taux d'apprenants presents")
    print("4. Afficher la modification")
    print("5. Quitter")

# ajouter un apprenant
def add_apprenant(pointage_apprenant):
    global apprenants
    while True:
        try:
            nom= str(input("Veuillez mettre votre nom :"))
            if nom.replace(' ','').isalpha():
                break
            else:
                print("erreur ! Veuillez bien saisir votre nom")
        except ValueError:
            print("erreur ! Veuillez bien saisir votre nom")
    
    while True:
        try:
            prenom= str(input("Veuillez mettre votre prenom :"))
            if prenom.replace(' ','').isalpha():
                break
            else:
                print("incoorect Veuillez bien saisir votre nom")
        except ValueError:
                print("Erreur ! Veuillez bien saisir votre nom")

    while True:
        try:
            promo= "P" + (input("Veuillez mettre le numero de votre promo :"))
            if not promo.isalpha():
                break
            else:
                print("erreur resaisie")
        except ValueError:
            print("Veuillez bien saisir votre nom")

    while True:
        try:
            identifiant= int(input("Veuillez mettre votre identifiant :"))
            # if not identifiant.isalpha():
            identifiant_int=int(identifiant)
            for identifiant_int in pointage_apprenant:
                if identifiant_int in pointage_apprenant:
                    print("numero deja saisi")
                    identifiant= int(input("Veuillez mettre votre identifiant :"))
                    break
                else:
                    print("id succes")
            break
            # else:
                # print("erreur resaisi")
        except ValueError:
            print("Veuillez verifier votre identifiant et mets le correctement")
    apprenants={
        'nom':nom,
        'prenom':prenom,
        'promo':promo,
        'identifiant':identifiant,
        'present':False
    }
    
    while True:
        presence = input("Etes-vous present lors de la seance du jour (oui/non) ? ").lower()
        if presence.replace(' ','').isalpha():
            if presence == 'oui':
                apprenants['present'] = True
                break
            elif presence == 'non':
                apprenants['present'] = False
                break
            else:
                print("Veuillez repondre par oui ou non")
    pointage_apprenant.append(apprenants)

    
    #Modification
def modification(pointage_apprenant):
    print("\n Modifier la presence")
    while True:
        print("\n Modifier la listes de presence")
        for apprenant in pointage_apprenant:
            # if apprenant.get('present',False):
            modi= str(input("Modifie la presence par oui/non : "))
            if modi == 'oui':
                    apprenants['present'] = True
                    break
            elif modi == 'non':
                    apprenants['present'] = False
                    break
            else:
                    print("Veuillez repondre par oui ou non")
            apprenant['present']= modi
            print(pointage_apprenant)
            del[apprenant]
        break
    # pointage_apprenant.append(apprenant)  


# listes des apprenants presents
def afficher_apprenants_presents(pointage_apprenant):
    print("\nListe des apprenants presents:")
    for apprenant in pointage_apprenant:
        if apprenant.get('present', False):
            if apprenant:
                    print(f"{apprenant['nom']} {apprenant['prenom']} - {apprenant['promo']} - ID: {apprenant['identifiant']} - {apprenant['present']}")
                    return
                    break
            else:
                print("Aucun apprenant present.")
            return
        else:
            print("Aucun apprenant present.")





#pourcentage des apprenants presents
def taux_de_present(pointage_apprenant):
    print("\n Affiche la pourcentage des apprenants presents")
    # return
    if not pointage_apprenant:
        print("Aucun apprenant enregistre.")
        return
    presents = 0
    for apprenant in pointage_apprenant:
        if apprenant.get('present', False):
            presents +=1
            taux = (presents / len(pointage_apprenant)) * 100
            print(f"Taux de presence: {taux:.1f}% ({presents}/{len(pointage_apprenant)} apprenants presents)")
    
#=========================================================#principal programme==================================================================#

# principal 
while True:
    afficher_menu()
    while True:
        try:
            choix=int(input("Veuillez choisir un nombre entre 1 et 6 : "))
            if 1 <= choix <=5:
                break
            else:
                print("incorrect! choisi bien")
        except ValueError:
            print("Invalid! Veuillez resaisir correctement")

    if choix == 1:
        add_apprenant(pointage_apprenant)
    elif choix == 2:
        afficher_apprenants_presents(pointage_apprenant)
    elif choix == 3:
        taux_de_present(pointage_apprenant)
    elif choix == 4:
        modification(pointage_apprenant)
    # elif choix == 5:
    #     afficher_apprenants_absent(pointage_apprenant)
    elif choix == 5:
        print("Au revoir")
        break