# Remek/basal-cortex-1.0-expert-edge

## Resumen

`basal-cortex-1.0-expert-edge` es la edición Edge en precisión mixta del modelo `basal-cortex-1.0-expert`, desarrollado por Remek sobre el modelo base `google/gemma-4-26B-A4B-it`. No es un generador de texto al uso: es un modelo de clasificación y toma de decisiones estructuradas que produce etiquetas tipadas (elección entre hasta 255 opciones, sí/no, puntuación ordinal, multi-etiqueta y acción con control de riesgo) sin generar tokens libres. Está orientado a inglés y polaco.

Técnicamente combina una arquitectura transformer con mezcla de expertos (MoE) del modelo base de Gemma 4 (25.233 millones de parámetros totales, 3.800 millones activos por token) con un bucle adaptativo recurrente de profundidad `6 + 18×T + 6` con `T=2` y umbral de salida `τ = 0.88`. La edición Edge aplica pesos en precisión mixta y expertos enrutados en FP8 para el motor `basal-engine 3.0.5`, lo que reduce el uso de VRAM y aumenta el rendimiento respecto a la versión de 16 bits.

Su relevancia práctica está en el binomio velocidad/memoria: alcanza 24,4 decisiones por segundo con `c=16` y 35,13 GiB de VRAM en el arranque, un 29,8 % más rápido y un 28 % más ligero que la variante de 16 bits, manteniendo un 81,27 % de acierto en el conjunto Enterprise Decision Suite de 6.000 tareas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y bucle adaptativo recurrente de profundidad (`6 + 18×T + 6`, `T=2`) |
| Parametros totales | 25.233.141.790 (aproximadamente 25,2 mil millones) |
| Parametros activos | 3,8 mil millones por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precisión mixta con expertos enrutados en FP8 (modo `fp8` del motor) |
| Idiomas soportados | Inglés (en) y polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `basal`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer con mezcla de expertos que activa 3,8 mil millones de parámetros por token. Sobre esa base, Remek aplica una arquitectura de bucle adaptativo recurrente: el modelo ejecuta un bloque de 6 capas de entrada, 18 iteraciones del cuerpo recurrente y 6 capas de salida, con un máximo de `T=2` pasadas y un umbral de salida anticipada `τ = 0.88`. Las partes multimodales del modelo base no utilizadas se eliminan del checkpoint, sin alterar las probabilidades de respuesta.

La edición Edge se empaqueta en precisión mixta con los expertos enrutados en FP8 y una calibración conformal certificada para el modo FP8 (`CALIBRATION.fp8.json`), que se carga automáticamente con `basal-engine >= 3.0.5`. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Toma de decisiones estructuradas sin generación de tokens: elección entre hasta 255 opciones (`choice`), decisión binaria (`noul`), puntuación ordinal (`score`), clasificación multi-etiqueta (`multi`) y acción con control de riesgo (`act`).
- Predicción conformal para cuantificar la incertidumbre de las decisiones.
- Clasificación de texto (pipeline declarado: `text-classification`).
- Procesamiento bilingüe en inglés y polaco.
- Bucle adaptativo con salida anticipada que reduce el coste computacional en decisiones fáciles.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada incidencia en una de hasta 255 categorías mediante decisión `choice`, sin generar texto, lo que permite integrarlo en un pipeline de triaje con latencia de 347,5 ms en `p50`.
- Moderación de contenido binaria: con la decisión `noul` (sí/no) y la calibración conformal, se puede fijar un umbral de riesgo controlado para aprobar o bloquear contenidos en inglés o polaco.
- Puntuación de riesgo crediticio o de fraude: la decisión `score` ordinal permite asignar niveles ordenados con control de error estadístico, adecuado para flujos de decisión auditables.
- Etiquetado multi-etiqueta de documentos: la decisión `multi` asigna varias etiquetas simultáneas a un texto, útil para clasificación de contratos, correos o informes.
- Automatización de decisiones en el edge: con 35,13 GiB de VRAM en arranque y 24,4 decisiones por segundo, puede desplegarse en una GPU profesional única para inferencia de baja latencia en producción.
- Selección de acciones en sistemas de recomendación o agentes: la decisión `act` con control de riesgo permite elegir entre acciones predefinidas minimizando la probabilidad de decisiones erróneas.
- Procesamiento de documentación bilingüe inglés-polaco: clasificación de correspondencia o expedientes en entornos con ambos idiomas sin necesidad de un modelo generativo.

## Benchmarks y rendimiento

Resultados medidos con `basal-engine 3.0.5` en una NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB), según la model card:

| Modelo | Modo | Enterprise Decisions (6.000 tareas) | Enterprise Core Track | Suite general de 21 benchmarks | Throughput (`c=16`) | VRAM en arranque |
|---|---|---|---|---|---|---|
| `basal-cortex-1.0-expert-edge` (26B MoE Edge) | FP8 adaptativo | 81,27 % | 84,85 % | 73,76 % | 24,4 dec/s | 35,13 GiB |
| `basal-cortex-1.0-expert` (26B MoE) | 16 bits, bucle adaptativo | 81,66 % | 85,15 % | 73,97 % | 18,8 dec/s | 48,80 GiB |
| `basal-cortex-1.0-expert` (26B MoE) | 16 bits, base `T=1` | 81,28 % | 85,10 % | 73,61 % | 25,3 dec/s | 48,8 GiB |
| `basal-cortex-1.0-max` (12B) | 16 bits, bucle adaptativo | 78,73 % | 84,25 % | 71,63 % | 14,8 dec/s | 34,4 GiB |
| `basal-cortex-1.0-ultra` (31B) | 16 bits, bucle adaptativo | 88,02 % | 91,42 % | 77,13 % | 5,9 dec/s | 84,9 GiB |

Latencia de un solo cliente: `p50` de 347,5 ms y `p95` de 613,8 ms, frente a 566,0 ms y 859,8 ms de la variante de 16 bits. Con `c=16`, la memoria tras la carga completa es de 72,33 GiB en la tarjeta de 96 GB.

## Requisitos de hardware

- VRAM estimada en arranque: 35,13 GiB en modo FP8; 72,33 GiB tras la carga completa con 16 clientes concurrentes.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB) es la tarjeta de referencia de los benchmarks; se requiere GPU NVIDIA y el motor `basal-engine >= 3.0.5` con `--mode fp8`.
- No cabe en GPU de consumo convencionales (24 GB o menos); la variante `basal-cortex-1.0-ultra-compact` de la familia ocupa 20,6 GiB, pero este modelo Edge no está pensado para ese rango.
- Despliegue: exclusivamente mediante `basal-engine` 3.0.5 (`basal-serve --model Remek/basal-cortex-1.0-expert-edge --mode fp8 --port 8000`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Para tarjetas más pequeñas, la model card recomienda limitar los pools de estado y KV con `--max-len` y `--state-cache-gb`.
- Throughput: 24,4 decisiones por segundo con `c=16` (3,4 req/s); latencia `p50` de 347,5 ms y `p95` de 613,8 ms en cliente único.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enterprise Decisions | Throughput | VRAM en arranque | Licencia |
|---|---|---|---|---|---|---|
| `basal-cortex-1.0-expert-edge` | 25,2B totales / 3,8B activos | no disponible | 81,27 % | 24,4 dec/s | 35,13 GiB | Apache 2.0 |
| `basal-cortex-1.0-expert` | 25,2B totales / 3,8B activos | no disponible | 81,66 % | 18,8 dec/s | 48,80 GiB | Apache 2.0 |
| `basal-cortex-1.0-max` | 12B | no disponible | 78,73 % | 14,8 dec/s | 34,4 GiB | Apache 2.0 |
| `basal-cortex-1.0-ultra` | 31B | no disponible | 88,02 % | 5,9 dec/s | 84,9 GiB | Apache 2.0 |

No se dispone de comparación con modelos externos a la familia `basal-cortex`, ya que la información proporcionada solo incluye las variantes del mismo autor.

## Limitaciones y advertencias

- Solo soporta inglés y polaco; no se ha validado su comportamiento en castellano ni en otros idiomas.
- No es un modelo generativo: no produce texto libre, solo etiquetas de decisión tipadas; no sirve para tareas de generación, resumen o diálogo abierto.
- Dependencia estricta de `basal-engine >= 3.0.5` y de GPU NVIDIA en modo FP8; no hay soporte documentado para otros runtimes.
- Riesgo de alucinación no aplicable en el sentido clásico, pero sí de clasificaciones erróneas; la calibración conformal debe revisarse para cada dominio de despliegue.
- La memoria tras la carga completa con alta concurrencia (72,33 GiB) puede exceder tarjetas de 48 GB o 80 GB si no se limitan los pools de estado.
- No se documentan sesgos conocidos ni evaluaciones de robustez fuera de los conjuntos de la familia.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/gemma-4-26B-A4B-it` y de la librería `basal`.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Variante de 16 bits: https://huggingface.co/Remek/basal-cortex-1.0-expert
- Variante 12B: https://huggingface.co/Remek/basal-cortex-1.0-max
- Variante 12B Edge: https://huggingface.co/Remek/basal-cortex-1.0-edge
- Variante 31B: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Variante 31B Edge: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Variante 31B Compact: https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo previo de la familia: https://huggingface.co/Remek/basal-omni-2.0-max
