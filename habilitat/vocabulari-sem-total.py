import pandas as pd
import matplotlib.pyplot as plt

# Leer datos
df = pd.read_csv("habilitat.csv")

# Limpiar columnas: cambiar comas por puntos y convertir a numérico
for col in ['Vocabulari sem.1', 'Vocabulari sem.2']:
    df[col] = df[col].astype(str).str.replace(',', '.', regex=False)
    df[col] = pd.to_numeric(df[col], errors='coerce')

# Crear columna de suma
df['vocabulari_total'] = df['Vocabulari sem.1'] + df['Vocabulari sem.2']

# Calcular el máximo valor para ajustar el histograma
max_val = int(df['vocabulari_total'].max()) + 2  # sumamos 1 para incluir el máximo exacto

# Graficar histograma ajustado al máximo
plt.figure(figsize=(8, 5))
df['vocabulari_total'].dropna().plot(kind='hist', bins=range(0, max_val + 1), rwidth=0.8)

# Personalizar
plt.title('Histograma de Vocabulari total (sem.1 + sem.2)')
plt.xlabel('Puntuación total')
plt.ylabel('Número de alumnos')
plt.xticks(range(0, max_val + 1))
plt.tight_layout()
plt.show()
