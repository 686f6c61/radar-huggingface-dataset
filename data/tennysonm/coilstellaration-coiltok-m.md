# TennysonM/coilstellaration-coiltok-m

## Resumen

CoilTok-M es un generador de bobinas (coilsets) para reactores de fusión de tipo stellarator, desarrollado por TennysonM y publicado bajo licencia MIT. Resuelve un problema de diseño inverso: dada una frontera de plasma y un vector de requisitos (número de periodos de campo, número de bobinas, distancias mínimas, curvatura y error de campo), produce directamente la geometría de las bobinas y sus corrientes en una sola pasada de red neuronal.

Técnicamente es un corrector "loop-free": un transformer de 6,25 millones de parámetros que genera una primera respuesta, evalúa su propio error en una rejilla gruesa (16 x 18 nodos) y aplica un único bloque de corrección sin iteraciones, sin optimizador ni operadores de control de flujo. Se distribuye como un único grafo ONNX de 9,92 MiB, con las matrices grandes almacenadas a 12 bits por valor y expandidas a float32 en la carga.

Su relevancia radica en que sustituye a un solver numérico iterativo (CoilNewton) por una inferencia de 1,6-1,8 ms por diseño en CPU, con una tasa de factibilidad estricta del 82 % en los conjuntos de validación internos, lo que lo hace viable para exploración masiva de diseños en pipelines de optimización de stellarators.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 bloques de atención, ancho 384, más 1 bloque de corrección) sobre tokens de bobina; grafo ONNX sin bucles |
| Parametros totales | 6,25 M entrenados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el contexto es el conjunto de bobinas y la frontera de plasma, no una secuencia de texto) |
| Tipos de cuantizacion | Pesos almacenados a 12 bits por valor, expandidos a float32 en la carga; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo numérico/geométrico, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX (un único archivo, 9,92 MiB) |

## Arquitectura y entrenamiento

El modelo trata cada bobina como un token. La entrada de cada token combina la frontera del plasma vista desde el ángulo toroidal de esa bobina, el vector de cuatro requisitos, el número de periodos de campo y el número de bobinas. Cuatro bloques transformer con atención entre bobinas producen una primera deformación de un círculo en el marco local de cada bobina y su corriente. Después, el grafo calcula sobre una rejilla gruesa de 16 x 18 nodos el error de campo alrededor de cada bobina, las distancias a la bobina siguiente, anterior y más cercana, la distancia al plasma y la curvatura a lo largo de cada bobina, todo relativo a su objetivo; esos números entran en un quinto bloque transformer que emite la corrección final de coeficientes y corrientes. No hay optimizador, gradiente, resolución lineal, selección de candidatos ni operadores `Loop`, `If` o `Scan`; solo operadores ONNX estándar. El grafo preprocesa los objetivos con factores multiplicativos (1,1845, 1, 0,927, 1) y potencias (0,8, 1, 1, 1) respecto a valores de referencia fijos (0,497, 0,905, 3,32, 0,0408).

El entrenamiento usó exclusivamente el split `train` del dataset CoilStellaration (12.314 fronteras con sus vectores de requisitos), con 702 fronteras reservadas para desarrollo y 704 para comprobación final. La pérdida se calcula a partir de las bobinas predichas tras ambas respuestas (error de campo, distancias bobina-bobina incluyendo pares e imágenes, distancia bobina-plasma y curvatura frente a los requisitos, con un pequeño margen) sobre rejillas desplazadas aleatoriamente. Durante el 60 % inicial del entrenamiento se añadió una destilación desde modelos propios: CoilTok-C (cuatro pasos de corrección) y el solver CoilNewton, usando sus respuestas donde pasaban la comprobación de entrenamiento. Se normalizó la orientación del ángulo poloidal (el 17 % de las fronteras lo tiene invertido) y se aplicó aumento de datos con mezclas de dos fronteras, pasos pequeños a lo largo de su diferencia y la simetría exacta de medio periodo en el 5 % de las muestras. Optimizador Muon + AdamW, 49.773 pasos de 4 x 1.024 muestras, 5,4 h en una RTX A5000 compartida, semilla 0; los pesos son la media móvil del último paso, sin selección de checkpoint.

## Capacidades

- Generación directa de geometrías de bobinas (deformación de círculo en marco local) y corrientes para un stellarator dado un vector de requisitos.
- Evaluación interna de su propia primera respuesta mediante métricas físicas calculadas en el grafo (error de campo, distancias, curvatura).
- Corrección en una sola pasada, sin iteración ni optimización numérica.
- Soporte de dos pistas con el mismo archivo ONNX: `fixed_shape` y `variable_shape`.
- Manejo de fronteras de plasma con orientación poloidal invertida mediante reescritura previa en el grafo.
- Inferencia en CPU con tiempos de milisegundos (1,6 ms fija / 1,8 ms variable en 8 hilos sobre un i5-13420H).
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión, tool calling ni agentes.

## Casos de uso

- Exploración masiva de diseños de stellarator: generar coilsets factibles para miles de fronteras de plasma en segundos, usando los 1,6-1,8 ms por diseño en CPU como filtro previo antes de validar con un solver físico completo.
- Inicialización de solvers numéricos: usar la salida de CoilTok-M como punto de partida para CoilNewton u otro optimizador, reduciendo el número de iteraciones necesarias al partir de una geometría con error de campo ya bajo.
- Optimización de la frontera de plasma: acoplar el modelo dentro de un bucle externo que modifique la frontera y consulte el coste de bobinas resultante, aprovechando que la inferencia es Loop-free y determinista.
- Filtrado de requisitos en pipelines de diseño: descartar rápidamente combinaciones de requisitos (loose/medium/tight) que el modelo no puede satisfacer, dado que los fallos restantes se concentran en error de campo con requisitos medium y tight.
- Despliegue en entornos sin GPU: servir el grafo ONNX en un portátil o nodo CPU para prototipado e investigación, al no requerir acelerador ni librerías de optimización.
- Integración en herramientas de diseño asistido: embeber el ONNX en una aplicación que permita al ingeniero introducir una frontera y obtener un coilset candidato en tiempo interactivo.
- Evaluación comparativa de arquitecturas: servir como referencia ligera (6,25 M de parámetros) frente a métodos iterativos en estudios de coste/calidad de coilsets.

## Benchmarks y rendimiento

Resultados locales del autor sobre fronteras de entrenamiento retenidas (no oficiales). Factibilidad estricta con scorer float32 y distancia al plasma de la frontera de entrada:

| Pista | loose | medium | tight | global | filas |
|---|---|---|---|---|---|
| fixed | 95,3 % | 81,0 % | 76,0 % | 84,0 % | 1.328 |
| variable | 96,6 % | 81,1 % | 68,5 % | 82,4 % | 4.058 |

Comprobación final del archivo acabado sobre las 704 fronteras retenidas restantes (8.078 filas), con las métricas del benchmark sobre los equilibrios almacenados:

| Pista | loose | medium | tight | global | puntuación media |
|---|---|---|---|---|---|
| fixed | 95,5 % | 72,9 % | 75,6 % | 82,0 % | 0,961 |
| variable | 97,2 % | 79,7 % | 71,2 % | 82,6 % | 0,956 |

Tiempo medio por diseño en 8 hilos: 1,6 ms (fixed) y 1,8 ms (variable) en un i5-13420H, dentro del bucle del leaderboard. La mayoría de los fallos restantes corresponden a error de campo con requisitos medium y tight.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en la práctica; el archivo pesa 9,92 MiB y los pesos se expanden a float32 en la carga (del orden de decenas de MiB en memoria).
- GPU recomendadas: no se especifican; el autor entrenó en una RTX A5000 compartida, pero la inferencia está pensada para CPU.
- Cabe en cualquier GPU consumer y en CPU de portátil (medido en un i5-13420H).
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: 1,6 ms (fixed) y 1,8 ms (variable) por diseño en 8 hilos de CPU; el grafo ejecuta unos 300 nodos por diseño.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Factibilidad (global, local) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilTok-M | 6,25 M | Corrector Loop-free, 1 paso de corrección | 82,0 % fixed / 82,6 % variable | MIT | ONNX en Hugging Face |
| CoilTok-C | no disponible | Red con 4 pasos de corrección | no disponible | no disponible | Hugging Face (TennysonM/coilstellaration-coiltok-c) |
| CoilNewton | no disponible | Solver numérico iterativo | no disponible | no disponible | Hugging Face (TennysonM/coilstellaration-coilnewton) |

No se dispone de datos de benchmarks de CoilTok-C ni de CoilNewton en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Los resultados de factibilidad son locales y no oficiales; no proceden del leaderboard público.
- Los fallos restantes se concentran en el error de campo con requisitos medium y tight, donde la factibilidad baja hasta el 72,9 % (fixed) y el 71,2 % (variable).
- En la comprobación final, una frontera (14 filas) tiene la misma forma que una frontera de entrenamiento, lo que puede inflar ligeramente las métricas.
- El modelo se entrenó solo con el split `train` de CoilStellaration; su generalización a fronteras fuera de esa distribución no está caracterizada.
- Decisiones de diseño (arquitectura, pérdida, márgenes) se probaron primero en redes anteriores entrenadas con otras fronteras de ConStellaration, aunque los pesos de este modelo parten de valores aleatorios.
- Los resultados públicos del leaderboard de otras entradas eran conocidos durante el desarrollo, lo que introduce un posible sesgo de selección.
- Licencia MIT: permite uso comercial y modificación con atribución; no se documentan restricciones adicionales.
- No es un modelo de lenguaje: no debe evaluarse ni desplegarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coiltok-m
- CoilTok-C: https://huggingface.co/TennysonM/coilstellaration-coiltok-c
- CoilNewton: https://huggingface.co/TennysonM/coilstellaration-coilnewton
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
