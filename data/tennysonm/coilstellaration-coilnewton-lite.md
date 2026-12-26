# TennysonM/coilstellaration-coilnewton-lite

## Resumen

CoilNewton-Lite es un modelo de optimizacion embebido en grafo ONNX, desarrollado por TennysonM, disenado para resolver el problema coilstellaration: proponer conjuntos de bobinas (coilsets) para reactores de fusion tipo stellarator que cumplan cuatro requisitos geometricos y de campo magnetico del benchmark ConStellaration. A diferencia de un modelo de lenguaje, es un optimizador desplegado dentro de un grafo ONNX sin bucles: una red neuronal propone un coilset y el propio grafo lo refina mediante hasta siete pasos de Gauss-Newton, guiandose por su propia comprobacion de requisitos.

El modelo es la variante rapida de CoilNewton, que busca iterativamente hasta que su comprobacion pasa. CoilNewton-Lite elimina la busqueda y los reinicios: segun el autor, el 99,1 % de las filas de held-out son factibles en menos de la mitad del tiempo de CoilNewton (3,13 ms por fila frente a 6,84 ms en la misma maquina). El 0,9 % restante se devuelve como infactible.

Ocupa 9,10 MiB en un unico archivo ONNX con SHA-256 4d5f2b17e307ba46a5831da22ce0b5f2ee4fe31c9096fd8349d22364ec75e4f4, y sirve tanto para el track fixed_shape como para variable_shape. Su relevancia radica en que resuelve un problema de diseno de fusion con latencia de milisegundos y dentro de un grafo sin control de flujo, apto para despliegue en entornos de optimizacion de alto rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward (arquitectura de CoilLean-L) + red de gate de 128 unidades ocultas + solver Gauss-Newton desenrollado en grafo ONNX sin bucle |
| Parametros totales | 7 049 560 segun el conteo del leaderboard; aproximadamente 4,9 M antes del empaquetado (red, gate y tablas del solver: nodos, numeros de modo, pesos de interpolacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica; las matrices grandes de la red se almacenan a 12 bits por valor en dos arrays que se expanden al cargar el archivo |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico archivo de 9,10 MiB) |

## Arquitectura y entrenamiento

El modelo es un optimizador en grafo desenrollado con cuatro componentes. Primero, una red (arquitectura de CoilLean-L) que en una pasada propone un coilset, factible por si sola en aproximadamente el 72 % de las filas. Segundo, un gate pequeno de 128 unidades ocultas que lee el estado oculto de la red y estima la probabilidad de fallo: el 47 % mas seguro de las filas sale sin comprobacion (0,10 % de todas las filas son infactibles y salen por aqui). Tercero, una comprobacion para el resto: error de campo a partir de un mapa de 24 x 24 por semiperiodo interpolado a 96 x 96 y sumado en sus puntos mas altos; distancias de los pares de puntos mas cercanos, refinadas sobre una rejilla de 11 x 11 desplazamientos; y curvatura en los 401 puntos por bobina del benchmark. Cuarto, un paso de Gauss-Newton donde la comprobacion falla: derivadas de los 384 puntos mas altos del mapa de campo y de los puntos mas cercanos y mas curvos respecto a 15 modos de Fourier por coordenada (21 desde el tercer paso), una regresion ridge con restricciones activas (7 sistemas lineales pequenos), desplazamiento y nueva comprobacion. Las corrientes se mantienen las de la red.

La red se entreno solo con fronteras y vectores de requisitos del split `train` (12 314 fronteras), partiendo de CoilLean-L antes de su ajuste final. La parte final del entrenamiento anade entradas nuevas: cada una es una frontera de `train` mas 0,4 a 1,1 veces la diferencia entre dos de sus vecinos mas cercanos de `train`. El gate se ajusto sobre 374 000 entradas generadas del mismo tipo, respondidas y medidas por la red. El solver no tiene parte entrenada. Se reservaron 702 fronteras de `train` (8 032 filas) fuera del entrenamiento, y sobre ellas se eligieron el umbral del gate y todos los ajustes del solver. Otras 704 fronteras de `train` (8 078 filas) forman el test, que se uso dos veces: una version anterior obtuvo 99,0 % y despues se reemplazaron red y gate y se endurecio la comprobacion. No se uso ninguna frontera, coilset, requisito ni puntuacion del split eval para entrenamiento, ajuste ni seleccion; del split eval solo se leyeron los identificadores de frontera y sus formas en el dataset publico ConStellaration para excluir duplicados cercanos del entrenamiento.

## Capacidades

- Propuesta de coilsets para stellarators en una sola pasada de red, factible en aproximadamente el 72 % de las filas.
- Comprobacion interna de los cuatro requisitos del benchmark (error de campo, distancias minimas, curvatura y corrientes) mediante mapas de campo, pares de puntos y curvatura a 401 puntos por bobina.
- Refinamiento mediante hasta siete pasos de Gauss-Newton con restricciones activas y ajuste por modos de Fourier por coordenada.
- Gate de confianza que omite la comprobacion en el 47,3 % de las filas.
- Cobertura de los tracks fixed_shape y variable_shape con un unico archivo ONNX.
- Ejecucion determinista en estructura (sin bucles) aunque el veredicto puede depender del numero de hilos por redondeo.
- No es un modelo de lenguaje: no genera texto, no hace razonamiento simbolico general, no soporta tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Optimizacion de diseno de bobinas en pipelines de fusion: el modelo devuelve un coilset factible en 3,13 ms por fila (8 hilos), lo que permite evaluar miles de configuraciones por segundo en bucles de busqueda de diseno.
- Screening masivo de fronteras del dataset ConStellaration: dado un conjunto de fronteras y vectores de requisitos, se procesan lotes completos y se separan las factibles de las infactibles sin intervencion humana.
- Integracion en entornos de inferencia ONNX: al ser un unico archivo de 9,10 MiB sin bucle, se despliega en ONNX Runtime con CPU y 8 hilos, sin GPU ni framework de deep learning adicional.
- Generacion rapida de candidatos iniciales en un pipeline mayor: el modelo sirve como preoptimizador que propone coilsets que despues se refinan con optimizadores exactos o con CoilNewton cuando se exige factibilidad garantizada.
- Investigacion comparativa sobre solvers embebidos en grafo: como implementacion independiente de Gauss-Newton/Levenberg-Marquardt en ONNX, sirve de referencia para medir latencia y tasa de factibilidad frente a otros enfoques del leaderboard.
- Aplicaciones educativas y de prototipado: el modelo permite experimentar con diseno de stellarators en un portatil (el autor reporta i5-13420H, 8 hilos) con dependencias minimas.
- Evaluacion de robustez numerica: por su sensibilidad al numero de hilos, puede usarse para estudiar el impacto del redondeo en la convergencia de solvers de Gauss-Newton.

## Benchmarks y rendimiento

Resultados locales del autor sobre fronteras de `train` reservadas del entrenamiento y del ajuste (no oficiales), con 8 hilos:

| Track | loose | medium | tight | all | rows |
|---|---|---|---|---|---|
| fixed | 99,90 % | 99,76 % | 98,94 % | 99,55 % | 2 641 |
| variable | 99,53 % | 98,46 % | 98,83 % | 98,91 % | 5 437 |

Reparto de filas por numero de pasos del solver:

| Pasos | ninguno, sin comprobacion | ninguno | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|---|
| porcentaje de filas | 47,3 % | 25,2 % | 17,1 % | 5,4 % | 2,6 % | 0,9 % | 0,4 % | 0,1 % | 0,9 % |
| filas infactibles | 8 | 3 | 2 | 1 | 1 | 1 | 0 | 0 | 55 |

Puntuados con las cuatro metricas del benchmark en doble precision sobre los equilibrios almacenados (70 filas, entre ellas las 10 mas cercanas al limite, repetidas con el numero completo de puntos de campo: mismos veredictos). Tiempo: 3,13 ms por fila frente a 6,84 ms de CoilNewton (version 4) en el mismo portatil (i5-13420H, 8 hilos, media simple, 932 filas, modelos alternandose): 0,46 +- 0,02 de su tiempo. Los tiempos oficiales de CoilNewton son 6,30 ms (fixed) y 7,21 ms (variable). Con un solo hilo, 12 de las 8 078 filas de test cambian de veredicto (99,0 % factible en lugar de 99,1 %); de 91 filas elegidas por ser dificiles, 9 cambiaron entre 1, 2, 4 y 8 hilos.

## Requisitos de hardware

- Inferencia en CPU: el autor reporta 3,13 ms por fila con 8 hilos en un i5-13420H; no requiere GPU.
- VRAM estimada: no disponible (despliegue en CPU sobre ONNX Runtime).
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno (9,10 MiB) como para ejecutarse en CPU.
- Cabe en cualquier equipo consumer, incluso portatil de gama media; no necesita GPU.
- Opciones de despliegue: ONNX Runtime (un unico archivo, grafo sin bucle). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: entre menos de 1 ms (solo red y gate) y aproximadamente 40 ms (siete pasos), segun la fila; media de 3,13 ms por fila con 8 hilos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Factibilidad | Tiempo por fila | Licencia |
|---|---|---|---|---|---|
| CoilNewton-Lite | Optimizador ONNX desenrollado, hasta 7 pasos | 7 049 560 (conteo leaderboard) | 99,1 % en test; 99,55 % fixed y 98,91 % variable en local | 3,13 ms (8 hilos) | MIT |
| CoilNewton (version 4) | Optimizador con busqueda iterativa hasta que la comprobacion pasa | no disponible | 100 % en las filas probadas por el autor | 6,84 ms local; 6,30 ms fixed y 7,21 ms variable oficiales | no disponible |
| CoilLean-L | Red neuronal base (sin solver) | no disponible | aproximadamente 72 % en una pasada | no disponible (solo red) | no disponible |

El autor cita en el leaderboard a otros participantes con solvers de Gauss-Newton o Levenberg-Marquardt en grafo (a-hernandez, NannaQin123, Carbon787, noemacee, phanerozoic), pero no se proporcionan sus datos numericos.

## Limitaciones y advertencias

- Puede equivocarse: de los disenos aceptados por su comprobacion, 8 de 4 187 resultaron infactibles segun las metricas exactas. Usar CoilNewton cuando todo diseno deba ser factible.
- El resultado puede depender del numero de hilos, porque el redondeo decide si un diseno dificil se resuelve en siete pasos. Con 1 hilo, 12 de 8 078 filas de test cambian de veredicto.
- "Factible" significa cumplir los cuatro requisitos del benchmark; no se limita la longitud de bobina, la torsion ni las fuerzas.
- El tiempo varia segun la fila: de menos de 1 ms a aproximadamente 40 ms.
- El test se uso dos veces durante el desarrollo; la version anterior obtuvo 99,0 %.
- Resultados locales no oficiales: las fronteras provienen de `train`, no de eval.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; no se indican restricciones adicionales.
- No es un modelo de lenguaje ni un modelo de proposito general: solo resuelve el problema coilstellaration.
- No se dispone de informacion sobre sesgos, idiomas ni longitudes de contexto porque no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coilnewton-lite
- CoilNewton (modelo hermano): https://huggingface.co/TennysonM/coilstellaration-coilnewton
- CoilLean-L: https://huggingface.co/TennysonM/coilstellaration-coillean-l
- Dataset: proxima-fusion/coilstellaration (referenciado en la model card)
