
import numpy as np
import matplotlib.pyplot as plt

# Donnees
P = 1200
e = 0.005
S = 0.03
lam = 15
T_inf = 20
h = 80

# Calcul du flux thermique
phi = P / S

# Temperature surface exterieure
Tp2 = T_inf + phi / h

# Temperature surface interieure
Tp1 = Tp2 + (phi * e) / lam

# Affichage des resultats
print("Flux thermique =", phi, "W/m2")
print("Tp1 =", round(Tp1, 2), "°C")
print("Tp2 =", round(Tp2, 2), "°C")

# Profil de temperature
x = np.linspace(0, e, 100)
T = Tp1 - (phi / lam) * x

plt.plot(x * 1000, T)
plt.xlabel("Epaisseur (mm)")
plt.ylabel("Temperature (°C)")
plt.title("Profil de temperature")
plt.grid()
plt.savefig("profil_temperature.png")
plt.show()
