# staccs/gemma-3-27b-it-lecore-GGUF

## Resumen

`staccs/gemma-3-27b-it-lecore-GGUF` es una cuantización GGUF del modelo `google/gemma-3-27b-it`, publicada por el usuario independiente staccs dentro de su flota denominada "QwenCoin" y construida con su motor propio TensorFold. No se trata de un modelo nuevo ni de un fine-tune: es un export cuantizado del Gemma 3 de 27.000 millones de parámetros de Google, pensado para ejecutarse en llama.cpp, Ollama y LM Studio. El repo incluye dos ficheros: un Q4_K_M estándar de 16,55 GB y un "lecore-mix" de 11,69 GB que asigna a cada capa lineal un tipo de cuantización K-quant distinto (Q2_K, Q3_K, Q4_K o Q8_0) según una asignación medida por daño KL.

El interés práctico del artefacto es el fichero `lecore-mix`: reduce el peso a 10,88 GiB manteniendo, según los benchmarks del autor, un MMLU de 75,1 % y un GSM8K estricto de 89,0 %, frente al 68,0 % de un 3-bit afín simulado. Eso lo hace candidato a ejecutarse en GPUs de 24 GB (RTX 3090/4090) y en Macs de 36 GB, donde un Q4_K_M de 15,41 GiB también cabe pero con menos margen.

Conviene señalar que este export es solo texto: el torreón de visión del Gemma 3 original se ha eliminado, y la model card reconoce que no se ha generado ningún token con los loaders de TensorFold para ROCm, MLX o MPS (siguen en PRs abiertos). La licencia es la Gemma Terms of Use, con las restricciones que ello implica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, arquitectura `gemma3` en llama.cpp) |
| Parametros totales | 27.009.346.304 (27,0 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (la model card indica que no pudo dimensionar el KV cache por falta de config de atención usable) |
| Tipos de cuantizacion | Q4_K_M (estándar) y lecore-mix (mezcla por tensor: Q2_K, Q3_K, Q4_K, Q8_0) |
| Idiomas soportados | en (según metadatos del repo; el base Gemma 3 es multilingüe, pero este export declara solo inglés) |
| Licencia | Gemma Terms of Use (Google) |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |
| Tamano del repo | 31,3 GB |
| Tamano de ficheros | Q4_K_M: 16,55 GB (15,41 GiB); lecore-mix: 11,69 GB (10,88 GiB) |
| Modelo base | google/gemma-3-27b-it |
| Vision | eliminada (export solo texto) |
| Descargas | 1.531 |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 27B instruct de Google: un transformer decoder-only denso de 27.000 millones de parámetros. Este repositorio no entrena ni afina nada; solo cuantiza los pesos bf16 originales con los K-quants de llama.cpp. El fichero `lecore-mix` aplica una asignación por tensor basada en la medición de daño KL realizada por el autor (presumiblemente sobre el export MLX hermano, `staccs/gemma-3-27b-it-lecore-mlx`, que contiene las cifras de perplejidad medidas). Cada capa lineal recibe el K-quant cuyo ancho de bits coincide con el medido: 2→Q2_K, 3→Q3_K, 4→Q4_K, 8→Q8_0; embeddings y capa de salida siguen la asignación del export MLX.

La model card advierte de dos detalles técnicos relevantes: algunos anchos de tensor no son múltiplos de 256, por lo que llama.cpp puede caer a un tipo compatible para esos tensores, y el repo incluye un fichero `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre (el modo "circuits" figura como `pending bake`). No hay datos publicados sobre el número de tokens de entrenamiento del base ni sobre el proceso de RLHF/DPO, más allá de lo que documenta Google para Gemma 3.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: el autor reporta 89,0 % en GSM8K estricto con los pesos cuantizados, lo que sugiere que el mix preserva capacidad aritmética multi-paso.
- Conocimiento general: 75,1 % en MMLU 5-shot sobre subconjunto.
- Instrucciones: al derivar de `gemma-3-27b-it`, conserva el ajuste instructivo del base.
- Sin visión: el torreón visual fue eliminado en este export.
- Tool calling / function calling: no documentado en este repo; depende del base y del template de chat que se use en llama.cpp/Ollama.
- Capacidades de agente multi-paso: no documentadas específicamente para este export.
- Multilingüe: los metadatos declaran solo `en`; el base Gemma 3 soporta más idiomas, pero este export no lo garantiza.
- Modo thinking: no disponible en este export.

## Casos de uso

- Asistente conversacional local en inglés sobre GPU de consumo: el fichero `lecore-mix` (10,88 GiB) cabe en una RTX 4090 de 24 GB con margen para KV cache y permite conversaciones multi-turno sin depender de la nube.
- Despliegue en Mac de 36 GB: la model card indica explícitamente que en un Mac de 36 GB el fichero que cabe es el `lecore-mix`, lo que lo hace útil para desarrollo en Apple Silicon vía LM Studio o llama.cpp con Metal.
- Razonamiento matemático y resolución de problemas tipo GSM8K: con 89,0 % estricto en el subconjunto medido, es adecuado para tutores o asistentes de ejercicios aritméticos donde no se requiere visión.
- Generación de texto y redacción en pipelines batch: al ser GGUF y funcionar en llama.cpp, se puede integrar en scripts de generación masiva con `llama-cli` o `llama-server` sin infraestructura GPU dedicada.
- Evaluación comparativa de esquemas de cuantización: el par Q4_K_M vs lecore-mix permite a investigadores medir el impacto de la asignación por tensor frente a una cuantización uniforme, con los mismos pesos de origen.
- Prototipado de aplicaciones sobre Ollama: el comando `ollama run hf.co/staccs/gemma-3-27b-it-lecore-GGUF:Q4_K_M` permite tener el modelo operativo en minutos para pruebas de prompt engineering.
- Servicio pay-per-inference: el autor menciona x402 en aichat.fyi como vía de facturación por inferencia, aunque el repo no documenta el despliegue concreto.

## Benchmarks y rendimiento

Datos del autor (lm-eval-harness 0.4.9, pesos desquantizados a bf16 en GPU, subconjuntos con ruido de muestreo estimado de ±2–4 puntos):

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 75,1 % | 89,0 % | 89,0 % |
| 3-bit afín estándar, grupo 64 (simulado) | 75,3 % | 68,0 % | 74,0 % |

Advertencia: MMLU se midió sobre las 10 primeras preguntas de cada una de las 57 materias y GSM8K sobre los 100 primeros problemas del test, greedy, 320 tokens nuevos, sin plantilla de chat. No hay cifras de throughput ni latencia publicadas para este checkpoint ("No throughput numbers are published for this checkpoint").

## Requisitos de hardware

- VRAM para `lecore-mix`: 10,88 GiB de pesos; el autor clasifica el fit como válido en 24 GB, 36 GB y 128 GB (Strix Halo con pool HIP medido de 107,87 GiB).
- VRAM para `Q4_K_M`: 15,41 GiB de pesos; también cabe en 24 GB, 36 GB y 128 GB según la tabla del autor.
- El KV cache no se pudo dimensionar (falta config de atención usable), por lo que el presupuesto real es el tamaño del tier menos 2 GiB.
- GPUs recomendadas: RTX 3090/4090 (24 GB) para el `lecore-mix`; A100/H100 sobradas para cualquiera de los dos ficheros.
- Consumer GPU: sí, ambas caben en 24 GB; el `lecore-mix` deja más margen para contexto.
- Despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama, LM Studio. TensorFold (ROCm, MLX, MPS) aún no verificado: los loaders están en PRs abiertos y no se ha generado ningún token con ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| gemma-3-27b-it-lecore-GGUF (este) | 27,0 B | no disponible | 75,1 % (subconjunto) | 89,0 % strict | Gemma Terms | GGUF |
| google/gemma-3-27b-it (base bf16) | 27,0 B | no disponible en esta ficha | no disponible aquí | no disponible aquí | Gemma Terms | safetensors |
| Q4_K_M estándar del mismo base | 27,0 B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Gemma Terms | GGUF |
| 3-bit afín simulado (referencia del autor) | 27,0 B | no disponible | 75,3 % | 68,0 % strict | no aplica (simulación) | no aplica |

La comparativa rigurosa contra otros modelos de 27 B (p. ej. Qwen 2.5 32B o Mistral Large) no está disponible en la información proporcionada; el autor solo compara contra su propia simulación de 3-bit afín.

## Limitaciones y advertencias

- Export solo texto: el torreón de visión del Gemma 3 original se ha eliminado; no sirve para tareas de imagen.
- Idiomas: los metadatos declaran únicamente `en`; no se garantiza calidad en castellano ni en otros idiomas del base.
- Contexto: no se pudo determinar la longitud de contexto ni dimensionar el KV cache por falta de config de atención usable en el repo y en el base; planificar el despliegue con margen.
- Loaders TensorFold (ROCm, MLX, MPS) no verificados: no se ha generado ningún token con ellos; los PRs siguen abiertos.
- Fichero `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra y modo "circuits" en `pending bake`: no usar ese fichero en producción sin validación.
- Posible caída de tipos en tensores cuyo ancho no es múltiplo de 256: el resultado puede diferir del export MLX hermano.
- Benchmarks sobre subconjuntos (10 preguntas por materia en MMLU, 100 problemas en GSM8K) con ruido estimado de ±2–4 puntos: no tratarlos como cifras de referencia del modelo completo.
- Licencia Gemma Terms of Use y Prohibited Use Policy: revisar restricciones de uso comercial y de redistribución antes de integrar en producto.
- Riesgo de alucinación y sesgos: inherentes al base Gemma 3; este repo no añade mitigaciones.
- Autor independiente con 0 likes y 1.531 descargas: no hay validación comunitaria de la calidad del export; verificar los pesos antes de confiar en ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/gemma-3-27b-it-lecore-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-27b-it
- Espejo público del base usado: https://huggingface.co/unsloth/gemma-3-27b-it
- Export MLX hermano (con cifras de perplejidad): https://huggingface.co/staccs/gemma-3-27b-it-lecore-mlx
- Export HRR (gates): https://huggingface.co/staccs/gemma-3-27b-it-lecore-hrr
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Proyecto QwenCoin: https://github.com/staccDOTsol/qwencoin
- Perfil del autor en Hugging Face: https://huggingface.co/staccs
- Perfil del autor en GitHub: https://github.com/staccDOTsol
- Página del autor: https://huggingface.co/spaces/staccs/work
- Servicio de inferencia: https://aichat.fyi
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
