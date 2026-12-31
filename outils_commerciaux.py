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

if __name__ == __"main__":
    print("=== Boîte à outils de gestion commerciale (v1.0) ===")
    m, tm = calculer_marge(150, 100)
    print(f"Marge : {m} DT (Taux : {tm}%)")
    tva, ttc = calculer_tva(100)
    print(f"TVA (19%) : {tva} DT | TTC : {ttc} DT")
