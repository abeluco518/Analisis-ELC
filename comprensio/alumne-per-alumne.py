import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# Cargar datos
df = pd.read_csv("comprensio.csv", sep=',')

# Extraer medias y convertir a números
mean_row = df[df['codi'] == 'MITJANES'].iloc[0].drop('codi')
mean_row = mean_row.str.replace(',', '.').astype(float)

# Quitar fila de medias y convertir puntuaciones a números
df_clean = df[df['codi'] != 'MITJANES'].copy()
df_clean.iloc[:, 1:] = df_clean.iloc[:, 1:].apply(pd.to_numeric, errors='coerce')

# Crear carpeta para guardar gráficos
output_dir = "graficas_alumnes_comprensio"
os.makedirs(output_dir, exist_ok=True)

# Categorías (nombres de las columnas, sin 'codi')
categories = list(mean_row.index)
N = len(categories)
x = np.arange(N)  # posiciones en eje x

# Bucle para cada alumno
for _, row in df_clean.iterrows():
    codi = row['codi']
    values = row.drop('codi').values.astype(float)

    # Ignorar alumnos sin datos
    if np.isnan(values).all():
        continue

    mean_values = mean_row.values

    # Crear gráfico de barras
    fig, ax = plt.subplots(figsize=(8, 5))
    bars = ax.bar(x, values, color='skyblue', label=f'Alumne {codi}')

    # Añadir puntos de la media
    ax.plot(x, mean_values, 'ro', label='Mitjanes')
    # Unir puntos de la media con línea discontinua
    ax.plot(x, mean_values, 'r--')

    # Configurar etiquetas x
    ax.set_xticks(x)
    ax.set_xticklabels(categories, rotation=45, ha='right', fontsize=9)
    ax.set_title(f"Gràfic de barres: {codi}", fontsize=14)
    ax.legend()

    plt.tight_layout()
    filepath = os.path.join(output_dir, f"{codi}.png")
    plt.savefig(filepath)
    plt.close()
