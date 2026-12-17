# Laboratorio de Fourier: simuladores interactivos

Material complementario del libro **Señales, series y transformada de Fourier para ingeniería**,
de Mario Alberto Ramírez Reyna (Universidad Autónoma Metropolitana, Unidad Lerma).

Cada simulador reproduce un fenómeno del libro con controles deslizantes, para que el lector pueda
cambiar los parámetros y comprobar por su cuenta los resultados del texto.

| Sección | Fenómeno | Capítulo del libro | Qué permite comprobar |
|---|---|---|---|
| 1 | Fenómeno de Gibbs | 3 | Tabla 3.1: el pico se queda en 1.179 (8.95 % del salto); suma de Fejér |
| 2 | Espectro de un tren de pulsos | 4 y 5 | Separación de líneas y envolvente; Ejemplo 5.5: cerca del 90 % de la potencia en el lóbulo principal |
| 3 | Convolución por intervalos | 9 (Sección 9.4) | Ejemplo 9.1 (pulso en un circuito RC) y convolución de dos pulsos |
| 4 | Muestreo y aliasing | 12 | Frecuencia aparente y plegado; Ejemplo 12.2 |

## Cómo usarlo

**En el navegador, sin instalar nada:** abra la versión web en
`https://USUARIO.github.io/fourier-simuladores/`.

**En Google Colab:** abra
`https://colab.research.google.com/github/USUARIO/fourier-simuladores/blob/main/simuladores/Simuladores_Fourier.ipynb`
y ejecute todas las celdas (menú *Entorno de ejecución → Ejecutar todas*).

**En su computadora:**

```
pip install -r requirements.txt
jupyter notebook simuladores/Simuladores_Fourier.ipynb
```

## Contenido

```
simuladores/Simuladores_Fourier.ipynb   cuaderno de Jupyter (Python: numpy, matplotlib, ipywidgets)
docs/index.html                         versión web (un solo archivo, funciona sin conexión)
```

## Cómo citar

Ramírez Reyna, M. A. (2026). *Laboratorio de Fourier: simuladores interactivos para el libro Señales,
series y transformada de Fourier para ingeniería* (versión 1.0.0) [Software]. Zenodo.
https://doi.org/DOI-PENDIENTE

Los datos de cita también están en `CITATION.cff`.

## Licencia

- Código (celdas de Python y JavaScript): licencia MIT, archivo `LICENSE`.
- Textos explicativos: Creative Commons Atribución 4.0 Internacional, archivo `LICENSE-CONTENIDO.md`.
