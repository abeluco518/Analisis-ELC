#librerias pertinentes
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Leer los datos
df = pd.read_csv("habilitat.csv")

# Reemplazar comas por puntos y convertir a numérico (solo en vocabulari)
df['Vocabulari sem.1'] = df['Vocabulari sem.1'].astype(str).str.replace(',', '.', regex=False)
df['Vocabulari sem.1'] = pd.to_numeric(df['Vocabulari sem.1'], errors='coerce')

# Eliminar valores vacíos
vocab_data = df['Vocabulari sem.1'].dropna()
max_value=int(vocab_data.max()+2)

# Crear histograma
plt.figure(figsize=(8, 5))
plt.hist(vocab_data, bins=range(0, max_value), rwidth=0.9)
plt.title('Histograma de resultats en "Vocabulari sem.1"')
plt.xlabel('Puntuació')
plt.ylabel("Número d'alumnes")
plt.xticks(range(0, max_value))
plt.tight_layout()
plt.show()