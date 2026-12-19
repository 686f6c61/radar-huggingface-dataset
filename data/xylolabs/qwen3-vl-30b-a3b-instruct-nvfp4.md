# Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 es una cuantización NVFP4 (formato de 4 bits de NVIDIA) del modelo multimodal Qwen3-VL-30B-A3B-Instruct de Qwen (Alibaba). Se trata de un modelo de lenguaje y visión de tipo Mixture-of-Experts (MoE) con 30.000 millones de parámetros totales y 3.000 millones activos por token, pensado para tareas de image-text-to-text, razonamiento multimodal y conversación.

La cuantización emplea `compressed-tensors` en formato `nvfp4-pack-quantized` con esquema W4A16 (pesos en 4 bits, activaciones en 16 bits), aplicada con OBS/GPTQ sobre las 48 capas MoE del decodificador (192 lineales de atención y 18.432 lineales de expertos). Los pesos de visión (`model.visual.*`), los 48 routers MoE (`mlp.gate`), embeddings, norms y `lm_head` se mantienen en BF16. El repositorio ocupa 19,173 GB en 4 shards.

Su relevancia radica en que reduce el peso del modelo base a aproximadamente la mitad manteniendo una divergencia KL media de 0,019257 frente al modelo BF16 en WikiText-2, chat y texto reservado, con un 94,51 % de coincidencia top-1. Está orientado a despliegue en hardware NVIDIA con soporte NVFP4 (por ejemplo, H200, según la medición del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language), tipo `qwen3_vl_moe` |
| Parametros totales | 30B (según el nombre del modelo base; recuento no verificado en la ficha) |
| Parametros activos | 3B (según el nombre del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (`nvfp4-pack-quantized`, `compressed-tensors`); pesos de visión, routers, embeddings, norms y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards, 19,173 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-30B-A3B-Instruct, un transformer MoE con componente visual (`model.visual.*`) para entrada de imagen y texto. La variante aquí descrita no se ha entrenado desde cero: es una cuantización post-entrenamiento del modelo base (commit `9c4b90e1e4ba`), aplicada con OBS/GPTQ sobre las 48 capas MoE del decodificador, que comprenden 192 lineales de atención y 18.432 lineales de expertos. Los routers MoE (`mlp.gate`), los pesos de visión, embeddings, norms y `lm_head` permanecen en BF16 para preservar la precisión en las partes sensibles.

La cuantización usa el formato NVFP4 de NVIDIA en modo W4A16, con pesos empaquetados en 4 bits y activaciones en 16 bits. El autor reporta métricas de fidelidad frente al modelo BF16 medidas en NVIDIA H200 con PyTorch y `transformers`: divergencia KL de 0,022472 en WikiText-2, 0,017271 en chat y 0,018028 en texto reservado, con una KL media de 0,019257, coincidencia top-1 media del 94,51 % y 31/33 aciertos en la comprobación de respuestas. El autor menciona además una comparación con un baseline `Q4_K_M` estándar (0,80x KL media) y detalles de W4A4 en `BENCHMARKS.md`. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `image-text-to-text`).
- Comprensión de imágenes combinada con texto (vision-language), con pesos de visión conservados en BF16.
- Razonamiento multimodal y respuesta a instrucciones (variante Instruct).
- Capacidades de código y matemáticas heredadas del modelo base Qwen3-VL (no cuantificadas específicamente en la ficha).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones en las que el usuario adjunta capturas, fotos de productos o documentos escaneados, combinando la entrada visual con texto en un único pipeline `image-text-to-text`.
- Análisis de documentos e imágenes en back office: extracción de información de facturas, formularios o tickets mediante prompts de imagen y texto, aprovechando que los pesos de visión se mantienen en BF16 para no degradar la percepción visual.
- Asistentes de accesibilidad: descripción de imágenes y generación de respuestas en lenguaje natural a partir de contenido visual, con un modelo de 30B que cabe en una GPU de centro de datos con soporte NVFP4.
- Moderación de contenido multimodal: clasificación y resumen de publicaciones con imagen y texto, con menor huella de memoria que el modelo BF16 equivalente.
- Prototipado de agentes visuales: integración en flujos que requieren interpretar capturas de pantalla o diagramas y devolver acciones en texto, siempre que se valide el soporte de tool calling en el modelo base.
- Evaluación e investigación de cuantización: el repositorio incluye métricas de fidelidad (KL, top-1) frente al BF16, lo que lo convierte en un caso de estudio para comparar NVFP4 W4A16 con otras cuantizaciones (por ejemplo, `Q4_K_M`).
- Despliegue en producción con restricciones de memoria: al reducir el peso a 19,173 GB, permite servir un modelo multimodal de 30B en GPUs donde la versión BF16 no cabría cómodamente.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente al modelo BF16, medidas en NVIDIA H200 con PyTorch y `transformers` (W4A16):

| Metrica | Valor |
|---|---|
| Tamano | 19,173 GB |
| WikiText-2 KL | 0,022472 |
| Chat KL | 0,017271 |
| Held-out KL | 0,018028 |
| Mean KL | 0,019257 |
| Mean top-1 | 94,51 % |
| Answer check | 31/33 |

El autor indica que el baseline `Q4_K_M` estándar obtiene 0,80x la KL media de esta cuantización. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 19,173 GB en NVFP4; a ello hay que sumar la memoria de activaciones, KV cache y overhead del runtime, que no se detallan en la ficha.
- GPU recomendadas: NVIDIA H200 (usada por el autor para medir la precisión); se requiere hardware con soporte NVFP4 para ejecutar los pesos cuantizados de forma nativa.
- Cabe en consumer GPU: no disponible; no se especifica compatibilidad con GPUs de consumo.
- Opciones de despliegue: `transformers` (usado en las mediciones del autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 30B totales / 3B activos (MoE) | no disponible | NVFP4 W4A16, safetensors (19,173 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-30B-A3B-Instruct (base) | 30B totales / 3B activos (MoE) | no disponible | BF16, safetensors | Apache 2.0 | Hugging Face |
| Baseline `Q4_K_M` citado por el autor | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

El autor reporta que el baseline `Q4_K_M` obtiene 0,80x la KL media de esta cuantización NVFP4. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al heredar el modelo base, los sesgos del mismo se mantienen.
- Riesgo de alucinación: no cuantificado en la ficha; la cuantización introduce una divergencia KL media de 0,019257 frente al BF16, lo que puede afectar a tareas sensibles a la precisión.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, heredada del modelo base; permite uso comercial con las obligaciones de la licencia (incluir avisos de copyright y licencia).
- Caveat de producción: los pesos NVFP4 requieren hardware y runtime con soporte para `compressed-tensors` / `nvfp4-pack-quantized`; no se garantiza su funcionamiento en GPUs sin soporte NVFP4.
- Los pesos de visión, routers MoE, embeddings, norms y `lm_head` permanecen en BF16, por lo que el ahorro de memoria no es uniforme en todo el modelo.
- El recuento de parámetros (30B totales / 3B activos) procede del nombre del modelo base y no está verificado en la ficha.
- El repositorio tiene 75 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- MANIFEST: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/MANIFEST
- LICENSE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/NOTICE
- Grafica de KL media: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/resolve/main/accuracy-top1-dark.png
