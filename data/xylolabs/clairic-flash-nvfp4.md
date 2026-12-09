# Xylolabs/clairic-flash-NVFP4

## Resumen

clairic-flash-NVFP4 es una cuantización de precisión NVFP4 (FP4 de 4 bits con escalas de bloque) del modelo multimodal Cloudflare/clairic-flash, publicada por Xylolabs. El checkpoint resultante ocupa 9,361 GB y conserva los 9.653.104.368 parámetros del modelo original, pero con los pesos lineales comprimidos a 4 bits mediante ModelOpt y GPTQ intra-bloque, manteniendo visión y proyector en BF16. Está pensado para servir el modelo base con menor huella de memoria en GPUs NVIDIA Hopper y, con aceleración nativa W4A4, en Blackwell.

El modelo base es un transformer de tipo qwen3_5 orientado a image-text-to-text y text-generation, con pipeline conversacional y soporte de tool calling heredado del original. Al tratarse de una cuantización, no introduce capacidades nuevas: su valor está en reducir el coste de despliegue manteniendo una fidelidad alta respecto al BF16, con una divergencia media de KL de 0,024 en W4A16 y 0,068 en W4A4 según la model card.

Es relevante ahora porque demuestra que la cuantización FP4 con GPTQ por bloques de 16 pesos puede preservar la coherencia generativa (37/40 respuestas greedy correctas en W4A16, frente a 37/40 de llama.cpp Q4_K_M con peor KL) y porque el ecosistema vLLM ya soporta el formato mediante `--quantization modelopt_fp4`. No obstante, el paquete excluye el fichero `clair_head.safetensors` y el código `clairic_runtime` del autor original, lo que condiciona su uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia qwen3_5, image-text-to-text) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 W4A16 y W4A4 (ModelOpt, GPTQ intra-bloque, grupos de 16 pesos); visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Cloudflare/clairic-flash en la revisión 36ad68b99956. La arquitectura subyacente es un transformer de la familia qwen3_5 con capacidad image-text-to-text, es decir, procesa imágenes y texto de forma conjunta y genera texto. Los pesos lineales se comprimen a NVFP4 con una estrategia Full-Hessian Block-OBS combinada con GPTQ intra-bloque y grupos de 16 pesos; las capas de visión y el proyector se mantienen en BF16 para no degradar la representación visual.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO. La model card de esta cuantización solo documenta el proceso de compresión y su evaluación de fidelidad (KL y acuerdo top-1 sobre WikiText-2, chat y texto held-out), no el preentrenamiento. La innovación técnica destacable es el uso de escalas calibradas por bloque y la evaluación W4A4 simulada con activaciones FP4, que anticipa el rendimiento en Blackwell.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento de imagen y texto (image-text-to-text) con visión en BF16.
- Razonamiento y respuesta a prompts de chat; la model card reporta respuestas greedy coherentes en dos prompts de prueba.
- Soporte de tool calling / function calling según las capacidades del modelo base (no verificado en esta cuantización).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking u otras capacidades especiales: no disponible.
- Cuantización W4A16 ejecutable en Hopper con `HummingNvFp4LinearKernel`; W4A4 nativo requiere Blackwell.

## Casos de uso

- Despliegue de chat multimodal en producción con menor VRAM: el checkpoint de 9,361 GB permite servir clairic-flash en una GPU de 24 GB con cuantización FP4, manteniendo visión en BF16 para tareas de descripción de imágenes y VQA.
- Asistente conversacional con contexto corto: el ejemplo oficial usa `--max-model-len 1024`, adecuado para atención al cliente con turnos breves donde la latencia importa más que la ventana larga.
- Inferencia por lotes en Hopper: con vLLM 0.34.0 y `modelopt_fp4`, se puede procesar grandes volúmenes de prompts de texto e imagen con throughput superior al BF16 gracias al GEMM FP4 weight-only.
- Evaluación de cuantizaciones: sirve como referencia para medir el impacto de NVFP4 frente a BF16 y GGUF Q4_K_M en tareas de generación, usando las métricas KL y top-1 de la model card.
- Prototipado de pipelines image-text-to-text en investigación: permite iterar sobre tareas de captioning o extracción de información de documentos sin disponer de A100/H100 de 80 GB.
- Pruebas de aceleración W4A4 en Blackwell: el checkpoint incluye escalas calibradas para activaciones FP4, útil para validar kernels nativos antes de migrar cargas de trabajo.
- Servicio de generación de código o texto técnico con restricciones de memoria: el modelo base soporta text-generation y la cuantización preserva el 93,79 % de acuerdo top-1 en WikiText-2 (W4A16).

## Benchmarks y rendimiento

Datos de la model card de Xylolabs (KL frente a BF16 y acuerdo top-1):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL medio | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 W4A16 | 9,361 GB | 0,022408 | 93,79 % | 0,020975 | 93,69 % | 0,029835 | 93,00 % | 0,024406 | 30/33 + 7/7 |
| NVFP4 W4A4 | 9,361 GB | 0,067649 | 88,81 % | 0,058491 | 89,74 % | 0,076382 | 88,33 % | 0,067508 | 31/33 + 6/7 |

Comparación declarada: W4A16 obtuvo 37/40 con KL medio 0,024406, frente a llama.cpp Q4_K_M con 37/40 y KL medio 0,044530. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidad en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 9,361 GB en disco; en inferencia se añaden activaciones BF16 y caché KV, por lo que se recomienda al menos 16-24 GB de VRAM para contexto corto.
- GPU recomendadas: NVIDIA Hopper (H100, H200) para W4A16 con `HummingNvFp4LinearKernel`; NVIDIA Blackwell para aceleración W4A4 nativa.
- GPU consumer: no confirmado en la información disponible; el tamaño permite probar en RTX 4090 (24 GB) si el kernel y vLLM lo soportan, pero la model card solo valida Hopper.
- Despliegue: vLLM 0.34.0 con `--quantization modelopt_fp4`; ejemplo oficial `vllm serve Xylolabs/clairic-flash-NVFP4 --quantization modelopt_fp4 --max-model-len 1024 --max-num-batched-tokens 8192`.
- Latencia y throughput: no disponibles. La model card solo indica que generó texto coherente en dos prompts greedy, con 0 y 1 tokens coincidentes antes de divergir del BF16 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | KL medio | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Xylolabs/clairic-flash-NVFP4 (W4A16) | 9,65 B | no disponible | NVFP4 | 0,024406 | apache-2.0 | Hugging Face |
| Xylolabs/clairic-flash-NVFP4 (W4A4) | 9,65 B | no disponible | NVFP4 | 0,067508 | apache-2.0 | Hugging Face |
| llama.cpp Q4_K_M (referencia de la model card) | no disponible | no disponible | GGUF Q4_K_M | 0,044530 | no disponible | llama.cpp |
| Cloudflare/clairic-flash (BF16) | 9,65 B | no disponible | BF16 | 0 (referencia) | apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El paquete excluye `clair_head.safetensors` y el código `clairic_runtime` de Cloudflare, por lo que puede no ser autónomo para todas las funcionalidades del modelo base.
- La aceleración W4A4 nativa solo está disponible en Blackwell; en Hopper se ejecuta W4A16 weight-only.
- La fidelidad se midió con dos prompts greedy y métricas de KL sobre tres corpus; no hay evaluación amplia de capacidades (razonamiento, código, matemáticas).
- Riesgo de alucinación y sesgos del modelo base no documentados en esta cuantización; se heredan del original.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Contexto máximo no declarado; el ejemplo oficial limita a 1024 tokens, lo que restringe casos de contexto largo.
- Uso comercial permitido por apache-2.0, pero conviene revisar la licencia y avisos del modelo base en la revisión fijada.
- Solo se validó con vLLM 0.34.0; otros motores (llama.cpp, TGI, Ollama) no están confirmados para este formato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Revisión fijada del modelo base: https://huggingface.co/Cloudflare/clairic-flash/tree/36ad68b999560f56b57ef16a22180f8cb83c6d77
- Model card del modelo base: https://huggingface.co/Cloudflare/clairic-flash/blob/36ad68b999560f56b57ef16a22180f8cb83c6d77/README.md
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
