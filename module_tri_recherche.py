"""
================================================================================
MODULE DE TRI ET RECHERCHE POUR TABLES 2D
================================================================================
Auteur: Mouhamed SECK - Mame Awa FAYE - Sokhna Fatou GUEYE - Salimata DIALLO - Ababacar KOUNDOUL
Date: Mars 2026
Classe: GLSI 3 B

DESCRIPTION:
    Ce module implémente une classe permettant de manipuler des tableaux à deux
    dimensions (matrices) avec différents algorithmes de tri et de recherche.

ALGORITHMES DE TRI (5):
    - Tri à bulle (Bubble Sort)
    - Tri rapide (Quick Sort)
    - Tri par sélection (Selection Sort)
    - Tri par insertion (Insertion Sort)
    - Tri par fusion (Merge Sort)

ALGORITHMES DE RECHERCHE (3):
    - Recherche linéaire (Linear Search)
    - Recherche binaire (Binary Search)
    - Recherche par dichotomie (Dichotomous Search)

UTILISATION:
    from module_tri_recherche import Table2D
    
    # Créer une table 5x5 avec des nombres entre 1 et 100
    table = Table2D(5, 5, 1, 100)
    
    # Afficher la table
    table.afficher()
    
    # Trier la table sur la première colonne
    table.tri_rapide(0)
    
    # Rechercher une valeur
    position, comparaisons = table.recherche_binaire(42, 0)
================================================================================
"""

import random  # Pour générer des nombres aléatoires
import copy    # Pour copier profondément les listes


class Table2D:
    """
    Classe représentant une table à deux dimensions (matrice).
    
    Attributs:
        lignes (int): Nombre de lignes de la table
        colonnes (int): Nombre de colonnes de la table
        table (list): La table de données (liste de listes)
        original_table (list): Sauvegarde de la table originale
    """
    
    def __init__(self, lignes=5, colonnes=5, min_val=1, max_val=100):
        """
        CONSTRUCTEUR - Crée une table avec des valeurs aléatoires.
        
        Paramètres:
            lignes (int): Nombre de lignes (défaut: 5)
            colonnes (int): Nombre de colonnes (défaut: 5)
            min_val (int): Valeur minimale (défaut: 1)
            max_val (int): Valeur maximale (défaut: 100)
        """
        # Vérification des paramètres pour éviter les erreurs
        if lignes <= 0 or colonnes <= 0:
            raise ValueError("Le nombre de lignes et colonnes doit être positif")
        if min_val >= max_val:
            raise ValueError("La valeur minimale doit être inférieure à la valeur maximale")
        
        # Stockage des dimensions
        self.lignes = lignes
        self.colonnes = colonnes
        
        # Création de la table avec des valeurs aléatoires
        self.table = []
        for i in range(lignes):
            ligne = []
            for j in range(colonnes):
                ligne.append(random.randint(min_val, max_val))
            self.table.append(ligne)
        
        # Sauvegarde de l'état original pour pouvoir réinitialiser plus tard
        self.original_table = copy.deepcopy(self.table)
    
    def afficher(self, titre="Table actuelle"):
        """
        Affiche la table de manière formatée.
        
        Paramètres:
            titre (str): Titre à afficher avant la table
        """
        print(f"\n{titre}:")
        print("-" * (self.colonnes * 6 + 10))
        
        for i, ligne in enumerate(self.table):
            print(f"Ligne {i}: ", end="")
            for elem in ligne:
                print(f"{elem:4d}", end=" ")
            print()
        
        print("-" * (self.colonnes * 6 + 10))
    
    def reinitialiser(self):
        """
        Réinitialise la table avec sa version originale.
        Utile pour tester plusieurs tris sur la même table.
        """
        self.table = copy.deepcopy(self.original_table)
        print("Table réinitialisée")
    
    # ==================== ALGORITHMES DE TRI ====================
    
    def tri_bulle(self, colonne_tri=-1):
        """
        TRI À BULLE (Bubble Sort)
        ==========================
        
        PRINCIPE:
            On parcourt la table en comparant les éléments adjacents.
            Si deux éléments sont dans le mauvais ordre, on les échange.
            À chaque passage complet, le plus grand élément "remonte"
            à sa position finale comme une bulle dans l'eau.
        
        FONCTIONNEMENT DÉTAILLÉ:
            1. On parcourt la table de la première à l'avant-dernière ligne
            2. Pour chaque paire de lignes adjacentes, on compare les éléments
               de la colonne choisie
            3. Si l'élément de gauche est plus grand que celui de droite,
               on échange les deux lignes
            4. On répète ces passages jusqu'à ce qu'aucun échange ne soit fait
        
        COMPLEXITÉ:
            - Dans le pire cas (table inversée): O(n²)
            - Dans le meilleur cas (déjà trié): O(n)
            - Mémoire: O(1) (tri en place)
        
        Paramètres:
            colonne_tri (int): Colonne utilisée pour la comparaison
                               (-1 pour trier chaque ligne indépendamment)
        """
        tableau = self.table
        n = len(tableau)  # Nombre de lignes
        
        # On fait plusieurs passages
        for i in range(n):
            echange_effectue = False  # Indicateur pour optimiser
            
            # On parcourt les lignes non encore triées
            for j in range(0, n - i - 1):
                if colonne_tri == -1:
                    # Mode: trier chaque ligne indépendamment
                    # On compare le premier élément de chaque ligne
                    if tableau[j][0] > tableau[j + 1][0]:
                        # Échange des deux lignes
                        tableau[j], tableau[j + 1] = tableau[j + 1], tableau[j]
                        echange_effectue = True
                else:
                    # Mode: trier selon une colonne spécifique
                    if tableau[j][colonne_tri] > tableau[j + 1][colonne_tri]:
                        # Échange des deux lignes
                        tableau[j], tableau[j + 1] = tableau[j + 1], tableau[j]
                        echange_effectue = True
            
            # Si aucun échange, la table est déjà triée
            if not echange_effectue:
                break
    
    def tri_rapide(self, colonne_tri=-1):
        """
        TRI RAPIDE (Quick Sort)
        =======================
        
        PRINCIPE:
            Algorithme "diviser pour régner". On choisit un élément pivot,
            on place tous les éléments plus petits à gauche et tous les plus
            grands à droite, puis on applique récursivement sur les deux parties.
        
        FONCTIONNEMENT DÉTAILLÉ:
            1. On choisit un pivot (généralement le dernier élément)
            2. On partitionne: tous les éléments ≤ pivot à gauche, > pivot à droite
            3. On place le pivot entre les deux parties
            4. On applique récursivement l'algorithme sur la partie gauche
            5. On applique récursivement l'algorithme sur la partie droite
        
        COMPLEXITÉ:
            - En moyenne: O(n log n)
            - Dans le pire cas: O(n²) (quand le pivot est toujours le min ou max)
            - Mémoire: O(log n) pour les appels récursifs
        
        Paramètres:
            colonne_tri (int): Colonne utilisée pour la comparaison
        """
        tableau = self.table
        
        def partition(debut, fin, colonne):
            """
            Partitionne le tableau autour du pivot.
            
            Paramètres:
                debut (int): Indice de début de la partie à partitionner
                fin (int): Indice de fin (le pivot est à cette position)
                colonne (int): Colonne utilisée pour la comparaison
            
            Retourne:
                int: Position finale du pivot après partitionnement
            """
            # On prend le dernier élément comme pivot
            if colonne == -1:
                pivot = tableau[fin][0]
            else:
                pivot = tableau[fin][colonne]
            
            i = debut - 1  # Indice du dernier élément plus petit que le pivot
            
            # On parcourt tous les éléments sauf le pivot
            for j in range(debut, fin):
                if colonne == -1:
                    if tableau[j][0] <= pivot:
                        i += 1
                        tableau[i], tableau[j] = tableau[j], tableau[i]
                else:
                    if tableau[j][colonne] <= pivot:
                        i += 1
                        tableau[i], tableau[j] = tableau[j], tableau[i]
            
            # On place le pivot à sa position correcte
            tableau[i + 1], tableau[fin] = tableau[fin], tableau[i + 1]
            return i + 1
        
        def tri_rapide_recursif(debut, fin, colonne):
            """
            Fonction récursive qui trie la partie [debut, fin].
            """
            if debut < fin:
                # Partitionnement et récupération de l'indice du pivot
                pivot_index = partition(debut, fin, colonne)
                
                # Tri récursif de la partie gauche (avant le pivot)
                tri_rapide_recursif(debut, pivot_index - 1, colonne)
                
                # Tri récursif de la partie droite (après le pivot)
                tri_rapide_recursif(pivot_index + 1, fin, colonne)
        
        # Lancement du tri sur toute la table
        tri_rapide_recursif(0, len(tableau) - 1, colonne_tri)
    
    def tri_selection(self, colonne_tri=-1):
        """
        TRI PAR SÉLECTION (Selection Sort)
        ==================================
        
        PRINCIPE:
            On trouve le plus petit élément et on le place en première position,
            puis on trouve le deuxième plus petit et on le place en deuxième
            position, et ainsi de suite.
        
        FONCTIONNEMENT DÉTAILLÉ:
            1. On parcourt la table de la première à l'avant-dernière position
            2. On cherche l'indice du plus petit élément dans le reste du tableau
            3. On échange l'élément courant avec le plus petit trouvé
            4. On recommence avec la position suivante
        
        COMPLEXITÉ:
            - Dans tous les cas: O(n²)
            - Mémoire: O(1) (tri en place)
            - Avantage: nombre d'échanges minimal
        
        Paramètres:
            colonne_tri (int): Colonne utilisée pour la comparaison
        """
        tableau = self.table
        n = len(tableau)
        
        # On parcourt chaque position où placer le prochain minimum
        for i in range(n):
            min_idx = i  # On suppose que l'élément courant est le minimum
            
            # On cherche le minimum dans le reste du tableau
            for j in range(i + 1, n):
                if colonne_tri == -1:
                    if tableau[j][0] < tableau[min_idx][0]:
                        min_idx = j
                else:
                    if tableau[j][colonne_tri] < tableau[min_idx][colonne_tri]:
                        min_idx = j
            
            # Si on a trouvé un élément plus petit, on l'échange
            if min_idx != i:
                tableau[i], tableau[min_idx] = tableau[min_idx], tableau[i]
    
    def tri_insertion(self, colonne_tri=-1):
        """
        TRI PAR INSERTION (Insertion Sort)
        ==================================
        
        PRINCIPE:
            On construit le tableau trié un élément à la fois. On prend chaque
            élément et on l'insère à sa place dans la partie déjà triée.
        
        FONCTIONNEMENT DÉTAILLÉ:
            1. On considère le premier élément comme déjà trié
            2. On prend l'élément suivant (clé)
            3. On compare la clé avec les éléments de la partie triée
            4. On décale vers la droite tous les éléments plus grands que la clé
            5. On insère la clé à la place libérée
            6. On répète pour tous les éléments
        
        COMPLEXITÉ:
            - Dans le pire cas (table inversée): O(n²)
            - Dans le meilleur cas (déjà trié): O(n)
            - Mémoire: O(1) (tri en place)
            - Très efficace pour les tables presque triées
        
        Paramètres:
            colonne_tri (int): Colonne utilisée pour la comparaison
        """
        tableau = self.table
        n = len(tableau)
        
        # On commence à partir du deuxième élément
        for i in range(1, n):
            cle = tableau[i]  # Élément à insérer
            j = i - 1         # Indice du dernier élément de la partie triée
            
            if colonne_tri == -1:
                # On décale les éléments plus grands que la clé
                while j >= 0 and tableau[j][0] > cle[0]:
                    tableau[j + 1] = tableau[j]  # Décalage vers la droite
                    j -= 1
            else:
                while j >= 0 and tableau[j][colonne_tri] > cle[colonne_tri]:
                    tableau[j + 1] = tableau[j]
                    j -= 1
            
            # Insertion de la clé à sa place
            tableau[j + 1] = cle
    
    def tri_fusion(self, colonne_tri=-1):
        """
        TRI PAR FUSION (Merge Sort)
        ===========================
        
        PRINCIPE:
            Algorithme "diviser pour régner". On divise le tableau en deux
            moitiés, on trie récursivement chaque moitié, puis on fusionne
            les deux moitiés triées.
        
        FONCTIONNEMENT DÉTAILLÉ:
            1. Si le tableau a 0 ou 1 élément, il est déjà trié
            2. Sinon, on divise le tableau en deux parties égales
            3. On trie récursivement la partie gauche
            4. On trie récursivement la partie droite
            5. On fusionne les deux parties triées en une seule liste triée
        
        COMPLEXITÉ:
            - Dans tous les cas: O(n log n)
            - Mémoire: O(n) (nécessite une copie temporaire)
            - Avantage: stable et prévisible
        
        Paramètres:
            colonne_tri (int): Colonne utilisée pour la comparaison
        """
        
        def fusion(gauche, droite, colonne):
            """
            Fusionne deux listes triées en une seule liste triée.
            
            Paramètres:
                gauche (list): Première liste triée
                droite (list): Deuxième liste triée
                colonne (int): Colonne utilisée pour la comparaison
            
            Retourne:
                list: Liste fusionnée et triée
            """
            resultat = []
            i = j = 0
            
            # On compare les éléments des deux listes
            while i < len(gauche) and j < len(droite):
                if colonne == -1:
                    if gauche[i][0] <= droite[j][0]:
                        resultat.append(gauche[i])
                        i += 1
                    else:
                        resultat.append(droite[j])
                        j += 1
                else:
                    if gauche[i][colonne] <= droite[j][colonne]:
                        resultat.append(gauche[i])
                        i += 1
                    else:
                        resultat.append(droite[j])
                        j += 1
            
            # Ajout des éléments restants
            resultat.extend(gauche[i:])
            resultat.extend(droite[j:])
            
            return resultat
        
        def tri_fusion_recursif(tableau, colonne):
            """
            Fonction récursive qui trie une liste par fusion.
            
            Paramètres:
                tableau (list): Liste à trier
                colonne (int): Colonne utilisée pour la comparaison
            
            Retourne:
                list: Liste triée
            """
            # Cas de base: tableau vide ou à un seul élément
            if len(tableau) <= 1:
                return tableau
            
            # Division en deux parties
            milieu = len(tableau) // 2
            gauche = tri_fusion_recursif(tableau[:milieu], colonne)
            droite = tri_fusion_recursif(tableau[milieu:], colonne)
            
            # Fusion des deux parties triées
            return fusion(gauche, droite, colonne)
        
        # Lancement du tri sur toute la table
        self.table = tri_fusion_recursif(self.table, colonne_tri)
    
    # ==================== ALGORITHMES DE RECHERCHE ====================
    
    def recherche_lineaire(self, valeur, colonne_recherche=-1):
        """
        RECHERCHE LINÉAIRE (Linear Search)
        ==================================
        
        PRINCIPE:
            On parcourt tous les éléments un par un jusqu'à trouver la valeur
            recherchée. C'est la méthode la plus simple mais aussi la plus lente.
        
        FONCTIONNEMENT DÉTAILLÉ:
            1. On commence par le premier élément de la table
            2. On compare l'élément courant avec la valeur recherchée
            3. Si c'est égal, on retourne la position
            4. Sinon, on passe à l'élément suivant
            5. Si on arrive à la fin sans trouver, on retourne "non trouvé"
        
        COMPLEXITÉ:
            - Dans le meilleur cas: O(1) (élément trouvé au début)
            - Dans le pire cas: O(n) (élément en dernier ou absent)
            - Mémoire: O(1)
        
        Paramètres:
            valeur: Valeur à rechercher
            colonne_recherche (int): Colonne dans laquelle rechercher
                                     (-1 pour rechercher dans toutes les colonnes)
        
        Retourne:
            tuple: (position, nombre_de_comparaisons)
                   position: [ligne, colonne] ou None si non trouvé
        """
        comparaisons = 0
        
        # Parcours de toutes les lignes
        for i, ligne in enumerate(self.table):
            if colonne_recherche == -1:
                # Recherche dans toutes les colonnes de la ligne
                for j, elem in enumerate(ligne):
                    comparaisons += 1
                    if elem == valeur:
                        return [i, j], comparaisons
            else:
                # Recherche dans une colonne spécifique
                comparaisons += 1
                if ligne[colonne_recherche] == valeur:
                    return [i, colonne_recherche], comparaisons
        
        # Valeur non trouvée
        return None, comparaisons
    
    def recherche_binaire(self, valeur, colonne_recherche=0):
        """
        RECHERCHE BINAIRE (Binary Search)
        =================================
        
        PRINCIPE:
            Algorithme efficace pour les tableaux triés. On compare l'élément
            du milieu avec la valeur recherchée et on réduit l'intervalle
            de recherche de moitié à chaque étape.
        
        FONCTIONNEMENT DÉTAILLÉ:
            1. On définit un intervalle de recherche [gauche, droite]
            2. On prend l'élément du milieu de l'intervalle
            3. Si c'est égal à la valeur, on retourne la position
            4. Si la valeur est plus petite, on cherche dans la moitié gauche
            5. Si la valeur est plus grande, on cherche dans la moitié droite
            6. On répète jusqu'à trouver ou que l'intervalle soit vide
        
        ATTENTION:
            La table DOIT être triée sur la colonne de recherche avant d'utiliser
            cet algorithme. Sinon, le résultat sera incorrect.
        
        COMPLEXITÉ:
            - Dans tous les cas: O(log n)
            - Mémoire: O(1)
        
        Paramètres:
            valeur: Valeur à rechercher
            colonne_recherche (int): Colonne dans laquelle rechercher
        
        Retourne:
            tuple: (position, nombre_de_comparaisons)
                   position: [ligne, colonne] ou None si non trouvé
        """
        comparaisons = 0
        gauche = 0
        droite = len(self.table) - 1
        
        # Tant que l'intervalle n'est pas vide
        while gauche <= droite:
            milieu = (gauche + droite) // 2  # Élément du milieu
            comparaisons += 1
            
            valeur_milieu = self.table[milieu][colonne_recherche]
            
            if valeur_milieu == valeur:
                # Valeur trouvée
                return [milieu, colonne_recherche], comparaisons
            elif valeur_milieu < valeur:
                # Chercher dans la moitié droite
                gauche = milieu + 1
            else:
                # Chercher dans la moitié gauche
                droite = milieu - 1
        
        # Valeur non trouvée
        return None, comparaisons
    
    def recherche_dichotomique(self, valeur, colonne_recherche=0):
        """
        RECHERCHE PAR DICHOTOMIE (Dichotomous Search)
        =============================================
        
        PRINCIPE:
            La recherche par dichotomie est strictement identique à la recherche
            binaire. C'est le même algorithme, seul le nom change.
        
        ATTENTION:
            La table DOIT être triée sur la colonne de recherche avant utilisation.
        
        COMPLEXITÉ:
            - O(log n)
        
        Paramètres:
            valeur: Valeur à rechercher
            colonne_recherche (int): Colonne dans laquelle rechercher
        
        Retourne:
            tuple: (position, nombre_de_comparaisons)
        """
        return self.recherche_binaire(valeur, colonne_recherche)