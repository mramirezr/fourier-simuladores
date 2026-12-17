# Laboratorio de Fourier: simuladores interactivos

Material complementario del libro **Señales, series y transformada de Fourier para ingeniería**,
de Mario Alberto Ramírez Reyna (Universidad Autónoma Metropolitana, Unidad Lerma).

Reúne 28 simuladores, al menos uno por capítulo, numerados por el capítulo del libro al que corresponden.
Cada uno parte de un ejemplo del libro: el lector comprueba primero sus resultados y después cambia los
parámetros con controles deslizantes. Incluye además los programas en Python que generan las 124 figuras del libro.

## Cómo usarlo

**En el navegador, sin instalar nada:** https://mramirezr.github.io/fourier-simuladores/
(la galería de figuras está en https://mramirezr.github.io/fourier-simuladores/figuras/).
Para abrir un simulador concreto, agregue su identificador a la dirección, por ejemplo `#gibbs`.

**En Google Colab:** abra
`https://colab.research.google.com/github/mramirezr/fourier-simuladores/blob/main/simuladores/Simuladores_Fourier.ipynb`,
ejecute la celda de preparación y después la del simulador que quiera.

**En su computadora:**

```
pip install -r requirements.txt
jupyter notebook simuladores/Simuladores_Fourier.ipynb
```

## Simuladores

| Núm. | Tema | En la web |
|---|---|---|
| 1.1 | Periodicidad de una suma de senoidales | `#periodicidad` |
| 1.2 | Partes par e impar de una señal | `#parimpar` |
| 2.1 | Mejor aproximación con funciones base | `#proyeccion` |
| 2.2 | Ortogonalidad de senos y cosenos | `#ortogonalidad` |
| 3.1 | Fenómeno de Gibbs | `#gibbs` |
| 3.2 | Serie trigonométrica de varias señales | `#serie` |
| 4.1 | Frecuencias positivas y negativas | `#fasores` |
| 4.2 | De la forma trigonométrica a la exponencial | `#coeficientes` |
| 5.1 | Espectro de un tren de pulsos | `#pulsos` |
| 5.2 | Misma magnitud, distinta fase | `#fase` |
| 5.3 | Decaimiento de los coeficientes | `#decaimiento` |
| 6.1 | De la serie a la transformada | `#serie-transformada` |
| 6.2 | Duración y ancho de banda | `#duracion` |
| 7.1 | Explorador de pares de transformada | `#pares` |
| 7.2 | El impulso como límite | `#impulso` |
| 8.1 | Desplazamiento y escalamiento | `#desplazamiento` |
| 8.2 | Modulación por coseno | `#modulacion` |
| 9.1 | Convolución por intervalos | `#convolucion` |
| 9.2 | Respuesta en frecuencia de un circuito RC | `#rc` |
| 9.3 | Canal con eco | `#eco` |
| 10.1 | Diseño de un filtro de Butterworth | `#butterworth` |
| 10.2 | Truncamiento y ventanas | `#ventanas` |
| 11.1 | Modulación AM con un tono | `#am` |
| 11.2 | Demodulación coherente | `#demodulacion` |
| 12.1 | Muestreo y aliasing | `#aliasing` |
| 12.2 | Réplicas del espectro muestreado | `#replicas` |
| 12.3 | Muestreo natural y de cresta plana | `#apertura` |
| A.1 | Operaciones con números complejos | `#complejos` |

## Contenido

```
simuladores/Simuladores_Fourier.ipynb   cuaderno de Jupyter con los 28 simuladores (numpy, matplotlib, ipywidgets)
docs/index.html                         versión web de los simuladores (un solo archivo, funciona sin conexión)
docs/figuras/                           galería con las 124 figuras del libro y sus leyendas
figuras/                                programas en Python que generan las figuras del libro
```

## Figuras del libro

La carpeta `figuras` tiene un programa por capítulo (`figuras_cap01.py` a `figuras_cap12.py`), uno para el
Apéndice A (`figuras_apA.py`) y el estilo gráfico común (`estilo_libro.py`). Solo necesitan `numpy` y
`matplotlib`. Para generar las figuras de un capítulo:

```
cd figuras
python3 figuras_cap03.py
```

Las figuras se guardan en PDF y PNG en la carpeta `figuras/salida`.

## Cómo citar

Ramírez Reyna, M. A. (2026). *Laboratorio de Fourier: simuladores interactivos para el libro Señales,
series y transformada de Fourier para ingeniería* (versión 1.2.0) [Software]. Zenodo.
https://doi.org/10.5281/zenodo.25351120

Los datos de cita también están en `CITATION.cff`.

## Licencia

- Código (simuladores en Python y JavaScript, y programas de las figuras): licencia MIT, archivo `LICENSE`.
- Textos explicativos y leyendas: Creative Commons Atribución 4.0 Internacional, archivo `LICENSE-CONTENIDO.md`.
