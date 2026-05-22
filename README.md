# Analisis ELC

Repositorio con scripts de analisis y visualizacion de resultados ELC. Los datos se organizan en dos bloques:

- `comprensio`: pruebas de vocabulari, inferencial, visual, problemes de plantejament y problemes de calcul.
- `habilitat`: pruebas de vocabulari, lectura, lectura pseudo, temps pseudo e habilitat fonologica.

Los scripts leen los archivos CSV incluidos en cada carpeta y generan graficos con `matplotlib`.

## Estructura

```text
.
├── comprensio/
│   ├── comprensio.csv
│   ├── alumne-per-alumne.py
│   ├── comparacio.py
│   └── *.py
└── habilitat/
    ├── habilitat.csv
    ├── alumne-per-alumne.py
    └── *.py
```

## Requisitos

- Python 3
- pandas
- numpy
- matplotlib
- seaborn

Instalacion recomendada:

```bash
python -m venv .venv
source .venv/bin/activate
pip install pandas numpy matplotlib seaborn
```

## Uso

Ejecuta cada script desde la carpeta donde esta su CSV, porque los archivos se cargan con rutas relativas.

Ejemplos para comprension:

```bash
cd comprensio
python vocabulari.py
python inferencia.py
python visual.py
python problemes-plantejament.py
python problemes-calcul.py
python comparacio.py
python alumne-per-alumne.py
```

Ejemplos para habilidad:

```bash
cd habilitat
python vocabulari-sem1.py
python vocabulari-sem2.py
python vocabulari-sem-total.py
python vocabulari-fono.py
python lectura.py
python lectura-pseudo.py
python temps-pseudo.py
python habilitat-fono.py
python alumne-per-alumne.py
```

Cada script abre una ventana con el grafico generado.

## Datos

Los CSV contienen una fila por alumno identificada por `codi`. Algunos scripts de comparacion por alumno esperan una fila con `codi` igual a `MITJANES`, que se usa como referencia de medias.

## Notas

- Los valores decimales con coma se convierten a punto antes de transformarlos a valores numericos.
- Las filas vacias o valores no numericos se ignoran en los histogramas.
