# TennysonM/coilstellaration-coillean

## Resumen

CoilLean es una red neuronal feed-forward muy compacta (1.626.622 parámetros entrenados, 1.656.637 almacenados) desarrollada por TennysonM para el diseño de bobinas de stellarators dentro del benchmark CoilStellaration. Su objetivo es resolver en un único pase directo la generación de conjuntos de bobinas que cumplan simultáneamente requisitos de error de campo, distancia bobina-bobina, distancia bobina-plasma y curvatura, para las 17 formas de stellarator del dataset.

El modelo se distribuye como un único fichero ONNX de 6,32 MiB en float32 con 36 nodos en el grafo, sin optimizador interno, sin simulación de campo y sin estructuras de control (`Loop`, `If`, `Scan`). Está diseñado para latencias por debajo de 0,3 ms por diseño en CPU, lo que lo sitúa como una alternativa de inferencia ultrarrápida frente a modelos más grandes de la misma familia (CoilTok-XS, CoilTok-S).

Es relevante porque demuestra que una red de ~1,6 M de parámetros puede alcanzar una tasa de factibilidad del 65 % en los conjuntos de validación locales del benchmark, con un coste computacional mínimo, lo que permite explorar grandes espacios de diseño de bobinas en bucles de optimización o búsqueda masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feed-forward (MLP con bloques residuales), grafo ONNX de 36 nodos |
| Parametros totales | 1.626.622 entrenados (1.656.637 almacenados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (distribuido en float32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (float32, 6,32 MiB) |

## Arquitectura y entrenamiento

La arquitectura es una red feed-forward de un solo pase con 36 nodos en el grafo ONNX. El boundary del plasma se normaliza a una codificación única (invirtiendo el ángulo poloidal cuando el signo de sum m r_mn z_mn lo indica) y se proyecta mediante una matriz a un vector de 384 dimensiones que incorpora los 90 coeficientes de Fourier del boundary y cuatro potencias de los requisitos (curvatura y error de campo entran como inversa y como potencia 0,15). Cada bobina k de una forma multiplica ese vector por su propia fila de gates (384 números por bobina y forma, que codifican rotación y posición del eje). A continuación se aplican tres bloques residuales (384 → 624 GELU → 384) con pesos compartidos entre bobinas, y una matriz final produce los coeficientes de Fourier de la bobina (siete armónicos por coordenada) y su corriente.

El entrenamiento usó únicamente el split `train` de CoilStellaration (12.314 boundaries con sus vectores de requisitos; 702 boundaries reservados para desarrollo y 704 para comprobación final). La pérdida se calcula sobre las bobinas predichas (error de campo, distancia bobina-bobina incluyendo imágenes, distancia bobina-plasma y curvatura frente a los requisitos, con un pequeño margen, sobre rejillas desplazadas aleatoriamente). Durante el 60 % inicial del entrenamiento se añadió un término de destilación hacia dos profesores: las salidas del optimizador CoilNewton v2 para las filas de `train` y las de CoilTok-C para 4 millones de boundaries mezclados y perturbados. Se aplicó aumento de datos mediante mezclas de dos boundaries y pasos pequeños a lo largo de su diferencia. El optimizador fue Muon + AdamW, 106.988 pasos de 4 × 1.024 muestras en una RTX A5000 compartida (6,0 h), semilla 0. Los bloques residuales partieron de 768 unidades ocultas y, tras unas 18.000 iteraciones, se podaron las 144 menos usadas de cada bloque.

## Capacidades

- Predicción directa de conjuntos de bobinas (coeficientes de Fourier y corriente) para las 17 formas de stellarator del benchmark CoilStellaration, en un único pase.
- Cobertura simultánea de los tracks `fixed_shape` y `variable_shape` con el mismo fichero ONNX.
- Evaluación de requisitos de diseño: error de campo, distancia bobina-bobina (incluyendo imágenes), distancia bobina-plasma y curvatura.
- Normalización automática del boundary (detección de orientación poloidal mediante el signo de sum m r_mn z_mn).
- Inferencia en CPU con latencia inferior a 0,3 ms por diseño (0,12 ms medidos en 8 hilos de EPYC 9655P).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Exploración masiva de diseños de bobinas: al tardar 0,12 ms por diseño en CPU, el modelo permite evaluar millones de configuraciones de boundary y requisitos en minutos, filtrando candidatos antes de pasar a simulaciones de campo costosas.
- Inicialización de optimizadores iterativos: las bobinas predichas pueden servir como punto de partida para optimizadores como CoilNewton, reduciendo el número de iteraciones necesarias para converger a una solución factible.
- Filtrado previo en pipelines de diseño de stellarators: el modelo actúa como un filtro rápido que descarta boundaries con baja probabilidad de admitir un coilset factible antes de lanzar simulaciones físicas.
- Evaluación de sensibilidad a requisitos: al incorporar los requisitos como entradas (espaciado, holgura, curvatura, error de campo), se pueden barrer rangos de requisitos para estudiar la frontera de factibilidad de una forma dada.
- Integración en herramientas de diseño asistido: el fichero ONNX de 6,32 MiB puede embeberse en aplicaciones de escritorio o web (vía ONNX Runtime) para ofrecer sugerencias de bobinas en tiempo real durante la edición de un boundary.
- Generación de datos sintéticos para entrenamiento: las salidas del modelo pueden usarse como propuestas iniciales en la generación de datasets de bobinas factibles para entrenar modelos mayores.
- Prototipado en entornos con recursos limitados: al caber en CPU y no requerir GPU, permite experimentar con el benchmark CoilStellaration en portátiles o contenedores sin acelerador.

## Benchmarks y rendimiento

Resultados locales sobre 704 boundaries reservados del split `train` (8.078 filas), evaluados con las métricas del benchmark sobre los equilibrios almacenados (error estándar sobre boundaries: 0,019 en fixed, 0,013 en variable). En 540 de esas filas se ejecutó además el código de evaluación oficial del leaderboard, con el mismo veredicto en las 540.

| Track | loose | medium | tight | all | mean score |
|---|---|---|---|---|---|
| fixed (2.641 filas) | 0,943 | 0,511 | 0,451 | 0,649 | 0,876 |
| variable (8.078 filas) | 0,952 | 0,619 | 0,388 | 0,650 | 0,870 |

Desglose de fallos: error de campo en el 33 % de las filas, distancia bobina-bobina en el 7 %, distancia bobina-plasma en el 6 % y curvatura en el 3 %.

Tiempo medio por diseño (8 hilos, cada llamada una fila distinta): 0,12 ms en CPU cloud (8 núcleos virtuales de EPYC 9655P). En la misma máquina, CoilTok-XS tarda 0,17-0,18 ms (0,25 ms en la máquina del leaderboard) y CoilTok-S 0,50 ms (0,60-0,65 ms allí).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el fichero ONNX ocupa 6,32 MiB en float32 y la inferencia se ejecuta en CPU.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. Cualquier GPU con ONNX Runtime funcionaría, pero no aporta ventaja frente a la latencia ya obtenida en CPU.
- Cabe en cualquier equipo consumer: sí, en CPU sin acelerador; el requisito es únicamente disponer de ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integración directa del grafo ONNX en aplicaciones Python/C++/C#, o exportación a otros runtimes compatibles con ONNX.
- Latencia y throughput estimados: 0,12 ms por diseño en 8 hilos de EPYC 9655P; el autor indica que el coste a esta escala lo determinan el número de nodos del grafo (36) y los bytes de los pesos, no la aritmética.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Latencia por diseño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilLean | 1.626.622 entrenados | ONNX, 6,32 MiB | 0,12 ms (EPYC 9655P, 8 hilos) | MIT | Hugging Face |
| CoilTok-XS | no disponible | no disponible | 0,17-0,18 ms (misma máquina); 0,25 ms en leaderboard | no disponible | Hugging Face |
| CoilTok-S | no disponible | no disponible | 0,50 ms (misma máquina); 0,60-0,65 ms en leaderboard | no disponible | Hugging Face |

Los datos de parámetros, formato y licencia de CoilTok-XS y CoilTok-S no están disponibles en la información proporcionada. CoilNewton v2 y CoilTok-C se mencionan como profesores durante el entrenamiento, pero no se ofrecen sus especificaciones comparativas.

## Limitaciones y advertencias

- Tasa de factibilidad del 65 % en los conjuntos de validación locales; el 33 % de los fallos corresponden a error de campo, por lo que las predicciones no son soluciones factibles garantizadas.
- Los resultados son locales sobre boundaries reservados del split `train`, no resultados oficiales del leaderboard; solo 540 filas se verificaron con el código oficial.
- El modelo está especializado en las 17 formas de stellarator del dataset CoilStellaration; no generaliza a otras geometrías fuera de esa distribución.
- No es un modelo de lenguaje: no soporta texto, código, visión ni tool calling.
- Riesgo de alucinación en el sentido de predecir coil sets que no cumplen los requisitos físicos; se recomienda validar con simulación de campo antes de usar en producción.
- La licencia MIT permite uso comercial, pero el modelo depende del dataset CoilStellaration, cuyas condiciones de uso deben verificarse por separado.
- El autor declara que se conocían resultados públicos del leaderboard de otras entradas durante el desarrollo y que el tamaño de la red se eligió teniendo en cuenta sus tiempos, lo que puede introducir sesgo de selección.
- Partes del diseño (la pérdida y sus márgenes) se probaron primero en redes anteriores entrenadas con otros boundaries de ConStellaration (con eval y duplicados cercanos eliminados); esas redes no forman parte de este modelo y sus pesos partieron de valores aleatorios.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coillean
- CoilNewton v2: https://huggingface.co/TennysonM/coilstellaration-coilnewton
- CoilTok-C: https://huggingface.co/TennysonM/coilstellaration-coiltok-c
- CoilTok-XS: https://huggingface.co/TennysonM/coilstellaration-coiltok-xs
- CoilTok-S: https://huggingface.co/TennysonM/coilstellaration-coiltok-s
