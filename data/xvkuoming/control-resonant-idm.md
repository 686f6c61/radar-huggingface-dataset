# XvKuoMing/control-resonant-idm

## Resumen

Control Resonant IDM es un modelo de dinámica inversa (inverse dynamics model, IDM) desarrollado por el usuario XvKuoMing para el videojuego CONTROL Resonant. Su funcion es observar video de gameplay y predecir, fotograma a fotograma, la entrada exacta del mando: los 21 botones y ambos sticks analogicos. El proposito practico es etiquetar grabaciones de partidas que no tienen entrada registrada, de modo que puedan usarse para entrenar un agente que juegue de forma automatica mediante imitation learning.

El modelo parte de un encoder visual SigLIP 2 large (patch 16, 256 px) afinado y anade un transformer temporal de 4 capas y 8 cabezas sobre ventanas de 8 fotogramas muestreados cada 2 a 60 fps (267 ms de contexto). Con 329 millones de parametros, es un modelo especializado de un solo juego, no un modelo de lenguaje: no genera texto ni razona, sino que clasifica acciones a partir de pixeles.

Es relevante en el nicho de la investigacion en agentes de videojuegos, donde la escasez de datos etiquetados con acciones es un cuello de botella. El autor publica ademas el dataset de entrenamiento (16,6 horas de grabaciones de un unico jugador con entrada registrada a 1000 Hz) y mantiene una coleccion de modelos equivalentes para otros juegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder SigLIP 2 large (ViT patch 16, 256 px) + transformer temporal de 4 capas y 8 cabezas |
| Parametros totales | 329.116.697 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 8 fotogramas (muestreo cada 2 fotogramas a 60 fps, 267 ms) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |
| Entrada | video a 60 fps, frame 16:9 completo reescalado a 256x256, RGB |
| Salidas por fotograma | 21 logits de boton + 4 valores de stick (tanh) |
| Modelo base | google/siglip2-large-patch16-256 |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

La arquitectura combina un encoder de imagen SigLIP 2 large con patch de 16 px y resolucion 256, afinado durante el entrenamiento. Cada fotograma se divide en 16x16 parches proyectados a 512 dimensiones y luego se aplica average pooling a 4x4, lo que reduce el coste computacional del modelo temporal. Sobre la secuencia de tokens de la ventana de 8 fotogramas opera un transformer de 4 capas y 8 cabezas que produce, por fotograma, 21 logits de boton y 4 valores de stick pasados por tanh.

El entrenamiento uso 27 sesiones de grabacion de un unico jugador, 16,6 horas en total, con entrada de mando registrada a 1000 Hz y alineada al video (el dataset publicado recorta a 14,7 horas). La validacion es un bloque contiguo del 30% al 40% de cada sesion, nunca visto en entrenamiento. Se entrenaron 20000 pasos con batch 16, AdamW, learning rate de 1e-4 (1e-5 para el encoder), weight decay 0,01, perdida de entropia cruzada binaria en botones con pesos de hasta 10x para botones raros y L1 en los sticks. Los fotogramas sin ninguna entrada se redujeron al 30% para equilibrar la distribucion.

## Capacidades

- Prediccion de entradas de mando por fotograma: 21 botones (probabilidad de estar pulsados) y 4 ejes de stick analogico (izquierdo x/y, derecho x/y) en el rango [-1, 1].
- Etiquetado automatico de video de gameplay sin entrada registrada, para generar datos de imitation learning.
- Procesamiento de video a 60 fps con ventana temporal de 267 ms, lo que permite capturar acciones que se extienden varios fotogramas.
- Deteccion fiable de los botones de accion principales (gatillo izquierdo, bumper izquierdo, botones A/B/X/Y) con F1 en torno a 0,5-0,67.
- Estimacion de sticks con error absoluto medio de 0,080 sobre las cuatro ejes, un 39% por debajo del baseline de predecir sticks centrados.
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingues: es un modelo puramente perceptivo de video a accion.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Etiquetado de grabaciones de gameplay para entrenar agentes: el modelo convierte horas de video sin entrada en pares (fotograma, accion) que alimentan un agente de imitation learning, evitando la captura manual de mando.
- Investigacion en imitation learning de videojuegos: permite construir datasets de acciones a partir de videos publicos de partidas, ampliando el corpus mas alla de las grabaciones propias.
- Preprocesado de datasets para modelos de politica (policy): las salidas de botones y sticks pueden usarse como pseudoetiquetas y filtrarse por umbral de confianza antes de entrenar.
- Analisis de comportamiento de jugadores: las secuencias de acciones predichas permiten estudiar patrones de input, frecuencia de pulsaciones y uso de sticks en sesiones grabadas.
- Generacion de datos sinteticos de control: combinado con un simulador o entorno, las etiquetas permiten entrenar agentes que reproduzcan el estilo de juego del jugador original.
- Prototipado rapido de pipelines de agentes en un solo juego: al ser un modelo pequeno (329 M) y con licencia Apache 2.0, sirve como componente de bajo coste en pruebas de concepto de agentes basados en video.
- Auditoria de sesiones de juego: la comparacion entre la entrada real y la predicha puede señalar segmentos anomalos o de baja calidad en una grabacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el bloque de validacion (30%-40% de cada sesion), comparando la version actual (27 sesiones) con la anterior (8 sesiones). El error de stick es el error absoluto medio sobre los cuatro ejes en [-1, 1]; "sticks at rest" es el baseline de predecir siempre sticks centrados.

| Modelo | Error de stick | Error de stick (baseline at rest) | F1 de botones | AP de botones |
|---|---|---|---|---|
| Esta version (27 sesiones) | 0,080 | 0,131 | 0,34 | 0,35 |
| Version anterior (8 sesiones) | 0,089 | 0,131 | 0,26 | 0,26 |

Comparacion equivalente sobre las primeras 8 sesiones, donde ambas versiones retuvieron el mismo bloque:

| Modelo | Error de stick | Error de stick (baseline at rest) | F1 de botones | AP de botones |
|---|---|---|---|---|
| Esta version (27 sesiones) | 0,108 | 0,183 | 0,34 | 0,33 |
| Version anterior (8 sesiones) | 0,115 | 0,183 | 0,27 | 0,27 |

Puntuacion por boton de esta version sobre el bloque de 27 sesiones:

| Boton | F1 | AP |
|---|---|---|
| Gatillo izquierdo | 0,67 | 0,68 |
| Bumper izquierdo | 0,60 | 0,80 |
| X (oeste) | 0,58 | 0,52 |
| A (sur) | 0,58 | 0,67 |
| B (este) | 0,52 | 0,53 |
| Y (norte) | 0,51 | 0,58 |
| D-pad abajo | 0,44 | 0,43 |
| Bumper derecho | 0,29 | 0,26 |
| Gatillo derecho | 0,29 | 0,22 |
| Click stick izquierdo | 0,29 | 0,22 |
| D-pad arriba | 0,13 | 0,07 |
| D-pad derecha | 0,11 | 0,13 |
| D-pad izquierda | 0,10 | 0,09 |
| Start | 0,00 | 0,01 |
| Click stick derecho | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 329 M parametros en fp32, los pesos ocupan aproximadamente 1,3 GB; con activaciones y la decodificacion de video, se recomienda al menos 4-6 GB de VRAM para ejecucion en GPU.
- GPU recomendadas: cualquier GPU con 6 GB o mas de VRAM, como RTX 3060, RTX 4060, RTX 4090, A100 o H100. El modelo es lo bastante pequeno para ejecutarse en GPUs de consumo.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas; tambien funciona en CPU con `load(folder, "cpu")`, a costa de mayor latencia.
- Opciones de despliegue: el autor proporciona el modulo `idm.py` con las funciones `load`, `label_video` y `label_frames`, invocable desde Python o como `python idm.py gameplay.mp4`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponible en la informacion proporcionada. Nota importante: `label_video` decodifica el archivo completo en memoria (unos 12 GB por hora de video), por lo que conviene dividir grabaciones largas o usar `label_frames` por trozos.
- Dependencias: torch, transformers, safetensors, numpy y ffmpeg en el PATH.

## Comparativa con modelos similares

No se dispone de datos publicados de otros modelos de dinámica inversa comparables en la informacion proporcionada. El propio autor mantiene la coleccion games_idm con modelos equivalentes para otros juegos, pero no se incluyen sus especificaciones ni resultados en esta ficha.

| Modelo | Parametros | Contexto | Error de stick | F1 de botones | Licencia |
|---|---|---|---|---|---|
| Control Resonant IDM (este) | 329 M | 8 fotogramas (267 ms) | 0,080 | 0,34 | Apache 2.0 |
| Version anterior del mismo modelo | no disponible | no disponible | 0,089 | 0,26 | Apache 2.0 |
| Otros modelos de la coleccion games_idm | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de un solo juego: solo predice entradas para CONTROL Resonant; no generaliza a otros titulos ni a otros generos.
- Entrenado con un unico jugador: los sesgos de estilo de juego del jugador original quedan reflejados en las predicciones, con riesgo de no cubrir estrategias distintas.
- Botones raros sin aprender: D-pad (salvo abajo), click de stick derecho y Start presentan F1 y AP cercanos a cero porque apenas aparecen en los datos de entrenamiento.
- Acciones sin efecto visual son irrecuperables: una pulsacion que no cambia nada en pantalla no puede inferirse del video por ningun modelo.
- Error de sticks no despreciable: aunque un 39% mejor que el baseline, el error de 0,080 sobre ejes en [-1, 1] implica imprecision en el control analogico fino.
- Dependencia del formato de entrada: el modelo espera video a 60 fps con el frame 16:9 completo reescalado a 256x256 y el HUD visible; recortes, cambios de aspect ratio o resoluciones no nativas pueden degradar el rendimiento.
- Consumo de memoria en el etiquetado: `label_video` carga el video completo en RAM (unos 12 GB por hora), lo que exige trocear grabaciones largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base SigLIP 2 y el dataset asociado deben revisarse por separado para confirmar compatibilidad.
- Riesgo de alucinacion en el sentido de predicciones de botones espurias cuando la senal visual es ambigua; conviene aplicar umbrales de confianza y validacion manual en produccion.
- Sin datos publicados de latencia, throughput ni comportamiento en cuantizacion, por lo que el rendimiento en produccion debe medirse empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XvKuoMing/control-resonant-idm
- Dataset de entrenamiento: https://huggingface.co/datasets/XvKuoMing/control-resonant
- Coleccion games_idm: https://huggingface.co/collections/XvKuoMing/games-idm-6afad7e3b254dced2f3ea57e
- Modelo base SigLIP 2 large: https://huggingface.co/google/siglip2-large-patch16-256
