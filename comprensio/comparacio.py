import pandas as pd
import matplotlib.pyplot as plt

# Leer los datos
df = pd.read_csv("comprensio.csv")

# Limpiar columna 'vocabulari'
df['vocabulari'] = df['vocabulari'].astype(str).str.replace(',', '.', regex=False)
df['vocabulari'] = pd.to_numeric(df['vocabulari'], errors='coerce')

# Filtrar por código que empieza por 1001
grupo_1001 = df[df['codi'].astype(str).str.startswith('1001')]['vocabulari'].dropna()

# Calcular medias
media_total = df['vocabulari'].mean(skipna=True)
media_1001 = grupo_1001.mean()

# Crear gráfico de barras
plt.figure(figsize=(6, 5))
plt.bar(['Media total', 'Media 1001'], [media_total, media_1001], color=['gray', 'blue'])

# Etiquetas y título
plt.ylabel('Media de vocabulari')
plt.title('Comparación de medias: total vs códigos 1001')
plt.ylim(0, 13)  # ajusta según el rango de puntuaciones

plt.tight_layout()
plt.show()
