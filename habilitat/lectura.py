#librerias pertinentes
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Leer los datos
df = pd.read_csv("habilitat.csv")

# Reemplazar comas por puntos y convertir a numérico (solo en vocabulari)
df['Lectura'] = df['Lectura'].astype(str).str.replace(',', '.', regex=False)
df['Lectura'] = pd.to_numeric(df['Lectura'], errors='coerce')

# Eliminar valores vacíos
vocab_data = df['Lectura'].dropna()
max_value=int(vocab_data.max()+1)

# Crear histograma
plt.figure(figsize=(8, 5))
plt.hist(vocab_data, bins=range(0, max_value), rwidth=0.9)
plt.title('Histograma de resultats en "Lectura"')
plt.xlabel('Puntuació')
plt.ylabel("Número d'alumnes")
plt.xticks(range(0, max_value))
plt.tight_layout()
plt.show()