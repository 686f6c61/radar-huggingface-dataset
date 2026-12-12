# Remek/basal-cortex-1.0-ultra

## Resumen

`basal-cortex-1.0-ultra` es un modelo de 31B parámetros desarrollado por Remek, construido sobre `google/gemma-4-31B-it` (licencia Apache-2.0), especializado en la toma de decisiones estructuradas tipadas en lugar de la generación de texto libre. En lugar de producir tokens de texto, el modelo emite decisiones tipadas: selección entre hasta 255 opciones (`choice`), sí/no (`noul`), puntuaciones ordinales (`score`), etiquetado múltiple (`multi`) y acciones con control de riesgo (`act`). Está orientado a decisiones de alto impacto en inglés y polaco, sin generar ningún token de texto.

La innovación principal es su arquitectura de transformer recurrente con profundidad variable: sus 60 capas físicas se organizan en un bloque de entrada de 15 capas, un núcleo recurrente compartido de 30 capas y un bloque de lectura final de 15 capas, con un bucle adaptativo que permite desplegar hasta 90 capas efectivas en preguntas difíciles. Esto sustituye el razonamiento mediante cadena de pensamiento textual por pasadas recurrentes internas, lo que reduce la latencia y el coste de inferencia.

El modelo requiere obligatoriamente el motor propietario `basal-engine >= 3.0.5` sobre GPUs NVIDIA, lo que limita su portabilidad frente a stacks estándar como vLLM o llama.cpp. Su relevancia actual radica en la propuesta de un paradigma alternativo para tareas de clasificación y decisión con control de riesgo mediante predicción conformal, aunque su adopción está condicionada por la dependencia de un runtime específico y una comunidad todavía incipiente (2 descargas en el momento de la ficha).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente (looped transformer) con profundidad recurrente; bloques de 15 + 30×T + 15 capas |
| Parámetros totales | 30.697.345.340 (≈31B) |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (16-bit), FP8 (`--mode fp8`), 4.5-bpw (edición compact) |
| Idiomas soportados | inglés (en), polaco (pl) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `basal`) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y reorganiza sus capas en una estructura recurrente de profundidad variable. Las 60 capas físicas se dividen en un Entry Block de 15 capas, un Shared Recurrent Core de 30 capas que puede ejecutarse hasta dos veces (T=2 en modo adaptativo por defecto) y un Final Readout Block de 15 capas, alcanzando hasta 90 capas efectivas. El bucle adaptativo usa un umbral de confianza (τ = 0.88): las preguntas con alta confianza salen tras la primera pasada, mientras que las de múltiples saltos ejecutan una segunda pasada por el núcleo recurrente.

El modelo incorpora predicción conformal para el control de riesgo en decisiones de tipo `act`, y una técnica opcional denominada `LoopCD` que ajusta ligeramente el rendimiento en el conjunto general de benchmarks. Las partes multimodales no utilizadas del modelo base se omiten de los checkpoints sin alterar las probabilidades de respuesta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Toma de decisiones tipadas estructuradas: selección entre hasta 255 opciones (`choice`), binaria sí/no (`noul`), puntuación ordinal (`score`), etiquetado múltiple (`multi`) y acciones con control de riesgo (`act`).
- Razonamiento multi-paso mediante pasadas recurrentes internas en lugar de cadena de pensamiento textual (sin etiquetas think ni tokens de texto generados).
- Control de riesgo mediante predicción conformal para decisiones de tipo `act`.
- Procesamiento bilingüe inglés y polaco.
- Clasificación de texto como tarea principal del pipeline.
- Modo adaptativo con salida temprana para preguntas de alta confianza y segunda pasada para preguntas difíciles.
- No se menciona soporte de tool calling, function calling ni capacidades de agente en la información disponible.
- No se mencionan capacidades de visión, audio ni otras modalidades (las partes multimodales del modelo base se omiten).

## Casos de uso

- Clasificación de tickets de soporte con enrutamiento tipado: el modelo puede asignar cada ticket a una de hasta 255 categorías (`choice`) sin generar texto, lo que reduce la latencia y facilita la integración en pipelines deterministas de atención al cliente.
- Moderación de contenido con decisión binaria y control de riesgo: el modo `act` con predicción conformal permite fijar umbrales de riesgo calibrados para decidir si un contenido se bloquea, se revisa o se publica.
- Triage clínico o legal asistido: la puntuación ordinal (`score`) permite clasificar casos por gravedad o prioridad en inglés y polaco, con la ventaja de no generar texto libre que requiera revisión adicional.
- Etiquetado múltiple en datasets: el modo `multi` permite asignar varias etiquetas por instancia, útil para anotación semiautomática de corpus bilingües en inglés y polaco.
- Sistemas de decisión de crédito o seguros: las decisiones de tipo `act` con control de riesgo conformal ofrecen una alternativa auditable a la generación de texto para flujos regulados.
- Enrutamiento de consultas en asistentes conversacionales: el modelo puede decidir a qué subagente o herramienta derivar una consulta (`choice`), actuando como clasificador de intención de baja latencia en el modo adaptativo.
- Evaluación de conformidad normativa: clasificación binaria (`noul`) de documentos frente a checklists regulatorios, con la ventaja de que el modelo no produce texto que pueda interpretarse como asesoramiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (mediciones reales servidas por el motor `/v1/systemone`):

| Modelo | Modo | Enterprise Decisions (6.000 tareas) | Enterprise Core Track | 21-Benchmark General Suite | VRAM GPU lista |
|---|---|---|---|---|---|
| `basal-cortex-1.0-max` (12B denso) | Bucle adaptativo | 78,73% | 84,25% | 71,63% | 34,4 GiB |
| `basal-cortex-1.0-edge` (12B Edge) | Edge adaptativo (fp8) | 78,59% | 84,07% | 71,32% | 13,3 GiB |
| `basal-cortex-1.0-expert` (26B MoE, 3,8B act) | Bucle adaptativo | 81,66% | 85,15% | 73,97% | 48,8 GiB |
| `basal-cortex-1.0-expert-edge` (26B MoE Edge) | Edge adaptativo (fp8) | 81,27% | 84,85% | 73,76% | 35,1 GiB |
| `basal-omni-1.0-ultra` (31B previo) | Pasada única (T=1) | 84,70% | 88,07% | 76,17% | ~68 GiB |
| **`basal-cortex-1.0-ultra` (31B denso)** | Base (T=1) | **87,83%** | 91,10% | **76,84%** | 72,8 GiB |
| **`basal-cortex-1.0-ultra` (31B denso)** | Bucle adaptativo (defecto) | **88,02%** | **91,42%** | **77,13%** | 84,9 GiB |
| **`basal-cortex-1.0-ultra` (31B denso)** | Bucle adaptativo + `LoopCD` | 87,96% | 91,37% | **77,28%** | 84,9 GiB |
| `basal-cortex-1.0-ultra-edge` (31B Edge) | Edge adaptativo (fp8) | **88,13%** | 91,24% | **77,19%** | **31,2 GiB** |
| `basal-cortex-1.0-ultra-compact` (31B Compact) | Compact 4,5-bpw (24 GB) | 87,02% | 90,36% | 76,39% | **20,6 GiB** |

Rendimiento declarado: 6,8 decisiones/s en modo base (T=1, 72,8 GiB BF16), 4,4 decisiones/s en la edición Edge (31,2 GiB), 6,9 decisiones/s en la edición Compact (20,6 GiB). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 72,8 GiB en BF16 para el modo base (T=1); 84,9 GiB en modo de bucle adaptativo por defecto; 31,2 GiB en la edición Edge con FP8; 20,6 GiB en la edición Compact de 4,5-bpw.
- GPU recomendadas: NVIDIA A100 80 GB o H100 para el checkpoint completo en BF16; la edición Edge cabe en una A100 40 GB o similar; la edición Compact cabe en una única GPU de 24 GB (por ejemplo, RTX 4090 o L4 de 24 GB).
- Cabe en GPU de consumo: solo la edición `ultra-compact` (20,6 GiB) en tarjetas de 24 GB; el checkpoint principal no cabe en GPUs de consumo.
- Opciones de despliegue: exclusivamente mediante `basal-engine >= 3.0.5` sobre GPUs NVIDIA, con `--mode fast` o `--mode fp8`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,8 decisiones/s (modo base), 4,4 decisiones/s (Edge FP8), 6,9 decisiones/s (Compact).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enterprise Decisions | Licencia | Runtime |
|---|---|---|---|---|---|
| `basal-cortex-1.0-ultra` | 31B denso | no disponible | 88,02% | Apache-2.0 | `basal-engine >= 3.0.5` |
| `basal-cortex-1.0-expert` | 26B MoE (3,8B act) | no disponible | 81,66% | Apache-2.0 | `basal-engine >= 3.0.5` |
| `basal-cortex-1.0-max` | 12B denso | no disponible | 78,73% | Apache-2.0 | `basal-engine >= 3.0.5` |
| `basal-omni-1.0-ultra` (previo) | 31B | no disponible | 84,70% | no disponible | no disponible |

No se dispone de comparaciones con modelos de otras familias (por ejemplo, clasificadores basados en Gemma, Llama o Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Dependencia exclusiva del motor propietario `basal-engine >= 3.0.5` sobre GPUs NVIDIA; las versiones anteriores del motor no pueden ejecutar el modelo y no hay soporte para stacks estándar de inferencia.
- El modelo no genera texto: solo emite decisiones tipadas, lo que lo inhabilita para tareas generativas, conversacionales o de resumen.
- Idiomas limitados a inglés y polaco; no se declara soporte para castellano ni otros idiomas.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en documentos largos.
- Riesgo de alucinación no evaluado en la información disponible; al ser un clasificador, el riesgo se traslada a decisiones incorrectas con alta confianza.
- Sesgos conocidos no documentados; al derivar de Gemma 4, puede heredar sesgos del modelo base.
- La licencia Apache-2.0 del checkpoint no cubre necesariamente el motor `basal-engine`, cuyo régimen de licencia no se especifica.
- Adopción muy baja (2 descargas, 0 likes) y ecosistema incipiente; sin garantías de mantenimiento a largo plazo.
- El rendimiento declarado procede de mediciones internas del autor con su propio motor y conjuntos de evaluación propietarios (Enterprise Decisions, 21-Benchmark General Suite), no de benchmarks estándar independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remek/basal-cortex-1.0-ultra
- Edición Edge: https://huggingface.co/Remek/basal-cortex-1.0-ultra-edge
- Edición Compact: https://huggingface.co/Remek/basal-cortex-1.0-ultra-compact
- Modelo max (12B): https://huggingface.co/Remek/basal-cortex-1.0-max
- Modelo expert (26B MoE): https://huggingface.co/Remek/basal-cortex-1.0-expert
- Modelo edge (12B): https://huggingface.co/Remek/basal-cortex-1.0-edge
- Modelo expert-edge (26B MoE): https://huggingface.co/Remek/basal-cortex-1.0-expert-edge
- Modelo previo basal-omni-1.0-ultra: https://huggingface.co/Remek/basal-omni-1.0-ultra
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
