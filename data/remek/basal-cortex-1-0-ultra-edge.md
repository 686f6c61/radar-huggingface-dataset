# Remek/basal-cortex-1.0-ultra-edge

## Resumen

`basal-cortex-1.0-ultra-edge` es la edición mixta de precisión (FP8) del modelo `basal-cortex-1.0-ultra` de 31B, desarrollado por Remek sobre el modelo base `google/gemma-4-31B-it` (licencia Apache-2.0). Su propósito no es la generación libre de texto, sino la toma de decisiones estructuradas sin generación de tokens: selección entre hasta 255 opciones (`choice`), decisiones binarias (`noul`), puntuaciones ordinales (`score`), etiquetado múltiple (`multi`) y decisiones con riesgo controlado (`act`), todo ello en inglés y polaco.

El modelo emplea una arquitectura de transformer con bucle recurrente ("looped transformer" / recurrent-depth) y un bucle adaptativo de `15 + 30×T + 15` capas con `T=2` y umbral `τ = 0.88`, orientada a despliegue en el borde ("edge-ai") mediante cuantización FP8. El checkpoint omite las partes multimodales no utilizadas del modelo base, lo que reduce la memoria GPU lista para inferencia un 63% (de 84,87 GiB a 31,17 GiB) manteniendo el nivel de precisión de la versión de 16 bits.

Su relevancia radica en que demuestra que es posible servir un modelo de 31B con precisión de 16 bits en una GPU de 32 GiB mediante cuantización FP8 y una calibración conforme certificada (`CALIBRATION.fp8.json`), con una precisión de 88,13% en el conjunto de 6.000 tareas de decisión empresarial y 77,19% en el conjunto general de 21 benchmarks. Su principal restricción es que requiere obligatoriamente el motor `basal-engine >= 3.0.5` en modo FP8, por lo que no es un modelo utilizable con los runners estándar de la comunidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente (looped transformer / recurrent-depth), bucle adaptativo `15 + 30×T + 15` con `T=2`, `τ = 0.88` |
| Parámetros totales | 31B (según el nombre del modelo y el modelo base `google/gemma-4-31B-it`) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (modo `--mode fp8` del motor basal-engine); checkpoint de 16 bits como referencia |
| Idiomas soportados | Inglés (`en`) y polaco (`pl`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `basal`) |
| Tamaño del repositorio | 68,2 GB |
| Modo de inferencia | Decisión estructurada sin generación de tokens (`/v1/systemone`) |
| Motor requerido | `basal-engine >= 3.0.5`, modo `--mode fp8` obligatorio |
| Memoria GPU lista | 31,17 GiB (frente a 84,87 GiB en 16 bits) |
| Pipeline declarado | `text-classification` |

## Arquitectura y entrenamiento

El modelo se construye sobre `google/gemma-4-31B-it` mediante ajuste fino. La innovación arquitectónica principal es el bucle recurrente adaptativo: en lugar de una pasada única (`T=1`), el modelo ejecuta un bucle de `15 + 30×T + 15` bloques con `T=2` iteraciones, controlado por un umbral de confianza `τ = 0.88` que determina cuándo detener el cómputo. Esta profundidad recurrente permite mejorar la precisión en tareas de decisión sin aumentar el número de parámetros del modelo.

La edición "edge" aplica cuantización mixta en FP8 con una calibración conforme propia (`CALIBRATION.fp8.json`), certificada para el motor `basal-engine 3.0.5`. El autor indica que los componentes multimodales no utilizados del modelo base se omiten del checkpoint sin alterar las probabilidades de respuesta. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones estructuradas sin generación de tokens: selección entre hasta 255 opciones (`choice`), decisión binaria sí/no (`noul`), puntuación ordinal (`score`), etiquetado múltiple (`multi`) y decisión con control de riesgo (`act`).
- Predicción conforme con control de riesgo estadístico (`conformal-prediction`), con calibración FP8 certificada.
- Razonamiento iterativo mediante bucle recurrente adaptativo (`T=2`).
- Soporte multilingüe limitado a inglés y polaco.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Clasificación de tickets de soporte en inglés y polaco: el modelo puede asignar cada ticket a una de hasta 255 categorías (`choice`) sin generar texto, lo que reduce la latencia y el coste de inferencia frente a un LLM generativo.
- Enrutamiento de solicitudes en flujos empresariales: decisiones binarias (`noul`) o de múltiples etiquetas (`multi`) para derivar peticiones a departamentos o colas concretas.
- Evaluación de riesgo con garantías estadísticas: la calibración conforme permite usar la salida `act` en escenarios donde se requiere un control explícito de la tasa de error (por ejemplo, aprobación automática de créditos o reclamaciones).
- Puntuación ordinal de calidad o prioridad: el modo `score` permite ordenar incidencias, leads o contenidos en una escala ordinal sin generar explicaciones.
- Moderación de contenido en inglés y polaco: clasificación multi-etiqueta de textos para detectar categorías de riesgo.
- Despliegue en el borde con GPU de 32 GiB: al requerir 31,17 GiB de VRAM lista, cabe en GPUs profesionales de 32 GiB (por ejemplo, RTX PRO 6000 Blackwell Max-Q de 96 GB con margen, o tarjetas de 32 GB) y evita el coste de una GPU de 80-96 GB.
- Evaluación automática de decisiones en pipelines internos: el modelo sirve decisiones estructuradas a través de `/v1/systemone` con 4,4 decisiones por segundo a concurrencia 16, adecuado para volúmenes moderados de clasificación por lotes.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con `basal-engine 3.0.5` en una NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB), sobre 1.848 peticiones y 13.423 decisiones con 0 errores a concurrencia 16:

| Modelo | Precisión y modo | Decisiones empresariales (6.000 tareas) | Enterprise Core Track | Suite general (21 benchmarks) | Throughput (c=16) | VRAM lista |
|---|---|---|---|---|---|---|
| `basal-cortex-1.0-ultra-edge` (31B Edge) | FP8, bucle adaptativo | 88,13% | 91,24% | 77,19% | 4,4 dec/s | 31,17 GiB |
| `basal-cortex-1.0-ultra` (31B) | 16 bits, bucle adaptativo | 88,02% | 91,42% | 77,13% | 5,9 dec/s | 84,9 GiB |
| `basal-cortex-1.0-ultra` (31B) | 16 bits, modo base (T=1) | 87,83% | 91,10% | 76,84% | 6,8 dec/s | 72,8 GiB |
| `basal-omni-1.0-ultra` (31B, anterior) | 16 bits, pasada única | 84,70% | 88,07% | 76,17% | — | ~68 GiB |
| `basal-cortex-1.0-expert-edge` (26B MoE) | FP8, bucle adaptativo | 81,27% | 84,85% | 73,76% | 24,4 dec/s | 35,1 GiB |
| `basal-cortex-1.0-edge` (12B) | FP8, bucle adaptativo | 78,59% | 84,07% | 71,32% | 11,0 dec/s | 13,3 GiB |

Latencia de un solo cliente para `basal-cortex-1.0-ultra-edge`: p50 de 1.469,6 ms (247,4 ms en peticiones cortas), p95 de 3.205,6 ms. VRAM tras carga a concurrencia 16: 80,50 GiB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM lista para inferencia: 31,17 GiB en modo FP8 (frente a 84,87 GiB en 16 bits).
- VRAM tras carga a concurrencia 16: 80,50 GiB, por lo que para máxima concurrencia se recomienda una GPU de 96 GB.
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell Max-Q (96 GB), sobre la que se midieron los datos de rendimiento. No se han verificado tarjetas físicas de 32 GB.
- Cabe en GPU de consumo: no disponible; con 31,17 GiB de VRAM lista no cabe en tarjetas consumer de 24 GB (RTX 4090) ni de 16 GB.
- Opciones de despliegue: exclusivamente `basal-engine >= 3.0.5` con `--mode fp8`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 4,4 decisiones/s a concurrencia 16 (0,6 peticiones/s); latencia p50 de 1.469,6 ms y p95 de 3.205,6 ms en cliente único.

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión/modo | Decisiones empresariales | Suite general | Licencia | VRAM lista |
|---|---|---|---|---|---|---|
| `basal-cortex-1.0-ultra-edge` | 31B | FP8 | 88,13% | 77,19% | Apache-2.0 | 31,17 GiB |
| `basal-cortex-1.0-ultra` | 31B | 16 bits | 88,02% | 77,13% | Apache-2.0 | 84,9 GiB |
| `basal-cortex-1.0-ultra-compact` | 31B | 4,5-bpw | 87,02% | 76,39% | Apache-2.0 | 20,6 GiB |
| `basal-cortex-1.0-expert-edge` | 26B MoE | FP8 | 81,27% | 73,76% | Apache-2.0 | 35,1 GiB |
| `basal-cortex-1.0-edge` | 12B | FP8 | 78,59% | 71,32% | Apache-2.0 | 13,3 GiB |

No se dispone de comparativas con modelos de otras familias (por ejemplo, clasificadores basados en Gemma 4 sin el bucle recurrente) en la información proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente `basal-engine >= 3.0.5` en modo `--mode fp8`; no es compatible con runners estándar como vLLM, llama.cpp, Ollama o TGI.
- El modelo está diseñado para decisiones estructuradas sin generación de tokens, no para generación libre de texto ni conversación abierta.
- Idiomas soportados limitados a inglés y polaco; no se documenta soporte de español.
- No se han verificado tarjetas físicas de 32 GB; el rendimiento medido corresponde a una GPU de 96 GB.
- La memoria tras carga a concurrencia 16 asciende a 80,50 GiB, muy por encima de la VRAM lista de 31,17 GiB, lo que limita el despliegue en GPUs de 32 GB a concurrencias bajas.
- No se dispone de información sobre sesgos, tasa de alucinación ni volumen de datos de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero la dependencia del motor propietario `basal-engine` condiciona la explotación en producción.
- El recuento de descargas (25) y likes (1) es muy bajo, lo que indica una validación comunitaria escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Versión 16 bits: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Versión compacta: https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo anterior: https://huggingface.co/Remek/basal-omni-1.0-ultra
- Versión expert-edge: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Versión edge (12B): https://huggingface.co/Remek/basal-cortex-1.0-edge
