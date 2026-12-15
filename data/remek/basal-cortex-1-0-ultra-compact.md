# Remek/basal-cortex-1.0-ultra-compact

## Resumen

`basal-cortex-1.0-ultra-compact` es un modelo derivado de `google/gemma-4-31B-it` desarrollado por Remek, especializado en toma de decisiones estructuradas sin generación de tokens (typed decisions): selección entre hasta 255 opciones, respuestas binarias, puntuaciones ordinales, etiquetado múltiple y decisiones con control de riesgo. Se distribuye como versión compacta pre-cuantizada a 4,5 bits por peso (formato de red reticular raíz `Had.16.3 + A_16`), con un tamaño de repositorio de 19,6 GB y un requisito de VRAM de 20,56 GiB, lo que permite desplegarlo en una única GPU de 24 GB.

La arquitectura es un transformer con profundidad recurrente (looped transformer) que ejecuta un bucle adaptativo de dos pasadas (`T=2`, umbral `τ=0,88`) con atención sobre conjunto de trabajo de tokens activos y lectura dispersa de códigos de opción. El modelo está orientado a inglés y polaco, se publica bajo licencia Apache 2.0 y requiere exclusivamente `basal-engine >= 3.0.5` para su servicio en GPU NVIDIA.

Su relevancia actual radica en que ofrece el rendimiento de un modelo de 31B (87,02 % en el conjunto Enterprise Decision Suite de 6.000 tareas) con menos del 25 % de la VRAM de la versión de 16 bits, lo que habilita su uso en hardware de gama alta de consumo y en entornos de producción con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (looped transformer), bucle adaptativo de dos pasadas y atención sobre conjunto de trabajo de tokens activos |
| Parametros totales | No disponible (el recuento de parámetros no está verificado; el modelo base es de 31B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4,5 bits por peso (formato físico `Had.16.3 + A_16` en proyecciones internas del decodificador y tabla de vocabulario; capas de frontera 0 y 59, puertas de bucle recurrente y adaptadores `Pass2LoRA` en 16 bits); etiqueta 8-bit |
| Idiomas soportados | Inglés (en), polaco (pl) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y lo transforma en un transformer de profundidad recurrente con un bucle adaptativo de dos pasadas (`T=2`, umbral `τ=0,88`). La inferencia no genera tokens de texto: produce decisiones tipadas mediante lectura dispersa de códigos de opción y atención sobre un conjunto de trabajo de tokens activos. La cuantización se aplica de forma física sobre las proyecciones internas del decodificador y la tabla de vocabulario enlazada, manteniendo en 16 bits las capas de frontera (0 y 59), las puertas del bucle recurrente y los adaptadores `Pass2LoRA`, de modo que los pesos se cargan directamente en GPU sin picos transitorios de memoria de 16 bits.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor menciona calibración conformal certificada (Clopper-Pearson) incluida en el repositorio (`CALIBRATION.json`) para el control de riesgo en decisiones de tipo `act`. El motor de inferencia `basal-engine 3.0.5` implementa rotación de activaciones `Had.16.3` fusionada en Tensor Cores, GEMMs `W4A16` con coalescencia y swizzling L2, proyecciones QKV fusionadas y atención global bidireccional sin máscara.

## Capacidades

- Toma de decisiones estructuradas sin generación de tokens: selección entre hasta 255 opciones (`choice`), respuestas binarias sí/no (`noul`), puntuaciones ordinales (`score`), etiquetado múltiple (`multi`) y decisiones con control de riesgo (`act`).
- Razonamiento en dos pasadas mediante bucle adaptativo recurrente con umbral de parada `τ=0,88`.
- Calibración conformal certificada (Clopper-Pearson) para control del riesgo en decisiones.
- Clasificación de texto como tarea principal del pipeline.
- Capacidades multilingües limitadas a inglés y polaco.
- No se dispone de información sobre soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Enrutamiento de solicitudes en atención al cliente: el modelo clasifica cada consulta entre hasta 255 categorías predefinidas en una sola pasada, sin generar texto, lo que reduce la latencia y el coste computacional frente a un modelo generativo.
- Moderación de contenido con control de riesgo: las decisiones de tipo `act` con calibración conformal permiten fijar umbrales de riesgo estadísticamente garantizados para escalar o bloquear contenido.
- Clasificación documental en flujos empresariales: asignación de etiquetas múltiples (`multi`) a documentos en inglés o polaco dentro de pipelines de gestión documental.
- Evaluación ordinal de calidad: uso de `score` para puntuar reseñas, respuestas o candidatos en procesos de selección con escala ordenada.
- Filtrado previo en pipelines de recuperación aumentada: el modelo decide en una pasada si un fragmento recuperado es relevante (`noul`) antes de invocar un modelo generativo, ahorrando coste y latencia.
- Despliegue en hardware de gama alta de consumo: al caber en 20,56 GiB de VRAM, puede ejecutarse en una única GPU de 24 GB para servicios de clasificación de alta concurrencia con 6,9 decisiones por segundo a concurrencia 16.

## Benchmarks y rendimiento

| Conjunto | Tareas | Resultado |
|---|---|---|
| Enterprise Decision Suite | 6.000 | 87,02 % |
| Enterprise Core Track | No disponible | 90,36 % |
| 21-Benchmark General Suite | 83.227 | 76,39 % |
| Throughput a concurrencia 16 | No aplica | 6,9 dec/s |
| Latencia p50 en solicitud corta | No aplica | 202,6 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: 20,56 GiB en GPU tras la carga (verificado bajo un límite estricto de 24,0 GiB).
- GPU recomendadas: una única GPU NVIDIA de 24 GB o superior con arquitectura `sm_80+` (Ampere, Ada, Hopper o Blackwell).
- Cabe en GPU de consumo: sí, en modelos de 24 GB como la RTX 4090 (arquitectura Ada). No cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: exclusivamente `basal-engine >= 3.0.5` en GPU NVIDIA, con `--mode fast` (por defecto en CUDA) o `--mode fp8`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,9 decisiones por segundo a concurrencia 16 y 202,6 ms de latencia p50 en solicitudes cortas.
- Tamaño de descarga: 19,6 GB (18,28 GiB).

## Comparativa con modelos similares

| Modelo | Parámetros | Precisión y modo | Tamaño de repo | Enterprise Decisions | Core Track | Suite general | Throughput (c=16) | VRAM |
|---|---|---|---|---|---|---|---|---|
| `basal-cortex-1.0-ultra-compact` | 31B | 4,5 bpp, `--mode fast` | 19,6 GB | 87,02 % | 90,36 % | 76,39 % | 6,9 dec/s | 20,6 GiB |
| `basal-cortex-1.0-ultra` | 31B | 16 bits, `--mode fast` | 62,3 GB | 88,02 % | 91,42 % | 77,13 % | 5,9 dec/s | 84,9 GiB |
| `basal-cortex-1.0-ultra-edge` | 31B | Edge, `--mode fp8` | 68,2 GB | 88,13 % | 91,24 % | 77,19 % | 4,4 dec/s | 31,2 GiB |
| `basal-cortex-1.0-expert-compact` | 26B MoE | 4,5 bpp, `--mode fast` | 13,70 GiB | No disponible | No disponible | No disponible | 2,17× Expert | 13,68 GiB |
| `basal-cortex-1.0-max` | 12B | 16 bits, `--mode fast` | 24,5 GB | 78,73 % | 84,25 % | 71,63 % | 14,8 dec/s | 34,4 GiB |

La versión compacta de 31B pierde aproximadamente un punto porcentual en precisión frente a la versión de 16 bits, pero reduce la VRAM de 84,9 GiB a 20,6 GiB y mejora el throughput de 5,9 a 6,9 decisiones por segundo. Frente a `basal-cortex-1.0-max` (12B), gana más de 8 puntos en Enterprise Decisions con menos VRAM.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información sobre sesgos evaluados por el autor.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el riesgo se traslada a decisiones incorrectas en la clasificación; la calibración conformal mitiga parcialmente este riesgo en decisiones `act`.
- Limitaciones de idioma: solo inglés y polaco; no se garantiza el rendimiento en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `google/gemma-4-31B-it` debe cumplir su propia licencia, que no se detalla en la información disponible.
- Dependencia de motor: requiere exclusivamente `basal-engine >= 3.0.5` en GPU NVIDIA; no hay soporte documentado para otros motores de inferencia, lo que limita la portabilidad.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para entradas largas.
- Recuento de parámetros no verificado: no debe inferirse el tamaño de pesos ni la VRAM a partir del recuento de parámetros.
- El modelo está orientado a decisiones estructuradas, no a generación de texto, diálogo abierto ni razonamiento generativo.

## Enlaces

- Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Versión completa: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Versión edge: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Versión max: https://huggingface.co/Remek/basal-cortex-1.0-max
- Versión max compact: https://huggingface.co/Remek/basal-cortex-1.0-max-compact
- Versión expert: https://huggingface.co/Remek/basal-cortex-1.0-expert
- Versión expert edge: https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Versión expert compact: https://huggingface.co/Remek/basal-cortex-1.0-expert-compact
- Versión omni: https://huggingface.co/Remek/basal-omni-1.0-ultra
