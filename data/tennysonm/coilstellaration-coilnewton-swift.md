# TennysonM/coilstellaration-coilnewton-swift

## Resumen

CoilNewton-Swift es un optimizador desplegado como grafo ONNX (unrolled, sin nodos `Loop` ni `Scan`) para el diseño de bobinas de stellarator dentro del marco CoilStellaration. Lo publica el usuario TennysonM bajo licencia MIT y se apoya en el dataset `proxima-fusion/coilstellaration`. No es un modelo de lenguaje ni una red de una sola pasada: combina una red pequeña que propone un conjunto de bobinas, clasificadores que deciden qué diseños requieren verificación adicional y pasos de mínimos cuadrados que corrigen las bobinas de los demás.

Su relevancia radica en la eficiencia: es el sucesor rápido de CoilNewton-Lite, con una precisión aproximadamente igual en la mitad del tiempo (ratio medido de 0,51 ± 0,01 frente a CoilNewton-Lite en `fixed_shape` y 0,52 ± 0,015 en `variable_shape`, con medias de 1,65 y 1,83 ms por diseño en un Intel i5-13420H). Un único archivo ONNX de 7,17 MiB cubre tanto la pista `fixed_shape` como `variable_shape`, con 4.703.383 valores almacenados según el recuento del leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual (forma de CoilLean-L: capa de entrada para frontera, requisitos y forma, más cuatro bloques residuales por bobina) con clasificadores auxiliares y capa de optimizador con pasos de mínimos cuadrados; grafo ONNX unrolled sin `Loop` ni `Scan` |
| Parametros totales | 4.703.383 valores almacenados (recuento del leaderboard) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | Ocho matrices grandes almacenadas en 8 bits con bloques de 128 valores; tablas del solver almacenadas en su forma más económica y expandidas al cargar |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (archivo único de 7,17 MiB) |

## Arquitectura y entrenamiento

El grafo tiene cinco etapas. Primero, una pasada de una red con la forma de CoilLean-L cuyos pesos son la media de las redes de CoilLean-L y CoilNewton-Lite, con las ocho matrices grandes en 8 bits (bloques de 128 valores); después solo se reajustó la última capa sobre 33.000 entradas generadas a partir de fronteras de `train`, con los cuatro límites linealizados alrededor de las bobinas de la red de 8 bits. En solitario, esta red cumple los cuatro requisitos en el 73 % de las filas de desarrollo retenidas. Segundo, un clasificador de 256 unidades ocultas lee el último estado oculto y los cuatro requisitos para estimar si las bobinas ya son factibles; se entrenó con 500.018 entradas generadas con etiquetas exactas y hay un límite por forma de bobina. El 51,3 % de las filas más seguras salen sin ninguna comprobación.

Las etapas restantes aplican verificación y corrección. La comprobación («look») suma el campo de cada bobina sobre sus propios objetivos (ventana de planos alrededor y rejilla gruesa para el resto del toro), lo pliega en medio período y lo interpola en un mapa fino comparado con la normal a la superficie; distancias entre bobinas vecinas, al plasma y curvatura se obtienen de puntos a lo largo de las bobinas. Esos valores tienen una precisión de en torno al 1 % (el 99 % de los diseños dentro de 4 a 6 % para el campo), por lo que todo límite cercano (3,5 % distancia entre bobinas, 2 % distancia al plasma, 10 % campo) se mide de nuevo con fórmulas exactas. El paso económico se repite hasta cuatro veces: una fila lineal por cada máximo del error de campo, por los puntos más cercanos de bobinas vecinas y de bobina-plasma, y por los puntos más curvados, más las filas recordadas de pasos anteriores; el movimiento mínimo (21 modos de Fourier por coordenada) que satisface todas las filas se obtiene de cinco pequeños sistemas lineales en variables duales. Tras dos pasos, un clasificador de 10 entradas (entrenado con 184.389 filas generadas y filas de fronteras de `train`) puede dejar salir un diseño sin nueva comprobación.

La etapa exacta, para el 2 a 3 % de diseños todavía abiertos, reutiliza la comprobación y el paso de CoilNewton-Lite hasta seis veces, abandonando antes si la violación restante es demasiado grande para los pasos disponibles. Si algún paso produce números inutilizables, se devuelven las bobinas de la red y las corrientes se mantienen siempre como las de la red. El entrenamiento usó solo el split `train` de CoilStellaration: 12.314 fronteras de `train` más entradas generadas a partir de ellas (una frontera de `train` más 0,4 a 1,1 veces la diferencia de dos de sus vecinas de `train` más cercanas, o una mezcla de fronteras de `train`, con requisitos rediseñados). El solver no tiene parte entrenada. Se reservaron 702 fronteras de `train` (8.032 filas) para desarrollo y la evaluación final usó 382 fronteras de test (4.395 filas) puntuadas una sola vez.

## Capacidades

- Diseño y ajuste de bobinas de stellarator mediante una propuesta de red, clasificación de factibilidad y pasos de mínimos cuadrados.
- Soporte de las pistas `fixed_shape` y `variable_shape` con un único archivo ONNX.
- Evaluación en grafo de los cuatro requisitos de la tarea CoilStellaration con siempre exacta para diseños en el límite.
- Control adaptativo del coste: ~80 nodos ejecutados para un diseño sin comprobación, ~230 con una comprobación y ~500 con un paso.
- Verificación de campo magnético sobre objetivos por bobina, distancias entre bobinas y al plasma, y curvatura.
- No es un modelo de lenguaje: no hay generación de texto, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Exploración de diseños de stellarators en un bucle de optimización: la red puede proponer conjuntos de bobinas y solo las propuestas que el clasificador marca como dudosas atraviesan la comprobación, lo que acelera el cribado de miles de fronteras.
- Evaluación por lotes en CPU: con ~1,65 a 1,83 ms por diseño y un ONNX de 7,17 MiB, cabe puntuar grandes conjuntos de fronteras en portátiles sin GPU.
- Filtrado previo a un solucionador exacto: el 51,3 % de filas sale solo con la red, el 21,1 % con una comprobación y el 2,7 % llega a la etapa exacta, reservando el cómputo costoso para los casos difíciles.
- Integración en pipelines de CI o cuadernos mediante onnxruntime: el grafo unrolled sin `Loop` ni `Scan` se ejecuta con los runtimes estándar y produce un único artefacto verificable por SHA-256.
- Estudio de sensibilidad de requisitos: como los requisitos entran como entrada de la red, se pueden variar los límites de campo y distancias para mapear regiones factibles de una frontera dada.
- Reutilización de arquitectura: la red base (forma CoilLean-L) y los clasificadores pueden servir como referencia para entrenar variantes sobre otros conjuntos del dataset `proxima-fusion/coilstellaration`.

## Benchmarks y rendimiento

Resultados locales del autor sobre fronteras de `train` retenidas (no oficiales), puntuados con las cuatro métricas del benchmark en doble precisión sobre los equilibrios almacenados:

| Conjunto | loose | medium | tight | all | CoilNewton-Lite en las mismas filas |
|---|---|---|---|---|---|
| `fixed_shape` (1.509 filas) | 99,48 % | 99,52 % | 99,61 % | 99,54 % | 99,80 % |
| `variable_shape` (4.395 filas) | 99,67 % | 99,13 % | 99,21 % | 99,34 % | 99,41 % |

Diseños incorrectos: 29 en CoilNewton-Swift y 26 en CoilNewton-Lite (equivalentes dentro del error). Solo en `fixed_shape` el modelo ha sido ligeramente menos preciso que CoilNewton-Lite en los tres conjuntos retenidos disponibles: 33 frente a 20 incorrectos de 5.547. Con el código de evaluación del benchmark sobre 540 filas aleatorias de todas las fronteras de test del autor (90 por pista y estrato): 539 factibles, puntuación media 0,99996.

Distribución de salidas y filas infactibles:

| Salida | solo red | una comprobación | 1 paso | 2 pasos | 3 pasos | etapa exacta |
|---|---|---|---|---|---|---|
| proporción de filas | 51,3 % | 21,1 % | 16,8 % | 5,8 % | 2,2 % | 2,7 % |
| filas infactibles | 3 | 0 | 6 | 2 | 3 | 15 |

Tiempos relativos frente a CoilNewton-Lite (Intel i5-13420H, onnxruntime 1.31.1, 6 rondas con procesos nuevos): `fixed_shape` 0,51 ± 0,01 con 8 o 4 hilos; `variable_shape` 0,52 ± 0,015 con 8 hilos y 0,51 ± 0,01 con 4 hilos; medias absolutas de 1,65 y 1,83 ms. El leaderboard mide en su propia máquina.

## Requisitos de hardware

- VRAM: no disponible; el artefacto es un ONNX de 7,17 MiB (4.703.383 valores almacenados) y funciona en CPU sin GPU.
- GPU recomendadas: no disponible; el autor mide en una CPU Intel i5-13420H con onnxruntime 1.31.1.
- Cabe en cualquier GPU de consumo (y en equipos sin GPU) por tamaño del archivo; no se aportan cifras de rendimiento en aceleradores.
- Opciones de despliegue: onnxruntime (versión probada 1.31.1); otros runtimes ONNX no se mencionan en la información disponible.
- Latencia y throughput: 1,65 ms de media en `fixed_shape` y 1,83 ms en `variable_shape`, con escalado casi lineal de 8 a 4 hilos (ratio 0,51-0,52 frente a CoilNewton-Lite).

## Comparativa con modelos similares

| Modelo | Tipo | Valores almacenados | Resultado local (all) | Velocidad frente a CoilNewton-Lite | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CoilNewton-Swift | optimizador en grafo ONNX | 4.703.383 | 99,54 % (`fixed_shape`) / 99,34 % (`variable_shape`) | 0,51-0,52 | MIT | Hugging Face, repo de 0,0 GB |
| CoilNewton | versión de máxima factibilidad | no disponible | no disponible | no disponible | no disponible | Hugging Face (referencia del autor) |
| CoilNewton-Lite | optimizador predecesor | no disponible | 99,80 % / 99,41 % | 1,00 (referencia) | no disponible | Hugging Face |
| CoilLean-L | red base (propuesta) | no disponible | 73 % de cumplimiento en solitario en desarrollo | no disponible | no disponible | Hugging Face |

El autor recomienda CoilNewton cuando todos los diseños deben ser factibles, y CoilNewton-Swift cuando importa el tiempo con precisión equivalente.

## Limitaciones y advertencias

- No es un modelo monolítico: es un optimizador con clasificadores y pasos iterativos acotados (máximo cuatro pasos económicos y seis exactos); si no converge, devuelve las bobinas de la red.
- En `fixed_shape` es algo menos preciso que CoilNewton-Lite (33 frente a 20 diseños incorrectos de 5.547 filas retenidas).
- El 2,7 % de filas llegan a la etapa exacta y concentran 15 de los 29 diseños incorrectos.
- Las comprobaciones aproximadas tienen precisión de ~1 % (4 a 6 % en el 99 % de diseños para el campo); los límites cercanos se remedian con fórmulas exactas, pero siguen existiendo márgenes residuales.
- Los clasificadores y la red se entrenaron exclusivamente con el split `train` de CoilStellaration y con datos generados a partir de él; no hay evidencia de generalización fuera de esa distribución.
- Los resultados presentados son locales y no oficiales; la evaluación del leaderboard se hace en otra máquina y no se han publicado resultados oficiales en la información disponible.
- Licencia MIT: sin restricciones conocidas para uso comercial; la información no incluye advertencias adicionales sobre sesgos ni alucinación por no ser un modelo de lenguaje.
- Pipelines e idiomas no disponibles: el repositorio no declara pipeline y el tamaño ocupado es 0,0 GB pese a declarar un archivo de 7,17 MiB, lo que conviene verificar antes de consumirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coilnewton-swift
- CoilNewton-Lite: https://huggingface.co/TennysonM/coilstellaration-coilnewton-lite
- CoilNewton: https://huggingface.co/TennysonM/coilstellaration-coilnewton
- CoilLean-L: https://huggingface.co/TennysonM/coilstellaration-coillean-l
- Dataset: `proxima-fusion/coilstellaration` (sin URL directa en la información disponible)
