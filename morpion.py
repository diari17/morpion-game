# from IPython.display import clear_output
# de sorte qu'on obtient un terrain de 3*3
# 1etape: WRITE une fonction pour afficher le tableau de jeu 
def affiche_tableau(tableau):
    print("---------")
    print(f"{tableau[1]} | {tableau[2]} | {tableau[3]}")
    print("---------")
    print(f"{tableau[4]} | {tableau[5]} | {tableau[6]}")
    print("---------")
    print(f"{tableau[7]} | {tableau[8]} | {tableau[9]}")
    print("---------")


# config le tab comme une liste où chaque index 1-9 -> à un nbre sur un clavier

# 2ETAPE write une fonction demandant au joueur quelle marque X ou O il veut useet lui assigner
# Think à use une boucle while pour ask une réponse au joueur jusqu'à obtenur une réponse correcte
def action_joueur():
    marque = ""
    while marque not in ["X", "O"]:
        marque = input("Quelle marque voulez-vous utiliser ? (X ou O) : ").upper()

    if marque == 'X':
        return ('X', 'O')
    else:
        return ('O', 'X')




# ETAPE3 write une fonction manipulant dans l'objet tableau (list), une marque (X ou O) ET LA POSITION désirée (1 à 9) et l'affecter au tableau
def placer_marque(tableau, marque, position):
    tableau[position] = marque


# ETAPE4 Write une fonction prenant un tabl et une mark puis vérifie si celle-ci a gagné
def vérifie_gagnant(tableau, marque):
    return(
        # VERTICAL
        (tableau[1] == marque and tableau[2] == marque and tableau[3] == marque) or
        (tableau[4] == marque and tableau[5] == marque and tableau[6] == marque) or
        (tableau[7] == marque and tableau[8] == marque and tableau[9] == marque) or
        # HORIZONTAL
        (tableau[1] == marque and tableau[4] == marque and tableau[7] == marque) or
        (tableau[2] == marque and tableau[5] == marque and tableau[8] == marque) or
        (tableau[3] == marque and tableau[6] == marque and tableau[9] == marque) or
        # DIAGONALE
        (tableau[1] == marque and tableau[5] == marque and tableau[9] == marque) or
        (tableau[3] == marque and tableau[5] == marque and tableau[7] == marque)
    )

            



# ETAPE5 write une fonction usant le module random to decide au hasard quel joueur va play first
# we have to search du côté random.randint(). La fonction retourne une chaine indiquant le joueur qui joue 1
import random
def choix_premier():
    if random.randint(0, 1) == 0:
        return 'Joueur 2'
    else:
        return 'Joueur 1'




# ETAPE6 Write une fonction renvoyant un booléen indiquant si un espace sur la carte est dispo
def verifie_position(tableau, position):
    return tableau[position] == ' '



# ETAPE7 write une fonction vérifiant si le tabl est plein et renvoie une valeur booléenne 
def vérifie_tableau_complet(tableau):
    for i in range(1, 10):
        if verifie_position(tableau, i):
            return False
    return True



# Etape8 Write une fonction demandant au joueur la position où il veut placer sa mark(1ou 9) 
# puis use la fonct de l'ET6 to verify si sa position est libre si c'est le cas return la posit° to use it
def choix_du_joueur(tableau, joueur):
    position = ' '
    while position not in '1 2 3 4 5 6 7 8 9'.split() or not verifie_position(tableau, int(position)):
        position = input(joueur + ' : choisissez la position où vous voulez jouer (1-9) : ')
    return int(position)




# ETAPE9 write une fonction askant au joueur s'il veut play de nouveau et retur un booléen 
def rejouer():
    return input("Est ce que vous voulez jouer à nouveau? Répondez par Oui ou par Non: ").lower().startswith('o')

# Déroulement du game
def tour_de_jeu(joueur, marque_joueur, tableau):
    jeu_en_cours = True

    affiche_tableau(tableau)
    position = choix_du_joueur(tableau, joueur)
    placer_marque(tableau, marque_joueur, position)

    if vérifie_gagnant(tableau, marque_joueur):
        affiche_tableau(tableau)
        print('Bravo ' + joueur + ' ! Vous avez gagné !')
        return False
    elif vérifie_tableau_complet(tableau):
        affiche_tableau(tableau)
        print('Match nul !')
        return False
    else:
        return True



# ETAPE10 Use les boucles while et les fonctions qu'on vient d'écrire pour donner vie au jeu
print('Bienvenue dans le jeu de Morpion !')


while True:
    tableau = [' '] * 10
    marque_j1, marque_j2 = action_joueur()
    joueur_actuel = choix_premier()
    print(joueur_actuel + ' commence !')

    jeu_en_cours = True

    while jeu_en_cours:
        if joueur_actuel == 'Joueur 1':
            jeu_en_cours = tour_de_jeu('Joueur 1', marque_j1, tableau)
            joueur_actuel = 'Joueur 2'
        else:
            jeu_en_cours = tour_de_jeu('Joueur 2', marque_j2, tableau)
            joueur_actuel = 'Joueur 1'

    if not rejouer():
        print("Merci d'avoir joué !")
        break