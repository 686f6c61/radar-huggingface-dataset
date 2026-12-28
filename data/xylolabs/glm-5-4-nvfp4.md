# Xylolabs/GLM-5.4-NVFP4

## Resumen

GLM-5.4-NVFP4 es una cuantización en formato NVFP4 (4 bits, punto flotante de precisión reducida para Tensor Cores de NVIDIA) del modelo GLM-5.4-BF16, desarrollado por Xylolabs y distribuida para su uso con vLLM. El modelo original pertenece a Z.ai (Zhipu AI) y es su primer modelo insignia construido sobre la arquitectura Loop Transformer, con un diseño híbrido que alterna capas transformer y un mecanismo de bucle iterativo ("looped-model") que le permite aproximar capacidades de modelos de mayor tamaño.

La ficha de Xylolabs documenta una comparativa directa, medida en divergencia KL frente al modelo BF16 de referencia sobre H200, contra otras dos cuantizaciones NVFP4 del mismo modelo (Inferact y RadixArk). Con 466,1 GB de pesos, Xylolabs reporta la KL más baja de las tres: 0,0216/0,0211 frente a 0,0276/0,0277 y 0,0305/0,0308, además de un Top-1 del 96,3 % (porcentaje de coincidencia de token generado con el modelo original). Es, por tanto, una opción orientada a despliegue multiusuario en clústeres de GPU con tensor parallelism de 4 vías.

La relevancia práctica reside en que la cuantización NVFP4 reduce el requisito de memoria del modelo BF16 a alrededor de 109,2 GiB por GPU en una configuración de 4x H200, con espacio para 142.662 tokens de contexto según las instrucciones del autor. El modelo es multimodal (texto e imagen), soporta razonamiento explícito y tool calling, y está disponible en inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (transformer con bucle iterativo + MoE), multimodal image-text-to-text |
| Parametros totales | No disponible (el autor indica que GLM-5.4 alcanza niveles de inteligencia comparables a modelos de 2T-3T de parámetros, pero no publica el recuento exacto) |
| Parametros activos | No disponible (el modelo es MoE y el repositorio tiene la etiqueta "moe", pero no se proporciona el número de parámetros activos) |
| Longitud de contexto | 131.072 tokens según la configuración recomendada; 142.662 tokens de contexto caben en memoria en el documento de 4x H200; 65.536 tokens si se activa la decodificación especulativa MTP |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante) para pesos; etiqueta "8-bit" en el repositorio; precisión alternativa BF16 disponible en el modelo base zai-org/GLM-5.4-BF16 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | GLM-5.4 License (licencia propietaria / "other") |
| Formato de pesos | safetensors (repositorio de 466,2 GB, compatible con vLLM) |

## Arquitectura y entrenamiento

La model card del modelo base describe a GLM-5.4 como un *Looped Transformer*: en lugar de apilar un número fijo de capas, el modelo ejecuta un bloque de capas en un bucle iterativo, lo que permite aumentar la profundidad efectiva de razonamiento sin escalar linealmente el número de parámetros almacenados. El modelo está etiquetado como MoE y multimodal (pipeline `image-text-to-text`), con soporte de tool calling y razonamiento explícito (etiquetas think), y dispone de una estructura de decodificación especulativa basada en MTP (*multi-token prediction*, 3 tokens especulativos según la configuración recomendada).

Los detalles del entrenamiento (número de tokens, composición del dataset, si hubo RLHF, DPO u otra fase de postentrenamiento) no están disponibles en la información proporcionada. La cuantización NVFP4 realizada por Xylolabs se describe mediante la etiqueta `modelopt` (NVIDIA Model Optimizer) y se compara contra el modelo BF16 de origen usando divergencia KL en cinco textos de evaluación (dos conjuntos de respuestas conversacionales, WikiText-2 y un conjunto held-out), quedando validada su fidelidad en términos de Top-1 de generación (96,3 %). Tampoco se detalla el método de cuantización exacto (calibración, capas excluidas, granularidad de bloque) más allá de la referencia a `BENCHMARKS.md` en el repositorio.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidades multimodales de entrada imagen + texto (`image-text-to-text`): descripción, respuesta a preguntas sobre imágenes y diálogo mixto imagen/texto (el autor exige `VLLM_USE_RUST_FRONTEND=1` para gestionar imágenes).
- Modo de razonamiento explícito con etiquetas think y control del esfuerzo de razonamiento mediante `reasoning_effort` (`low`, como ejemplo en la model card) con el fin de reducir la fase de pensamiento.
- Tool calling y function calling con parser específico `glm47` (`--tool-call-parser glm47`).
- Auto tool choice (`--enable-auto-tool-choice`) para que el modelo decida cuándo invocar herramientas.
- Resolución de tareas multi-paso y agentes (la model card menciona "coding agent" y "agentic engineering").
- Generación de código y tareas de "Generalized Coding" (concepto acuñado por Z.ai para GLM-5.4).
- Decodificación especulativa MTP (*multi-token prediction*) para acelerar la generación: 3 tokens especulativos.

## Casos de uso

- Atención al cliente multimodal automatizada: el modelo acepta imagen y texto en la misma conversación, mantiene contextos de hasta 131.072 tokens y permite activar un esfuerzo de razonamiento bajo para respuestas rápidas en producción.
- Asistentes de codificación en IDE o CLI: la configuración recomendada incluye parsers de tool calling y auto tool choice, lo que permite integrar el modelo como "coding agent" que edita ficheros, ejecuta comandos o consulta APIs.
- Despliegue de agentes multi-paso con acceso a herramientas: la combinación de razonamiento explícito, tool calling y MTP permite construir pipelines de decisión secuencial con latencia contenida (127-168 tokens/s en una sola petición con MTP).
- Procesamiento de documentos e imágenes con contexto largo: el pipeline `image-text-to-text` con 131.072 tokens de contexto permite enviar imágenes junto con transcripciones o informes extensos.
- Servicio de inferencia OpenAI-compatible: vLLM expone un endpoint `vllm/vllm-openai`, por lo que el modelo se puede integrar fácilmente en aplicaciones existentes que hablen el protocolo OpenAI.
- Evaluación de fidelidad de cuantización: los datos KL y Top-1 permiten usar este modelo como referencia en estudios sobre cuantización NVFP4, comparándolo con las variantes de Inferact y RadixArk.
- Búsqueda en bolsa de trabajo de código y pruebas de reproducción: el repositorio incluye `BENCHMARKS.md` y la comparativa KL, útil para replicar experimentos en H200 y comparar otras cuantizaciones.

## Benchmarks y rendimiento

La model card del autor proporciona una comparativa de cuantizaciones NVFP4 frente al modelo BF16 de referencia (GLM-5.4-BF16), midiendo divergencia KL (menor es mejor) y Top-1 (coincidencia de token generado con el modelo original, mayor es mejor):

| Cuantización | Tamaño | KL replies A | KL replies B | KL WikiText-2 | KL held-out | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Inferact NVFP4 | 440,5 GB | 0,0305 | 0,0308 | 0,0706 | 0,0545 | 95,5 % |
| RadixArk NVFP4 | 466,1 GB | 0,0276 | 0,0277 | 0,0591 | 0,0482 | 95,6 % |
| **Xylolabs NVFP4** | 466,1 GB | **0,0216** | **0,0211** | **0,0440** | **0,0378** | **96,3 %** |

No se han publicado en la información proporcionada resultados de benchmarks de rendimiento (MMLU, HumanEval, GSM8K, etc.) para el modelo base GLM-5.4-BF16 ni para esta cuantización. El autor remite a `BENCHMARKS.md` para detalles adicionales (textos utilizados, método y velocidad), no reproducidos aquí.

## Requisitos de hardware

- Memoria por GPU: 109,2 GiB por GPU en la configuración recomendada de 4x NVIDIA H200 con `--tensor-parallel-size 4`, `--gpu-memory-utilization 0.92` y `--max-model-len 131072`; según el autor, deja espacio para 142.662 tokens de contexto.
- Memoria total del repositorio: 466,2 GB de pesos safetensors, lo que exige, como mínimo, un nodo con varias H200 o GPUs de memoria equivalente (no cabe en una única GPU consumer ni de gama enterprise de 80 GB).
- GPU recomendadas: 4x NVIDIA H200 en una sola máquina (configuración validada y documentada por el autor). El autor no menciona compatibilidad con A100, H100 ni otras GPU, solo hace referencia a H200; la cuantización NVFP4 requiere Tensor Cores con soporte de FP4 (arquitectura Blackwell o posterior), por lo que el uso en H100/A100 no está garantizado según la información disponible.
- GPU consumer: no cabe en GPUs de consumo (RTX 4090, 5090, etc.) ni en configuraciones domésticas razonables, dada la memoria total precisada (109,2 GiB por GPU en un mínimo de 4 GPU).
- Opciones de despliegue: vLLM mediante la imagen `vllm/vllm-openai:glm54` (o una build que soporte el modelo; el autor indica que ninguna release lo carga todavía), con `VLLM_USE_RUST_FRONTEND=1` y `VLLM_ENGINE_READY_TIMEOUT_S=3600` para el primer arranque. El modelo base soporta también SGLang, TokenSpeed y Transformers, según la model card de Z.ai; la cuantización NVFP4 de este repositorio está documentada solo para vLLM.
- Latencia y throughput: 127-168 tokens por segundo por petición con MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`) y `--max-model-len 65536`; 65 tokens por segundo sin MTP y con `--max-model-len 131072` en una sola petición.
- Carga paralela: `--max-num-seqs 16` en la configuración recomendada, orientado a concurrencia moderada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs GLM-5.4-NVFP4 (esta ficha) | No disponible (Loop Transformer + MoE, modelo base GLM-5.4) | 131.072 tokens | KL 0,0216 / Top-1 96,3 % frente a BF16 | GLM-5.4 License | Hugging Face, 466,1 GB, vLLM |
| RadixArk GLM-5.4-NVFP4 | Igual que GLM-5.4 | Igual que GLM-5.4 | KL 0,0276 / Top-1 95,6 % frente a BF16 | GLM-5.4 License | Hugging Face, 466,1 GB |
| Inferact GLM-5.4-NVFP4 | Igual que GLM-5.4 | Igual que GLM-5.4 | KL 0,0305 / Top-1 95,5 % frente a BF16 | GLM-5.4 License | Hugging Face, 440,5 GB |
| zai-org GLM-5.4-BF16 | No disponible | No disponible | Referencia (KL 0 y Top-1 100 % por definición) | GLM-5.4 License | Hugging Face (modelo base) |

Las tres son cuantizaciones NVFP4 del mismo GLM-5.4 y comparten licencia, idiomas y arquitectura; la diferencia se reduce a tamaño, fidelidad KL y disponibilidad en memoria. No se dispone de información sobre modelos comparables de otros fabricantes (por ejemplo, otros MoE multimodales con Loop Transformer), por lo que no se incluyen.

## Limitaciones y advertencias

- Idiomas: solo inglés y chino según la metadata; el castellano no está declarado como idioma soportado y no hay evaluación de rendimiento en castellano.
- Contexto y hardware: pese al contexto nominal de 131.072 tokens, el uso efectivo está acotado por la memoria disponible; con 4x H200 el autor cifra 142.662 tokens de hueco, por lo que cualquier despliegue con menos GPUs o memoria tendrá que reducir `--max-model-len`.
- Cuantización NVFP4: introduce pérdida de fidelidad frente a BF16. La KL media ronda 0,02-0,04 y el Top-1 es 96,3 %, lo que implica entre un 3 % y un 4 % de tokens generados distintos del modelo original; el impacto aguas abajo en tareas complejas de razonamiento no está cuantificado en la información disponible.
- Requisitos específicos de vLLM: la cuantización requiere activar `VLLM_USE_RUST_FRONTEND=1` (imprescindible para imágenes), `VLLM_ENGINE_READY_TIMEOUT_S=3600` en el primer arranque y una build de vLLM que soporte el modelo; el autor advierte de que ninguna release actual lo carga todavía.
- Tool calling y razonamiento: dependen de parsers concretos (`glm47`), por lo que clientes que dependan de formatos de tool calling distintos pueden requerir adaptación.
- Licencia: es la GLM-5.4 License, no una licencia open source estándar (no es Apache 2.0 ni MIT). El uso comercial y las restricciones aplicables deben revisarse en `LICENSE` y `NOTICE` del repositorio antes de su explotación en producción.
- Metadatos inconsistentes: el repositorio incluye la etiqueta `8-bit` a la vez que `nvfp4` y no publica el recuento total de parámetros, por lo que no se podem inferir el tamaño real ni el número de parámetros activos del modelo.
- Rendimiento de la cuantización: los resultados de KL se han medido en H200 y sobre cinco textos concretos; no hay datos de rendimiento en otros modelos de GPU ni sobre benchmarks estándar de calidad (MMLU, HumanEval, etc.).
- Riesgo de alucinación: es un modelo de generación de texto con razonamiento explícito; la información disponible no incluye evaluaciones de alucinación o sesgos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-NVFP4
- Modelo base BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Quantización alternativa Inferact: https://huggingface.co/Inferact/GLM-5.4-NVFP4
- Quantización alternativa RadixArk: https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Blog de Z.ai sobre GLM-5.4: https://z.ai/blog/glm-5.4
- Informe técnico (arXiv): https://arxiv.org/abs/2602.15763
- Documentación API de Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Recetas de vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
- Cookbook de SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Recetas de TokenSpeed: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Docs de Transformers (GLM Loop): https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
- Repositorio del modelo original en GitHub: https://github.com/zai-org/GLM-5
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks de la cuantización: https://huggingface.co/Xylolabs/GLM-5.4-NVFP4/blob/main/BENCHMARKS.md
- Licencia GLM-5.4: https://huggingface.co/Xylolabs/GLM-5.4-NVFP4/blob/main/LICENSE
