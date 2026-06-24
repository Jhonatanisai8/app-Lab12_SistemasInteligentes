import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt

# 1. Definimos el rango del eje X (Temperatura). 
# La tabla usa valores desde -25 hasta 0. Le daremos un rango de -35 a 10 para que se vea completo.
T = np.arange(-35, 11, 0.1)

# 2. Construimos las funciones basados en la tabla.
# La función trapmf requiere 4 puntos: [inicio_subida, fin_subida(tope), inicio_bajada, fin_bajada]

# Para "Bajo": Viene plano en 1 desde atrás, y baja a 0 entre -25 y -10.
bajo = fuzz.trapmf(T, [-35, -35, -25, -10])

# Para "Adecuado": Sube entre -25 y -10, es plano hasta -5, y baja a 0 en 0.
adecuado = fuzz.trapmf(T, [-25, -10, -5, 0])

# Para "Alto": Sube entre -5 y 0, y se mantiene plano en 1 hacia adelante.
alto = fuzz.trapmf(T, [-5, 0, 11, 11])

# 3. Graficamos
plt.figure(figsize=(8, 4))
plt.plot(T, bajo, 'b', linewidth=2, label='Bajo')
plt.plot(T, adecuado, 'g', linewidth=2, label='Adecuado')
plt.plot(T, alto, 'r', linewidth=2, label='Alto')

# Detalles visuales para que quede como gráfica de ingeniería
plt.title('Funciones de Membresía: Temperatura (T)')
plt.ylabel('Grado de Membresía ($T_d$)')
plt.xlabel('Temperatura (°C)')
plt.legend()
plt.grid(True)
plt.show()