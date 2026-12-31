# Boîte à outils de gestion commerciale
# Projet Git & GitHub - Partie 1 (Syrine Bouguerra)

def calculer_marge(prix_vente, cout_achat):
    """Calcule la marge commerciale et le taux de marge."""
    marge = prix_vente - cout_achat
    taux_marge = (marge / cout_achat) * 100 if cout_achat != 0 else 0
    return marge, round(taux_marge, 2)


def calculer_tva(montant_ht, taux_tva=19.0):

    """Calcule le montant de la TVA et le prix TTC (par défaut 19% en Tunisie)."""
    tva = montant_ht * (taux_tva / 100)
    ttc = montant_ht + tva
    return round(tva, 3), round(ttc, 3)

def calculer_interets(capital, taux_annuel, duree_annees):
    """Calcule les intérêts simples et le capital final."""
    interets = capital * (taux_annuel / 100) * duree_annees
    capital_final = capital + interets
    return round(interets, 3), round(capital_final, 3)

def calculer_total_ventes(liste_ventes):
    """Calcule le total et la moyenne d'une liste de ventes."""
    total = sum(liste_ventes)
    moyenne = total / len(liste_ventes) if liste_ventes else 0
    return round(total, 3), round(moyenne, 3)

if __name__ == __"main"__:
    print("=== Boîte à outils de gestion commerciale (v2.0) ===")
    m, tm = calculer_marge(150, 100)
    print(f"Marge : {m} DT (Taux : {tm}%)")
    
    tva, ttc = calculer_tva(100)
    print(f"TVA (19%) : {tva} DT | TTC : {ttc} DT")
    
    interets, cap_final = calculer_interets(1000, 7.5, 2)
    print(f"Intérêts : {interets} DT | Capital final : {cap_final} DT")
    
    ventes = [250.5, 400.0, 120.75, 890.0]
    total, moy = calculer_total_ventes(ventes)
    print(f"Total des ventes : {total} DT | Moyenne : {moy} DT")
