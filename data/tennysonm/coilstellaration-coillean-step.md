# TennysonM/coilstellaration-coillean-step

## Resumen

CoilLean-Step es un modelo neuronal orientado a la generacion de bobinas (coils) para disenos de stellarators, desarrollado por TennysonM dentro del proyecto CoilStellaration. No es un modelo de lenguaje: es un generador de disenos fisicos que, a partir de la forma del plasma (boundary) y un vector de requisitos, devuelve los coeficientes de Fourier y las corrientes que definen el conjunto de bobinas.

La arquitectura es una red residual compacta (4,3 M de parametros) que produce un diseno en una sola pasada, seguida de un mecanismo de compuerta (gate) y un paso correctivo puntual de minimos cuadrados linealizados. Ese paso se aplica solo a los disenos que lo necesitan, de modo que aproximadamente el 56 % de los casos se resuelven sin calculo adicional y el resto consume unos 450 nodos ONNX frente a los 60 del camino corto.

Su relevancia actual radica en que empaqueta un optimizador en un unico fichero ONNX de 8,26 MiB, sin bucles ni reinicios iterativos, ejecutable en portatil con latencias del orden de 1 ms por diseno. Segun los resultados locales del autor sobre 704 boundaries retenidos, alcanza una puntuacion media de 0,860 en la pista fixed y 0,849 en la variable, frente a ~0,73 de la red sola.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual (MLP) con compuerta de una capa oculta y paso de minimos cuadrados linealizado en grafo ONNX |
| Parametros totales | 7.710.866 valores almacenados segun el leaderboard; 5,6 M antes del empaquetado (4,3 M de red, 0,26 M de compuerta, resto tablas fijas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre boundaries y vectores de requisitos) |
| Tipos de cuantizacion | Matrices grandes a 12 o 16 bits por valor; tablas con pocos valores distintos como indice y lista, expandidas al cargar |
| Idiomas soportados | No disponible (modelo fisico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (un unico fichero de 8,26 MiB, SHA-256 `825887a4bf2f409924ce94f03ec11ccc5e5d7fcf39d52892694c43aeaa26ce2a`) |

## Arquitectura y entrenamiento

La red principal replica la arquitectura de CoilLean-L: una matriz que proyecta el boundary junto con los requisitos a 512 dimensiones, una tabla de compuertas por bobina y forma, cuatro bloques residuales 512 -> 1024 -> 512 y una matriz final que emite los coeficientes de Fourier y la corriente. A continuacion, una compuerta con una capa oculta de 256 unidades lee la media y la dispersion del ultimo estado oculto sobre las bobinas para predecir si la respuesta incumple algun requisito. Si la compuerta activa el camino largo, el grafo evalua el error de campo en 24 x 4 nodos escalonados por bobina mediante Biot-Savart desde 32 puntos por bobina, junto con distancias bobina-bobina y bobina-plasma; si sigue sin ser suficiente, aplica un paso de minimos cuadrados con regularizacion ridge sobre 18 funciones de desplazamiento suave por bobina, con tres rondas de seleccion de filas violadas. Las bobinas desplazadas son la respuesta final y no se vuelven a comprobar.

El entrenamiento emplea exclusivamente el split `train` de CoilStellaration (12.314 boundaries con sus vectores de requisitos; 702 retenidos para desarrollo y 704 para comprobacion final). La red parte de los pesos de CoilLean-L antes de su ajuste final y se entrena 0,7 h adicionales en una RTX 4000 Ada con muestras aumentadas (un boundary de train mas 0,4-1,1 veces la diferencia entre dos vecinos cercanos), usando como perdida los cuatro requisitos calculados sobre las bobinas predichas con un pequeno margen. La compuerta se ajusta sobre 374.000 entradas generadas del mismo estilo. El paso correctivo deriva de direcciones principales de movimientos obtenidas con una version mas fina y repetida del mismo paso sobre filas de train, y la regresion que estima el crecimiento del error de campo entre nodos se ajusto sobre bobinas generadas por redes del autor.

## Capacidades

- Generacion de conjuntos de bobinas para stellarators a partir del boundary del plasma y un vector de requisitos, en una sola pasada.
- Estimacion de si un diseno incumple requisitos mediante una compuerta ligera, sin necesidad de evaluar el campo completo.
- Correccion puntual de disenos deficientes mediante un paso de minimos cuadrados linealizado sobre funciones de desplazamiento suave por bobina.
- Evaluacion de error de campo magnetico en 24 x 4 nodos escalonados por bobina mediante Biot-Savart desde 32 puntos por bobina.
- Comprobacion de restricciones geometricas: distancia bobina-bobina, distancia bobina-plasma y curvatura.
- Soporte simultaneo de las pistas `fixed_shape` y `variable_shape` en un unico fichero ONNX.
- Ejecucion con nodos `If` anidados que adaptan el coste computacional a la dificultad de cada diseno.
- Consistencia determinista: resultados identicos en distintos ordenes y ausencia de cambios de veredicto entre 1, 2, 4 y 8 hilos en 80 filas dificiles.
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni razonamiento multimodal.

## Casos de uso

- Generacion rapida de candidatos de bobinas en exploracion de diseno: el modelo produce un conjunto completo de bobinas en una pasada ONNX de unos 60 nodos, lo que permite barrer miles de boundaries y vectores de requisitos en segundos sobre CPU.
- Filtrado previo en pipelines de optimizacion: la compuerta descarta el 56 % de los disenos por el camino corto con un 99,2 % de factibilidad entre los descartados, reduciendo el coste de evaluar el campo magnetico completo con codigos fisicos.
- Correccion de disenos casi factibles: los disenos que superan la compuerta pero fallan algun requisito se ajustan con un paso de minimos cuadrados sobre 18 funciones de desplazamiento por bobina, con una tasa de exito del 52 % tras el paso.
- Despliegue en portatil o estacion de trabajo sin GPU: al ser un fichero ONNX de 8,26 MiB con cuantizacion de 12-16 bits, se ejecuta en un i5-13420H con latencias esperadas de ~1,0 ms (fixed) y ~1,2 ms (variable), un 0,74-0,80 del tiempo de CoilTok-M.
- Prototipado en entornos educativos o de investigacion: la licencia MIT y el formato ONNX unico permiten integrar el modelo en notebooks y scripts de Python sin infraestructura de servidor de inferencia.
- Integracion en herramientas de diseno asistido: puede embeberse en un pipeline que reciba boundaries de ConStellaration y devuelva coeficientes de Fourier y corrientes listos para comprobacion geometrica posterior.
- Evaluacion comparativa en leaderboards: el autor reporta resultados en las pistas fixed y variable con el codigo del leaderboard, lo que facilita la reproduccion de puntuaciones (0,860 y 0,849 respectivamente).

## Benchmarks y rendimiento

Resultados locales del autor sobre 704 boundaries retenidos del split de train (8.078 filas), puntuados con las metricas del benchmark sobre los equilibrios almacenados. No son resultados oficiales.

| Pista | loose | medium | tight | all | mean score |
|---|---|---|---|---|---|
| fixed (2.641 filas) | 0,974 | 0,796 | 0,795 | 0,860 | 0,968 |
| variable (8.078 filas) | 0,979 | 0,836 | 0,737 | 0,849 | 0,960 |

- La red sola alcanza aproximadamente 0,73, frente a 0,860 y 0,849 del sistema completo con compuerta y paso correctivo.
- Error estandar sobre los 704 boundaries: 0,009.
- Con el codigo del leaderboard sobre 270 de estas filas: 230 factibles (0,852).
- Tiempo: 0,74-0,80 del tiempo de CoilTok-M con 8 y 4 hilos en un i5-13420H; tomando los tiempos oficiales de CoilTok-M (1,35 ms fixed, 1,52 ms variable), se esperan aproximadamente 1,0 y 1,2 ms.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 8,26 MiB y las matrices expandidas ocupan del orden de 5,6 M de valores; cabe holgadamente en memoria de CPU, sin requisito apreciable de VRAM.
- GPU recomendadas: no se requieren; el autor midio tiempos en CPU (i5-13420H). El entrenamiento se realizo en una RTX 4000 Ada, pero la inferencia del fichero ONNX no exige GPU.
- Compatibilidad con GPU consumer: si cabe en cualquier GPU consumer actual, aunque no hay mediciones publicadas de latencia en GPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU) es el runtime natural dado el formato; el modelo no esta pensado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: ~1,0 ms por diseno en pista fixed y ~1,2 ms en variable, segun la comparacion con CoilTok-M en un i5-13420H; el coste varia entre disenos porque los nodos `If` anidados activan o no la comprobacion y el paso correctivo.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Puntuacion local (all) | Licencia |
|---|---|---|---|---|
| CoilLean-Step | 7,7 M (5,6 M antes de empaquetar) | ONNX, 8,26 MiB | 0,860 fixed / 0,849 variable | MIT |
| CoilLean-L | No disponible | No disponible | No disponible | No disponible |
| CoilTok-M | No disponible | No disponible | No disponible | No disponible |

CoilLean-L y CoilTok-M son modelos del mismo autor del proyecto CoilStellaration; CoilLean-Step reutiliza la arquitectura de CoilLean-L y se compara en tiempo con CoilTok-M (0,74-0,80 del tiempo de este ultimo). No hay datos publicados en la informacion disponible sobre parametros, contexto ni licencias de esos dos modelos.

## Limitaciones y advertencias

- No existe garantia de factibilidad: aproximadamente uno de cada siete disenos incumple al menos un requisito.
- Distribucion de fallos identificada por el autor: error de campo en el 11 % de las filas, distancia bobina-bobina en el 6 %, curvatura en el 4 % y distancia bobina-plasma en el 2 %.
- El paso correctivo no controla la curvatura; las bobinas desplazadas no se vuelven a comprobar, por lo que el fallo puede persistir tras la correccion.
- El 29 % de los disenos retenidos toma el paso, y solo el 52 % de ellos resulta factible despues.
- Los resultados reportados son locales (boundaries retenidos del split de train), no resultados oficiales del leaderboard; el error estandar de 0,009 debe tenerse en cuenta al extrapolar.
- El modelo se entreno solo con el split `train` de CoilStellaration; su comportamiento fuera de esa distribucion de boundaries y requisitos no esta caracterizado.
- No dispone de capacidades de lenguaje ni de interfaz conversacional; es un componente de optimizacion fisica, no un asistente.
- Los resultados publicados de otros participantes del leaderboard se conocieron durante el desarrollo y el punto de operacion se eligio con ellos a la vista; el autor lo declara explicitamente.
- La latencia depende del diseno debido a los nodos `If` anidados, por lo que los tiempos medios no describen los casos peores.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantia implicita del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TennysonM/coilstellaration-coillean-step
- CoilLean-L (modelo base de la arquitectura): https://huggingface.co/TennysonM/coilstellaration-coillean-l
- CoilTok-M (comparacion de tiempos): https://huggingface.co/TennysonM/coilstellaration-coiltok-m
- Dataset CoilStellaration: proxima-fusion/coilstellaration (referenciado en la model card; URL exacta no disponible)
