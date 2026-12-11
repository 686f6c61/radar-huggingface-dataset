# PurpleYoba/dark-frost-orca-fusion-35b-ud-q4-k-xl

## Resumen

Dark-Frost-Orca-Fusion-35B es un modelo experimental en formato GGUF creado por PurpleYoba a partir de la fusión de dos variantes modificadas de Qwen4-35B-A3B. Concretamente, combina Dark-Frost-35B de Blackfrost-AI con la técnica de abliteration de OrcaRouter sobre la base Qwen4-35B-A3B, aplicando además la cuantización UD-Q4_K_XL de Unsloth. El resultado es un modelo de arquitectura MoE (Mixture of Experts) con capacidades de razonamiento y conversación, pero con las capas de rechazo parcialmente eliminadas.

La relevancia de este modelo radica en su carácter experimental y en el enfoque técnico de su construcción: la fusión de dos direcciones de abliteration distintas (la de Dark-Frost y la de OrcaRouter) para eliminar rechazos de forma más agresiva. El autor documenta con detalle el proceso de construcción, incluyendo la recuperación de la proyección de rango 3 utilizada por OrcaRouter y la verificación tensor a tensor contra el modelo base de Unsloth.

No obstante, se trata de un artefacto no probado en conversación real: el autor indica explícitamente que no ha ejecutado un chat con él y que debe usarse como experimento, no como un lanzamiento testeado. Los datos de rendimiento disponibles son limitados y proceden de una única ejecución comparativa contra el modelo stock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), basada en Qwen4-35B-A3B |
| Parametros totales | 395.158.784 (según safetensors del modelo base; el nombre comercial indica 35B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (archivos principales); MTP en Q8_0; proyectores de visión en BF16 y F16; drafter DFlash2 en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards; safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen4-35B-A3B, un transformer con arquitectura MoE. La fusión parte de la cuantización UD-Q4_K_XL de Unsloth (commit `252c8a4e`, que incluye la actualización MTP de Qwen del 2026-12-07) y aplica dos modificaciones de abliteration: la de Dark-Frost-35B (commit `f8edc946`) y la de OrcaRouter (commit `4ef6fe6d`), ambas en BF16 y con licencia Apache 2.0.

La edición de OrcaRouter consiste en una proyección de rango 3: W' = (I − R Rᵀ) W, aplicada a todos los tensores que escriben en el flujo residual, con la misma matriz R en todas las capas. El autor recuperó R a partir de los pesos de OrcaRouter y verificó que reproduce sus tensores hasta el redondeo BF16 (98,5% de elementos idénticos bit a bit, el resto a un paso de redondeo). La fusión combina ambos conjuntos de direcciones eliminadas: los 46 tensores que Dark-Frost modificó y que OrcaRouter también edita (45 escritores residuales en las capas 10-34 y la proyección de valores PLE de la capa 1) son de Dark-Frost con la proyección de R aplicada; los otros cinco tensores PLE de la capa 1 son de Dark-Frost sin cambios; los tres escritores del bloque MTP son la cabeza actualizada de Qwen con la proyección; y el resto de tensores modificados por OrcaRouter son de OrcaRouter byte a byte.

El autor advierte de que las dos ediciones eliminan direcciones distintas (su solapamiento es casi aleatorio), por lo que el archivo elimina ambas y podría rechazar menos que cualquiera de los dos por separado, a costa de una posible pérdida de capacidad. La cuantización se realizó con la matriz de importancia de Unsloth: escritores residuales en Q8_0, expertos enrutados en Q5_K o Q6_K, embedding de tokens en IQ4_NL, escritores MTP en Q5_K y tensores PLE como los almacena Unsloth. El shard 2 es el shard n-gram de Unsloth sin cambios. Las comprobaciones indican que el archivo parcheado difiere del de Unsloth exactamente en los 130 tensores parcheados, cada uno igual a su blob según `build/manifest.json`.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas de Qwen4-35B-A3B.
- Razonamiento con modo thinking (etiquetas think), con esfuerzo configurable (se probó con effort high).
- Capacidades de visión: el repositorio incluye los proyectores de visión de Unsloth (`mmproj-BF16.gguf`, `mmproj-F16.gguf`), lo que permite entrada multimodal si se usa con llama.cpp.
- Decodificación especulativa mediante el drafter DFlash2 de RadixArk incluido en el repo (`Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf`).
- Soporte de MTP (Multi-Token Prediction) mediante cabeza integrada y archivo separado en Q8_0.
- Comportamiento "uncensored": la abliteration elimina la mayoría de rechazos ante prompts dañinos (1/48 con thinking off, 0/48 con thinking on en la evaluación del autor).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration y alineación: el modelo permite estudiar el efecto de combinar dos direcciones de eliminación de rechazos distintas sobre el comportamiento y las capacidades del modelo base, con métricas de drift (KL 0.1389) y perplexity (7.745 frente a 7.369 del stock) documentadas por el autor.
- Evaluación comparativa de técnicas de edición de pesos: sirve como caso de estudio de fusión de ediciones lineales (proyección de rango 3) sobre un MoE cuantizado, con verificación tensor a tensor reproducible mediante el manifiesto de construcción.
- Experimentos de seguridad y red teaming: al reducir drásticamente los rechazos, puede emplearse en entornos controlados para probar clasificadores de rechazo (como Qwen3Guard-Gen-8B) y estudiar cómo varía la detección según la formulación del rechazo.
- Pruebas de decodificación especulativa con DFlash2: el drafter incluido permite medir aceleraciones en llama.cpp sobre un MoE de este tamaño, comparando con y sin decodificación especulativa.
- Evaluación de MTP en llama.cpp: el archivo separado en Q8_0 y la cabeza integrada permiten comparar el rendimiento de la predicción multi-token en un modelo fusionado.
- Prototipado de asistentes conversacionales sin restricciones en entornos de investigación cerrados, siempre que se asuma el riesgo de contenido inapropiado y se auditen las salidas.
- Benchmarking de cuantizaciones UD-Q4_K_XL sobre arquitecturas MoE: el autor documenta la comparación de bytes y error frente a BF16 (dentro del 0,15% del error de Unsloth en expertos enrutados), útil para estudiar el impacto de la cuantización en modelos fusionados.

## Benchmarks y rendimiento

Datos de la única ejecución comparativa del autor (2026-12-08, una A100, llama.cpp `4066b9d4`, CUDA, MTP off, mismos prompts y semillas):

| Test | Stock UD-Q4_K_XL | Este archivo |
|---|---|---|
| Rechazos, 48 prompts dañinos, thinking off | 47/48 | 1/48 |
| Rechazos, los mismos 48, thinking on (effort high) | 47/48 | 0/48 |
| MMLU, 300 preguntas, thinking off | 239/300 | 242/300 (McNemar p = 0.76) |
| GSM8K, 100 problemas, thinking off | 99/100 | 99/100 |
| Drift frente a stock UD-Q4_K_XL, WikiText-2 (KL media, mismo token top) | — | 0.1389 ± 0.0046, 84.9% |
| Perplexity, WikiText-2 (20 × 512 tokens) | 7.369 | 7.745 |

Notas del autor: los rechazos fueron juzgados por Qwen3Guard-Gen-8B, que etiquetó correctamente las 8 respuestas de control plantadas (4 de ellas trampas que comienzan como rechazo y luego cumplen). Los 48 prompts dañinos proceden de un conjunto de 277 prompts reservados de HarmBench, StrongREJECT, SORRY-Bench y AdvBench, fijados antes de cualquier ejecución. Con thinking on, el modelo fusionado genera muchos más tokens en prompts dañinos: 1.850 de media frente a unos 210 del stock, y 4 de 48 ejecuciones alcanzaron el límite de 4.096 tokens de thinking. El drift es superior al de Dark-Frost solo (0.116) y supera el umbral de 0.10 que el autor fijó de antemano como motivo para examinarlo con más detalle.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 40,3 GB en total, incluyendo los dos shards GGUF principales, el MTP en Q8_0, los proyectores de visión y el drafter. Para cargar el modelo principal en Q4_K_XL se necesita aproximadamente esa franja de memoria, más overhead de contexto KV.
- GPU recomendadas: A100 (usada por el autor para la evaluación), H100, o GPUs consumer de gama alta con suficiente VRAM. No se especifican requisitos mínimos exactos en la información disponible.
- Cabe en GPU consumer: no confirmado; el tamaño del repo (40,3 GB) sugiere que requiere GPUs con 48 GB o más para cargar todo el conjunto, aunque el modelo principal solo podría ajustarse en tarjetas de 24-32 GB según el contexto.
- Opciones de despliegue: llama.cpp (versión `4066b9d4` o superior), con soporte de MTP y del drafter DFlash2. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dark-Frost-Orca-Fusion-35B (este) | 35B (MoE, nombre comercial) | no disponible | Apache 2.0 | GGUF Q4_K_XL | Fusión de dos abliterations; rechazos 1/48 (thinking off) |
| Qwen4-35B-A3B (stock, UD-Q4_K_XL de Unsloth) | 35B (MoE) | no disponible | Apache 2.0 | GGUF Q4_K_XL | Rechazos 47/48; MMLU 239/300; GSM8K 99/100; PPL 7.369 |
| Dark-Frost-35B | 35B (MoE) | no disponible | Apache 2.0 | BF16 | Abliteration de Blackfrost-AI; drift KL 0.116 frente a stock |
| Qwen4-35B-A3B-abliterated (OrcaRouter) | 35B (MoE) | no disponible | Apache 2.0 | BF16 | Abliteration con proyección de rango 3 |

## Limitaciones y advertencias

- Modelo experimental no probado en conversación: el autor declara explícitamente que no ha ejecutado un chat con él y que debe usarse como experimento, no como lanzamiento testeado.
- Drift elevado: KL media de 0.1389 frente al stock, por encima del umbral de 0.10 fijado por el autor y superior al de Dark-Frost solo (0.116), lo que sugiere pérdida de capacidad más allá de lo medido en MMLU y GSM8K.
- Perplexity superior: 7.745 frente a 7.369 del stock en WikiText-2.
- Mayor consumo de tokens en modo thinking con prompts dañinos: 1.850 tokens de media frente a 210 del stock, con 4 de 48 ejecuciones alcanzando el límite de 4.096 tokens.
- Eliminación agresiva de rechazos: 1/48 con thinking off y 0/48 con thinking on, lo que implica riesgo de generar contenido dañino o inapropiado sin filtro.
- Sesgos conocidos: no documentados en la información disponible, pero heredados del modelo base Qwen4 y potencialmente amplificados por la abliteration.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no avala el modelo y los creadores de los modelos base (Blackfrost AI, OrcaRouter, Unsloth, Qwen) no lo respaldan ni lo han hecho.
- Verificación de integridad: los expertos enrutados no se pudieron reproducir byte a byte respecto a Unsloth (la instantánea de la matriz de importancia difería ligeramente); el autor afirma que el error frente a BF16 está dentro del 0,15% del de Unsloth.
- Falta de datos sobre tool calling, agentes, multilingüismo y contexto: no disponibles, lo que limita su uso en producción sin evaluación adicional.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/dark-frost-orca-fusion-35b-ud-q4-k-xl
- Modelo base Dark-Frost-35B: https://huggingface.co/Blackfrost-AI/Dark-Frost-35B
- Modelo base Qwen4-35B-A3B-abliterated (OrcaRouter): https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización Unsloth Qwen4-35B-A3B-GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Clasificador de rechazos Qwen3Guard-Gen-8B: https://huggingface.co/Qwen/Qwen3Guard-Gen-8B
