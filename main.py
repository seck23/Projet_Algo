"""
================================================================================
PROGRAMME PRINCIPAL - DÉMONSTRATION DU MODULE DE TRI ET RECHERCHE
================================================================================
Auteur: Mouhamed SECK - Mame Awa FAYE - Sokhna Fatou GUEYE - Salimata DIALLO - Ababacar KOUNDOUL
Date: Mars 2026
Classe: GLSI 3 B

DESCRIPTION:
    Ce programme permet d'utiliser interactivement la classe Table2D pour
    créer des tables aléatoires, les trier avec différents algorithmes,
    et rechercher des valeurs.
================================================================================
"""

from module_tri_recherche import Table2D


def afficher_menu():
    """Affiche le menu principal avec toutes les options disponibles."""
    print("\n" + "=" * 55)
    print("                    MENU PRINCIPAL")
    print("=" * 55)
    print("  1. Créer une nouvelle table")
    print("  2. Trier la table")
    print("  3. Rechercher une valeur")
    print("  4. Réinitialiser la table")
    print("  5. Afficher la table")
    print("  6. Quitter")
    print("=" * 55)


def creer_table():
    """
    Crée une nouvelle table avec les paramètres saisis par l'utilisateur.
    
    Retourne:
        Table2D: La table créée, ou None en cas d'erreur
    """
    print("\n--- CRÉATION D'UNE NOUVELLE TABLE ---")
    
    try:
        # Saisie des dimensions
        lignes = input("Nombre de lignes (défaut 5): ")
        lignes = int(lignes) if lignes.strip() else 5
        
        colonnes = input("Nombre de colonnes (défaut 5): ")
        colonnes = int(colonnes) if colonnes.strip() else 5
        
        # Saisie des bornes des valeurs aléatoires
        min_val = input("Valeur minimale (défaut 1): ")
        min_val = int(min_val) if min_val.strip() else 1
        
        max_val = input("Valeur maximale (défaut 100): ")
        max_val = int(max_val) if max_val.strip() else 100
        
        # Vérification de la cohérence des bornes
        if min_val >= max_val:
            print("Erreur: la valeur minimale doit être inférieure à la valeur maximale")
            return None
        
        # Création de la table
        table = Table2D(lignes, colonnes, min_val, max_val)
        print("\nTable créée avec succès!")
        table.afficher()
        
        return table
        
    except ValueError:
        print("Erreur: veuillez entrer des nombres valides")
        return None


def menu_tri(table):
    """
    Sous-menu pour choisir et exécuter un algorithme de tri.
    
    Paramètres:
        table (Table2D): La table à trier
    """
    if table is None:
        print("Aucune table chargée. Créez d'abord une table.")
        return
    
    print("\n--- ALGORITHMES DE TRI DISPONIBLES ---")
    print("  1. Tri à bulle (Bubble Sort)")
    print("  2. Tri rapide (Quick Sort)")
    print("  3. Tri par sélection (Selection Sort)")
    print("  4. Tri par insertion (Insertion Sort)")
    print("  5. Tri par fusion (Merge Sort)")
    print("  0. Retour au menu principal")
    
    choix = input("\nVotre choix: ")
    
    if choix == "0":
        return
    
    # Choix de la colonne à utiliser pour le tri
    colonne = input("Colonne à trier (0 pour première, -1 pour trier chaque ligne): ")
    try:
        colonne = int(colonne) if colonne.strip() else 0
    except:
        colonne = 0
    
    # Exécution de l'algorithme choisi
    if choix == "1":
        print("\nExécution du tri à bulle...")
        table.tri_bulle(colonne)
    elif choix == "2":
        print("\nExécution du tri rapide...")
        table.tri_rapide(colonne)
    elif choix == "3":
        print("\nExécution du tri par sélection...")
        table.tri_selection(colonne)
    elif choix == "4":
        print("\nExécution du tri par insertion...")
        table.tri_insertion(colonne)
    elif choix == "5":
        print("\nExécution du tri par fusion...")
        table.tri_fusion(colonne)
    else:
        print("Choix invalide")
        return
    
    print("\nTri terminé avec succès!")
    table.afficher("Table après tri")


def menu_recherche(table):
    """
    Sous-menu pour choisir et exécuter un algorithme de recherche.
    
    Paramètres:
        table (Table2D): La table dans laquelle rechercher
    """
    if table is None:
        print("Aucune table chargée. Créez d'abord une table.")
        return
    
    print("\n--- ALGORITHMES DE RECHERCHE DISPONIBLES ---")
    print("  1. Recherche linéaire (Linear Search)")
    print("  2. Recherche binaire (Binary Search) - nécessite table triée")
    print("  3. Recherche par dichotomie - nécessite table triée")
    print("  0. Retour au menu principal")
    
    choix = input("\nVotre choix: ")
    
    if choix == "0":
        return
    
    # Saisie de la valeur à rechercher
    valeur = input("Valeur à rechercher: ")
    try:
        valeur = int(valeur)
    except:
        pass  # On garde la valeur comme chaîne si ce n'est pas un nombre
    
    # Choix de la colonne de recherche
    colonne = input("Colonne de recherche (0 pour première): ")
    try:
        colonne = int(colonne) if colonne.strip() else 0
    except:
        colonne = 0
    
    # Exécution de la recherche selon l'algorithme choisi
    if choix == "1":
        position, comparaisons = table.recherche_lineaire(valeur, colonne)
    elif choix == "2":
        position, comparaisons = table.recherche_binaire(valeur, colonne)
    elif choix == "3":
        position, comparaisons = table.recherche_dichotomique(valeur, colonne)
    else:
        print("Choix invalide")
        return
    
    # Affichage du résultat
    print("\n--- RÉSULTAT DE LA RECHERCHE ---")
    if position:
        print(f"Valeur trouvée à la position: ligne {position[0]}, colonne {position[1]}")
    else:
        print("Valeur non trouvée dans la table")
    print(f"Nombre de comparaisons effectuées: {comparaisons}")


def main():
    """
    Fonction principale du programme.
    Gère la boucle interactive du menu.
    """
    print("\n" + "=" * 55)
    print("     PROJET DE TRI ET RECHERCHE POUR TABLES 2D")
    print("=" * 55)
    print("\nCe programme permet de:")
    print("  - Créer des tables à deux dimensions avec des valeurs aléatoires")
    print("  - Trier les tables avec 5 algorithmes différents")
    print("  - Rechercher des valeurs avec 3 algorithmes différents")
    print("\nAlgorithmes de tri:")
    print("  • Tri à bulle     • Tri rapide      • Tri par sélection")
    print("  • Tri par insertion  • Tri par fusion")
    print("\nAlgorithmes de recherche:")
    print("  • Recherche linéaire  • Recherche binaire  • Recherche par dichotomie")
    print("=" * 55)
    
    table = None  # Variable qui contiendra la table courante
    
    while True:
        afficher_menu()
        choix = input("\nVotre choix (1-6): ")
        
        if choix == "1":
            table = creer_table()
        
        elif choix == "2":
            menu_tri(table)
        
        elif choix == "3":
            menu_recherche(table)
        
        elif choix == "4":
            if table is None:
                print("Aucune table chargée. Créez d'abord une table.")
            else:
                table.reinitialiser()
                table.afficher("Table réinitialisée")
        
        elif choix == "5":
            if table is None:
                print("Aucune table chargée. Créez d'abord une table.")
            else:
                table.afficher()
        
        elif choix == "6":
            print("\nMerci d'avoir utilisé ce programme!")
            print("Au revoir!")
            break
        
        else:
            print("Choix invalide. Veuillez choisir entre 1 et 6.")


# Point d'entrée du programme
if __name__ == "__main__":
    main()