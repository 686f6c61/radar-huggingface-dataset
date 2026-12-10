# shgao/rsi-jev-v7.1-vl-4b

## Resumen

rsi-jev-v7.1-vl-4b es un modelo de decisión tipada (typed-decision) construido por un bucle de auto-mejora de agentes de IA y afinado a partir de Qwen/Qwen3.5-4B. No es un modelo generativo al uso: en lugar de producir texto libre, recibe un estado (texto y hasta cuatro imágenes) junto con una o varias preguntas tipadas y devuelve una probabilidad para cada opción de respuesta en un único forward pass. Está desarrollado por el autor shgao dentro del proyecto RSI-Jev y se publica bajo licencia Apache 2.0.

El modelo se enmarca en la categoría de modelos "System One": no genera razonamiento explícito ni escribe tokens de cadena de pensamiento, sino que calcula directamente la distribución de probabilidad sobre las opciones. Incorpora cabezas de decisión en las capas 16, 20 y 32, de modo que cada pregunta se responde en la primera profundidad que alcanza suficiente confianza (early exit adaptativo). El parámetro `effort` controla cuántas capas usa ese único pase (16, 20 o 32), no cuántos tokens emite, ya que no emite ninguno.

Con 4.688.752.142 parámetros, arquitectura multimodal con vision tower y una ventana de contexto que no se detalla en la información disponible, el modelo responde a preguntas de tipo `choice` / `noul` / `score` sobre un documento y hasta cuatro imágenes, y expone la Jev HTTP API. Es relevante por su enfoque poco habitual: sustituye la generación autoregresiva por clasificación de opciones con cómputo adaptativo, orientado a tareas de evaluación y toma de decisiones estructuradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder multimodal (base Qwen3.5-4B) con vision tower, option echo, atención prefijo-bidireccional y cabezas de decisión con early exit en capas 16, 20 y 32 |
| Parametros totales | 4.688.752.142 (4,69B): 32 capas decoder (3,57B), embeddings (0,64B), vision tower (0,33B), cabeza principal (0,05B) y dos cabezas early-exit (0,10B) |
| Parametros activos | No aplica (no es MoE); el early exit usa 16, 20 o 32 capas según `effort` |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 9,7 GB; se sirve con el paquete `rsi-jev`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (revisión `851bf6e`) mediante fine-tuning completo, sin LoRA. La arquitectura conserva el decoder de 32 capas y añade un vision tower de 0,33B para procesar hasta cuatro imágenes, además de una cabeza de decisión principal y dos cabezas de early exit en las capas 16 y 20. La salida no es texto generado sino una probabilidad por opción, calculada con readout sobre los propios tokens de las opciones (option echo) y atención prefijo-bidireccional, donde prompt y opciones se atienden mutuamente en ambas direcciones.

El entrenamiento se realizó en un único run end-to-end sobre 4x H200, con 89.433 pasos de 64 preguntas (5,72M filas: 5,31M extraídas de un corpus de 7,18M filas y 1.747 fuentes, más 410.042 preguntas de imagen vistas dos veces). Antes del ajuste se aplicó un warm-up de 1.000 pasos con enmascaramiento del 20% de tokens de prompt y opciones, y se usaron 52.168 filas de retention traces (cadenas de pensamiento greedy de Qwen3.5-4B). Respecto a v7.0-VL se añadieron dos señales: el warm-up de tokens enmascarados y un flujo de preguntas con definiciones de opciones intercambiadas entre nombres; además, las cabezas early-exit normalizan sus queries y keys (aux QK-norm) para estabilizar el entrenamiento.

## Capacidades

- Respuesta a preguntas tipadas `choice` / `noul` / `score` sobre un documento y hasta cuatro imágenes, devolviendo una probabilidad por opción.
- Decisión en un único forward pass sin generación de razonamiento ni tokens de salida (modelo System One).
- Cómputo adaptativo mediante `effort`: 16, 20 o 32 capas por pase según la confianza requerida, con early exit por pregunta.
- Exposición de la profundidad de decisión por pregunta en `usage.depth`.
- Procesamiento multimodal de hasta cuatro imágenes por estado.
- Servicio mediante la Jev HTTP API.
- Sin soporte documentado de tool calling, function calling ni razonamiento multi-paso (no disponible en la información).
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación automática de respuestas de opción múltiple: el modelo asigna probabilidad a cada opción en un solo pase, lo que permite puntuar exámenes o cuestionarios sin generar texto y con latencia baja.
- Clasificación de documentos con preguntas estructuradas: dado un texto y un conjunto de opciones, devuelve la distribución de probabilidad, útil para triaje y enrutado documental.
- Verificación de imágenes con preguntas cerradas: con hasta cuatro imágenes y preguntas de tipo `choice`, sirve para tareas de VQA donde se requiere una respuesta entre opciones predefinidas.
- Moderación y decisión binaria: las preguntas de tipo `noul` permiten obtener una probabilidad de pertenencia a una categoría, aprovechable en filtros y sistemas de scoring.
- Puntuación de relevancia (`score`): asignación de una puntuación probabilística a candidatos en ranking o recuperación, sin coste de generación autoregresiva.
- Despliegue de bajo coste con early exit: en producción se puede fijar `effort` a 16 o 20 capas para reducir cómputo cuando la confianza es suficiente, reservando las 32 capas para casos difíciles.
- Integración en pipelines de agentes como componente de decisión: el bucle de agentes puede consultar al modelo para elegir entre opciones discretas antes de ejecutar acciones.

## Benchmarks y rendimiento

| Benchmark | v7.1-VL 4B | v7.0-VL 4B | v7.1-VL 3B | v7.0-VL 3B |
|---|---|---|---|---|
| Decision Index 0.3 | 63,04 | 60,61 | 62,36 | 60,01 |
| Decision Index 0.2.1 | 61,93 | 59,61 | 61,12 | 58,84 |
| Pick set, gold3, `high`, paired (4B) | +2,60 [+1,66, +3,53] vs v7.0-VL 4B | — | +1,81 [+0,85, +2,78] vs v7.0-VL 3B | — |
| New-domain set, texto / imágenes (4B) | 0,5140 / 0,5054 | 0,5075 / 0,5167 | 0,5061 / 0,5030 (3B, `auto`) | 0,4984 / 0,5201 |
| Image families (6), gold0 | 61,64 (62,55) | — | 58,37 (59,20) | — |
| BLINK-Twice | 0,388 | 0,464 | 0,388 | 0,464 |

Los datos proceden de la model card del autor. El modelo presenta regresiones conocidas en preguntas de imagen de nuevo dominio, en BLINK-Twice (de 0,464 a 0,388), en image families y, sobre el Decision Index, en Habermas, POP909-CL, ForecastBench y cinco conjuntos menores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,69B parámetros, en fp16 rondaría los 9-10 GB solo de pesos, más overhead de activaciones y vision tower.
- El entrenamiento se realizó sobre 4x H200, lo que da una referencia del orden de cómputo empleado.
- GPU recomendadas: no disponibles en la información; por tamaño, cabría en GPUs de 24 GB (RTX 4090, A10G) en precisión reducida, aunque no se confirma.
- Opciones de despliegue: el modelo se sirve con el paquete `rsi-jev` (`pip install "rsi-jev[fast,vision]"`), que activa el option echo, la atención prefijo-bidireccional y las cabezas early-exit con QK-norm. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el early exit con `effort` a 16 capas reduce el cómputo frente a 32, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rsi-jev-v7.1-vl-4b | 4,69B | no disponible | Decisión tipada, early exit, multimodal | Apache 2.0 | Hugging Face |
| rsi-jev-v7.1-vl-3b | 3,30B | no disponible | Igual, recortado a 20 capas sin reentrenar | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,66B | no disponible | Generación autoregresiva multimodal | no disponible | Hugging Face |
| rsi-jev-v7.0-vl-4b (predecesor) | 4,66B aprox. | no disponible | Decisión tipada sin las dos señales nuevas | Apache 2.0 | Hugging Face |

No se dispone de comparaciones con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni razonamiento; solo devuelve probabilidades sobre opciones predefinidas.
- Regresiones documentadas en preguntas de imagen de nuevo dominio, BLINK-Twice (0,464 a 0,388) y varias familias de imagen.
- Peor rendimiento en Habermas, POP909-CL, ForecastBench y cinco conjuntos menores del Decision Index.
- El 3B se obtiene recortando el 4B a la capa 20 sin reentrenamiento, por lo que hereda sus sesgos y limitaciones.
- Requiere servir el modelo con el código del repositorio (`rsi-jev`) para reproducir el option echo, la atención prefijo-bidireccional y el QK-norm; otros runtimes no están soportados según la información.
- Sesgos conocidos: no disponibles en la información.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la calibración de probabilidades no se documenta.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible, lo que limita planificar el tamaño de documento admisible.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shgao/rsi-jev-v7.1-vl-4b
- Modelo 3B: https://huggingface.co/shgao/rsi-jev-v7.1-vl-3b
- Repositorio del proyecto: https://github.com/Shanghua-Gao/RSI-Jev
- Registro de versiones: https://github.com/Shanghua-Gao/RSI-Jev/tree/main/versions
- Código de entrenamiento v7.1: https://github.com/Shanghua-Gao/RSI-Jev/tree/main/train/v7.1/
- Código de entrenamiento v7.0: https://github.com/Shanghua-Gao/RSI-Jev/tree/main/train/v7.0/
- Receta de datos v7.1-VL: https://github.com/Shanghua-Gao/RSI-Jev/blob/main/data/v7.1-vl_recipe/README.md
- Documentación de la Jev HTTP API: https://github.com/Shanghua-Gao/RSI-Jev/blob/main/serve/README.md
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
