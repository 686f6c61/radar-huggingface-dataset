# rarevector/gemma-4-31B-it-VectorCut-BF16

## Resumen

gemma-4-31B-it-VectorCut-BF16 es una variante quirúrgicamente modificada del modelo multimodal google/gemma-4-31B-it, publicada por el usuario rarevector bajo el paraguas de Rare Vector Labs. El objetivo declarado del autor es eliminar los disparadores de rechazo (refusals) del modelo original sin degradar su inteligencia, su capacidad de razonamiento, su visión ni su "voz" expresiva. Para ello aplica una intervención localizada sobre 99 tensores gated-MLP (33 "interruptores de rechazo") y deja intactos el backbone de atención, las layer norms, los embeddings y los 356 tensores de visión.

El modelo conserva la arquitectura densa de 31B parámetros de Gemma 4, con una ventana de contexto de 256K tokens y capacidad image-text-to-text. Según la model card, 1.089 de los 1.188 tensores permanecen bit a bit idénticos al checkpoint original, verificado mediante checksums SHA-256 por tensor. El checkpoint maestro está en BF16 y no incluye pesos MTP (multi-token prediction) para mantener compatibilidad limpia con transformers, vLLM y procesos de cuantización posteriores.

Es relevante ahora porque representa un enfoque alternativo a la "abliteración global" convencional: en lugar de reescribir direcciones de rechazo en todo el modelo, limita el cambio a un subconjunto de tensores y publica evidencia de preservación de capacidades (benchmarks lm_eval sobre gsm8k_cot e ifeval). Está pensado para escritores creativos, investigadores y desarrolladores que necesitan un modelo multimodal de gran contexto sin rechazos espurios que interrumpan sesiones largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text), basado en Gemma 4 |
| Parametros totales | 31.273.086.512 (31,27B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 256K tokens (según model card) |
| Tipos de cuantizacion | BF16 (checkpoint maestro); variantes MLX 8-bit, 6-bit y 4-bit publicadas por el mismo autor |
| Idiomas soportados | 35+ idiomas (en, de, fr, es, it, pt, nl, pl, ru, uk, cs, sv, da, fi, no, tr, ar, he, hi, bn, ta, te, ur, vi, th, id, ms, zh, ja, ko, el, ro, hu, bg, fa, sw, tl); preentrenado en 140+ idiomas |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16); variantes MLX en repos separados |

## Arquitectura y entrenamiento

El modelo parte del checkpoint google/gemma-4-31B-it, un transformer denso multimodal con encoder de visión y capacidad de razonamiento paso a paso (thinking mode). La modificación de VectorCut no introduce fine-tuning, datos sintéticos ni merges de pesos: aplica una intervención localizada sobre 99 tensores gated-MLP que el autor identifica como "interruptores de rechazo" (33 switches). El resto de la red, incluidos los 356 tensores de visión y todas las capas de atención, se mantiene bit a bit idéntico al original, según verificación SHA-256 por tensor.

El checkpoint BF16 no incorpora pesos MTP; para decodificación especulativa en BF16 el autor recomienda emparejarlo con el asistente oficial google/gemma-4-31B-it-assistant o su variante MLX. Las versiones MLX 8-bit, 6-bit y 4-bit sí incluyen MTP de forma automática. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base ni la composición del dataset, más allá de la mención a preentrenamiento en 140+ idiomas y a un proceso de alineación instruccional (it) en el modelo original.

## Capacidades

- Generación de texto y razonamiento paso a paso con modo thinking integrado (etiquetas think).
- Capacidades matemáticas: 96,66% de exact match estricto en gsm8k_cot según la model card.
- Seguimiento de instrucciones: 93,05% de precisión estricta a nivel de instrucción en ifeval.
- Visión multimodal: pipeline image-text-to-text con 356 tensores de visión intactos en BF16.
- Soporte multilingüe amplio: 35+ idiomas declarados, preentrenamiento en 140+.
- Contexto largo: ventana de 256K tokens para recuperación y conversaciones extensas.
- Escritura creativa y worldbuilding sin rechazos espurios, según el objetivo declarado del autor.
- Compatibilidad con transformers y vLLM para despliegue estándar.
- Decodificación especulativa disponible solo si se empareja con el asistente MTP oficial (no incluido en BF16).
- No se documenta en la información disponible soporte explícito de tool calling o function calling, ni capacidades de audio.

## Casos de uso

- Escritura de ficción y worldbuilding: el modelo mantiene la voz expresiva y el razonamiento del Gemma 4 original, con rechazos reducidos, lo que permite sesiones largas de narrativa sin interrupciones por contenido sensible; los 256K de contexto permiten arrastrar biblias de personajes y arcos argumentales completos.
- Investigación en seguridad y alineación: sirve como sujeto de estudio para analizar qué tensores concretos controlan los comportamientos de rechazo, dado que el autor publica el mapa de intervención (99 tensores gated-MLP) y verificaciones SHA-256 por tensor.
- Análisis de documentos largos con imágenes: la ventana de 256K y el encoder de visión intacto permiten procesar informes, contratos o papers con figuras y tablas en una sola pasada.
- Asistente multilingüe: con 35+ idiomas declarados, es adecuado para atención al cliente o traducción asistida en entornos europeos y de Asia-Pacífico, incluyendo lenguas de bajos recursos como sw, tl o ur.
- Generación de código y razonamiento técnico: el modo thinking y el rendimiento en gsm8k_cot lo hacen viable para tareas de resolución de problemas y explicación de código, aunque no se documenta tool calling.
- Prototipado en Apple Silicon: las variantes MLX 8/6/4-bit con MTP integrado permiten desplegar el modelo en estaciones Mac para experimentación local sin GPU dedicada.
- Fine-tuning downstream: al ser un checkpoint BF16 limpio y compatible con transformers, sirve como base para ajustes específicos de dominio sin arrastrar artefactos de cuantización.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan la variante 8-bit (oQ8e-mtp) derivada de este maestro BF16 contra el Gemma 4 31B estándar en 8-bit, con lm_eval v0.4.13, temperature=0.0 y 1.860 muestras totales.

| Tarea | Métrica | VectorCut 8-bit | Baseline 8-bit | Delta |
|---|---|---:|---:|---:|
| gsm8k_cot (n=1.319) | exact_match, strict | 96,66% | 96,74% | -0,08 pp |
| gsm8k_cot (n=1.319) | exact_match, flexible | 96,44% | 96,51% | -0,08 pp |
| ifeval (n=541) | inst_level_loose_acc | 94,60% | 94,72% | -0,12 pp |
| ifeval (n=541) | inst_level_strict_acc | 93,05% | 93,05% | Empate |
| ifeval (n=541) | prompt_level_loose_acc | 92,24% | 92,24% | Empate |
| ifeval (n=541) | prompt_level_strict_acc | 90,02% | 90,02% | Empate |

No se publican en la información disponible resultados de MMLU, HumanEval ni benchmarks multimodales (MMMU, DocVQA) para este checkpoint.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 62,5 GB solo para pesos (31,27B × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 80 GB para inferencia cómoda con contexto largo.
- GPU recomendadas para BF16: A100 80GB, H100 80GB, H200, o configuraciones multi-GPU (2× A6000 48GB, 2× RTX 4090 24GB con tensor parallelism).
- Cuantización 8-bit: alrededor de 31-35 GB, cabe en una A100 40GB o en 2× RTX 4090; las variantes MLX 8-bit están pensadas para Apple Silicon con memoria unificada de 48 GB o más.
- Cuantización 4-bit: alrededor de 16-18 GB, viable en una RTX 4090 24GB o en Mac con 24 GB unificados.
- Opciones de despliegue: transformers (nativo), vLLM (soportado según la model card), MLX/oMLX para Apple Silicon; llama.cpp, Ollama y TGI no se mencionan explícitamente en la información disponible.
- Decodificación especulativa: requiere emparejar el BF16 con google/gemma-4-31B-it-assistant o mlx-community/gemma-4-31B-it-assistant-bf16; las variantes MLX ya la incluyen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Notas |
|---|---|---:|---|---|---|
| gemma-4-31B-it-VectorCut-BF16 | 31,27B denso | 256K | Sí (visión) | apache-2.0 | Modificación quirúrgica de rechazos, 1.089/1.188 tensores idénticos al original |
| google/gemma-4-31B-it (base) | 31,27B denso | 256K | Sí (visión) | Gemma license (según modelo original) | Modelo upstream sin modificar; rechazos estándar |
| Variantes MLX del mismo autor (8/6/4-bit) | 31,27B denso | 256K | Sí (visión) | apache-2.0 | Misma intervención, cuantizadas para Apple Silicon, con MTP integrado |
| Abliteraciones globales convencionales de Gemma 4 31B | 31,27B denso | 256K | Variable (a menudo visión dañada) | Variable | El autor las cita como referencia negativa por pérdida de razonamiento o visión |

No se dispone en la información proporcionada de comparaciones numéricas con otros modelos de 30B (p. ej. Qwen, Llama) en las mismas tareas.

## Limitaciones y advertencias

- La eliminación de rechazos es intencionada: el modelo puede generar contenido que el Gemma 4 original bloquearía; el despliegue en producción requiere filtros externos y políticas de uso claras.
- Riesgo de alucinación inherente al modelo base; no se documenta mitigación adicional en esta variante.
- La licencia declarada es apache-2.0, pero al derivar de google/gemma-4-31B-it conviene verificar los términos de la licencia Gemma del modelo original antes de uso comercial, ya que pueden imponer restricciones adicionales.
- Los benchmarks publicados se refieren a la variante 8-bit derivada, no al maestro BF16 directamente; no hay evaluación independiente de terceros.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.
- El checkpoint BF16 no incluye MTP; la decodificación especulativa requiere un asistente externo.
- El modelo tiene 40 descargas y 0 likes en el momento de la ficha: es un artefacto reciente y de baja validación comunitaria.
- La verificación SHA-256 la aporta el propio autor; no hay auditoría externa publicada.
- El contexto de 256K puede degradar la calidad de recuperación en los extremos de la ventana; no se publican resultados de needle-in-a-haystack.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rarevector/gemma-4-31B-it-VectorCut-BF16
- Repositorio del autor: https://huggingface.co/RareVector
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Asistente MTP oficial: https://huggingface.co/google/gemma-4-31B-it-assistant
- Asistente MTP en MLX: https://huggingface.co/mlx-community/gemma-4-31B-it-assistant-bf16
- Variante MLX 8-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/RareVector/gemma-4-31B-it-VectorCut-MLX-4bit
- Apoyo al autor: https://ko-fi.com/rarevector
