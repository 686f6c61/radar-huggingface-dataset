# Xylolabs/clef-2-GSQ-RCO-GGUF

## Resumen

clef-2-GSQ-RCO-GGUF es una cuantización mixta de precisión no uniforme en formato GGUF del modelo Cloudflare/clef-2, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un modelo multimodal de decisión: recibe un estado (texto, JSON, imágenes o vídeo) junto con un esquema de preguntas tipadas y devuelve, en un único forward pass, probabilidades sobre las opciones permitidas de cada pregunta, sin generación libre de texto ni parseo de salida.

El backbone de clef-2 es Qwen/Qwen4-35B-A3B en BF16 (con su codificador visual), sobre el que se añade una cabeza de esquema conjunta que lee los estados ocultos finales y puntúa las opciones de todas las preguntas de forma conjunta. Los pesos completos declarados en el Hub son 35.896.231.808 parámetros, con arquitectura MoE.

La relevancia de esta publicación es práctica: ofrece pesos GGUF de entre 2,75 y 3,50 bits por peso (13,4-16,6 GB para el backbone), pensados para entornos con memoria limitada, acompañados de tablas de n-gramas cuantizadas, un proyector visual en Q8_0 y la cabeza de decisión original. La licencia heredada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (backbone Qwen/Qwen4-35B-A3B) con cabeza de esquema conjunta (joint schema head) y codificador visual |
| Parametros totales | 35.896.231.808 (pesos completos declarados en el Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta no uniforme GSQ-RCO: IQ3_S (3,50 bpw), IQ3_XXS (3,25 bpw), Q2_K_XL (3,00 bpw), IQ2_S (2,75 bpw); proyector visual Q8_0; tablas de n-gramas Q8_0 e IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (backbone y proyector visual), safetensors (joint_head.safetensors), tablas n-gram cuantizadas |

## Arquitectura y entrenamiento

El modelo base clef-2 combina un backbone MoE multimodal Qwen/Qwen4-35B-A3B en BF16, que incluye su codificador de visión, con una cabeza de esquema conjunta de tipo transformer. Esta cabeza lee los estados ocultos finales del backbone y puntúa de forma conjunta las opciones de todas las preguntas del esquema; la salida es un logit por opción permitida, al que se aplica softmax por pregunta para obtener probabilidades. El procesador es el de Qwen4, con soporte para imágenes y vídeo.

La cuantización de Xylolabs aplica asignaciones de precisión no uniformes por tensor (documentadas en `tensor-allocation/`), generadas con imatrix, y se acompaña de tablas de n-gramas cuantizadas compartidas (`ngram/clef-2-ngram-Q8_0.gguf`, 21,76 GB, o `ngram/clef-2-ngram-IQ4_NL.gguf`, 11,52 GB) que se cargan mediante la opción `--ple` de llama.cpp. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Decisión estructurada multimodal: recibe texto, JSON, imágenes o vídeo y devuelve probabilidades sobre opciones tipadas (`choice`, `score`, `noul`), sin generación libre de texto.
- Puntuación conjunta de múltiples preguntas en un solo forward pass, lo que permite razonamiento condicionado entre preguntas del mismo esquema.
- Comprensión de imágenes y vídeo mediante el codificador visual heredado de Qwen4 y el proyector Q8_0.
- Interfaz Jev/SystemOne (`POST /v1/systemone`) con respuestas por ID de pregunta, confianza y probabilidades por opción.
- Carga en llama.cpp con soporte de n-gramas cuantizados (`--ple`) y offload completo a GPU (`-ngl 99`).
- No soporta tool calling, agentes ni generación de texto libre, al no ser un modelo generativo.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica el mensaje del usuario en un departamento mediante preguntas `choice` con criterios definidos, devolviendo probabilidades por opción para umbralizar o escalar a revisión humana.
- Validación de facturas y documentos: a partir de un JSON extraído y de la imagen del documento, responde preguntas `noul` (por ejemplo, si el total supera un umbral) y `choice` sobre el estado del pago, con la ventaja de evaluar todas las preguntas en un único forward pass.
- Moderación y clasificación de contenido: esquemas de preguntas tipadas con opciones cerradas permiten obtener puntuaciones calibradas sin parseo de texto generado, lo que simplifica la integración en pipelines de producción.
- Control de calidad en vídeo: el soporte de vídeo del procesador Qwen4 permite responder preguntas estructuradas sobre clips (presencia de objetos, cumplimiento de protocolos) en una sola pasada.
- Extracción de campos con confianza: la salida `score` devuelve puntuación esperada, confianza y probabilidades por nivel, útil para decidir cuándo una extracción automática requiere revisión.
- Despliegue en entornos con VRAM limitada: las variantes IQ2_S (13,4 GB) e IQ3_XXS (15,5 GB) permiten ejecutar el backbone en GPU de consumo de gama alta o en servidores con una sola GPU de 16-24 GB, a costa de mayor KL medio (0,277 y 0,187 respectivamente).

## Benchmarks y rendimiento

Medidos en NVIDIA H200 con llama.cpp (`59b7165`, `-ngl 99`) y `ngram/clef-2-ngram-Q8_0.gguf` frente a BF16, sobre WikiText-2, chat, texto reservado y un benchmark de decisión de 81 preguntas:

| Cuantizacion | Tamano | bpw | KL medio | KL decision | Top-1 decision | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO IQ3_S | 16,613 GB | 3,50 | 0,154643 | 0,027059 | 91,36% | 6/7 |
| GSQ-RCO IQ3_XXS | 15,537 GB | 3,25 | 0,186956 | 0,010442 | 95,06% | 6/7 |
| GSQ-RCO Q2_K_XL | 14,462 GB | 3,00 | 0,228851 | 0,010457 | 93,83% | 6/7 |
| GSQ-RCO IQ2_S | 13,386 GB | 2,75 | 0,277169 | 0,017429 | 91,36% | 6/7 |

Los tamaños corresponden solo al backbone GGUF; deben sumarse las tablas de n-gramas (21,76 GB en Q8_0 o 11,52 GB en IQ4_NL), el proyector visual (0,61 GB) y la cabeza conjunta (0,22 GB).

## Requisitos de hardware

- VRAM estimada para el backbone: 13,4-16,6 GB según cuantización, más 11,5-21,8 GB de tablas de n-gramas si se cargan en GPU; el autor documenta `offload_ngram_to_cpu=True` en la interfaz Python para aliviar memoria.
- Proyector visual: 0,61 GB adicionales; cabeza de decisión: 0,22 GB.
- GPU recomendadas: el benchmark se realizó en NVIDIA H200; con las cuantizaciones de 2,75-3,50 bpw el backbone cabe en GPUs de consumo de 16-24 GB (por ejemplo, RTX 4090) si las tablas de n-gramas se mantienen en CPU o se usa la variante IQ4_NL.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--ple` y `--mmproj`), interfaz Python con `load_release_model` y `systemone`; SGLang figura como "coming soon" en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| clef-2-GSQ-RCO-GGUF | 35,9 B (MoE) | no disponible | Decision multimodal estructurada, GGUF 2,75-3,50 bpw | Apache-2.0 | Hugging Face (llama.cpp) |
| Cloudflare/clef-2 (BF16) | 35,9 B (MoE) | no disponible | Modelo base de decision multimodal | Apache-2.0 | Hugging Face |
| Cloudflare/clef | no disponible | no disponible | Modelo de decision predecesor, mismas interfaces Python y Jev/SystemOne | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35 B (MoE) | no disponible | LLM multimodal generativo, backbone de clef-2 | no disponible | Hugging Face |

La comparación con modelos generativos de propósito general no es directa: clef-2 no produce texto libre, sino probabilidades sobre opciones cerradas, por lo que su evaluación se realiza con KL frente a BF16 y precisión top-1 en el benchmark de decisión, no con benchmarks generativos.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni admite tool calling o razonamiento multi-paso abierto; solo responde a esquemas de preguntas tipadas.
- Las cuantizaciones publicadas están por debajo de 4,5 bpw y el propio autor las destina a entornos con memoria limitada; el KL medio frente a BF16 oscila entre 0,155 y 0,277, con degradación creciente al bajar de bits.
- El rendimiento en el benchmark de decisión es de 6/7 respuestas correctas en todas las variantes; no hay datos de benchmarks adicionales ni de idiomas distintos del inglés.
- Los idiomas soportados no están declarados; se desconoce el comportamiento multilingüe.
- La licencia Apache-2.0 se hereda del modelo base; deben revisarse las condiciones del backbone Qwen4 subyacente para uso comercial.
- Las tablas de n-gramas añaden entre 11,5 y 21,8 GB al despliegue, lo que puede duplicar los requisitos de memoria si se cargan en GPU.
- No hay información sobre sesgos, tasa de alucinación en las opciones ni longitud de contexto máxima.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-2-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Predecesor: https://huggingface.co/Cloudflare/clef
- Backbone: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
