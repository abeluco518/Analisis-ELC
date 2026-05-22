#librerias pertinentes
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# Leer los datos
df = pd.read_csv("comprensio.csv")

# Reemplazar comas por puntos y convertir a numérico (solo en vocabulari)
df['problemes plantejament'] = df['problemes plantejament'].astype(str).str.replace(',', '.', regex=False)
df['problemes plantejament'] = pd.to_numeric(df['problemes plantejament'], errors='coerce')

# Eliminar valores vacíos
vocab_data = df['problemes plantejament'].dropna()
max_value=int(vocab_data.max()+2)

# Crear histograma
plt.figure(figsize=(8, 5))
plt.hist(vocab_data, bins=range(0, max_value), rwidth=0.8)
plt.title('Histograma de resultats en "problemes plantejament"')
plt.xlabel('Puntuació')
plt.ylabel("Número d'alumnes")
plt.xticks(range(0, max_value))
plt.tight_layout()
plt.show()