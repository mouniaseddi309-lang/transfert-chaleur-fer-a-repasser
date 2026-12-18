# Projet : Transfert de chaleur dans une plaque de fer à repasser

## 1. Introduction
Ce projet porte sur l'étude du transfert thermique dans une plaque de fer à repasser à l'aide du langage Python.

## 2. Objectifs
- Calculer le flux thermique.
- Déterminer la température de la surface intérieure Tp1.
- Déterminer la température de la surface extérieure Tp2.
- Tracer le profil de température dans la plaque.

## 3. Données du problème
- Puissance : P = 1200 W
- Épaisseur : e = 0.005 m
- Surface : S = 0.03 m²
- Conductivité : λ = 15 W/m.K
- Température ambiante : T∞ = 20 °C
- Coefficient de convection : h = 80 W/m².K

## 4. Méthode de calcul
Le transfert thermique se fait par conduction dans la plaque et par convection à sa surface extérieure.

Flux thermique :
φ = P / S

Température extérieure :
Tp2 = T∞ + φ / h

Température intérieure :
Tp1 = Tp2 + (φ × e) / λ

## 5. Résultats
- Flux thermique : 40000 W/m²
- Tp1 = 533.33 °C
- Tp2 = 520 °C

## 6. Outils utilisés
- Python
- NumPy
- Matplotlib

## 7. Conclusion
Ce programme permet de calculer les températures des deux surfaces de la plaque et de représenter graphiquement le profil de température.
## 8. Profil de température

Voici le profil de température obtenu par Python :

![Profil de température](profil_temperature.png)

## 9. Résultats numériques

- Puissance : 1200 W
- Flux thermique : 40000 W/m²
- Température intérieure Tp1 : 533.33 °C
- Température extérieure Tp2 : 520 °C

## 10. Conclusion

La température diminue linéairement à travers la plaque.
Les résultats obtenus sont conformes au modèle théorique
du transfert thermique par conduction.
