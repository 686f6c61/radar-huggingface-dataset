# sumengts/Qwen4-35B-A3B-MXFP4

## Resumen

Qwen4-35B-A3B-MXFP4 es una cuantizacion calibrada en formato MXFP4 del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario sumengts. El modelo base es un transformer MoE (mixture of experts) de Qwen con 35.000 millones de parametros totales y 3.000 millones activos por token, con torre de vision y pipeline image-text-to-text. Esta version reduce el peso de los 256 expertos enrutados de las 40 capas a MXFP4 (E2M1 con exponente compartido UE8M0, grupo de 32), manteniendo en BF16 las partes sensibles (atencion GDN y QSA, routers, expertos compartidos, hyper-connections, embeddings, lm_head, torre de vision y capa MTP).

La relevancia practica es que el autor reporta una recuperacion practicamente total del rendimiento del modelo en BF16 con un formato de 4 bits: WikiText-2 PPL de 7,2612 frente a 7,2696 del original, GSM8K 95,75% frente a 95,83%, HumanEval 92,68% frente a 92,07% y MATH-500 83,60% frente a 81,80%. El repo ocupa 45,9 GB en safetensors y se distribuye con licencia Apache 2.0, igual que el modelo base.

Conviene senalar que el recuento de parametros del Hub no esta verificado y que no se han publicado especificaciones detalladas del modelo base en la informacion disponible; los datos de arquitectura que siguen provienen de la model card del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atencion GDN y QSA, hyper-connections, capa MTP y torre de vision; 40 capas con 256 expertos enrutados por capa |
| Parametros totales | 35B (segun el identificador del modelo base Qwen4-35B-A3B; no disponible en la model card) |
| Parametros activos | 3B (segun el identificador del modelo base; no disponible en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MXFP4 (mxfp4-pack-quantized, E2M1 + UE8M0, group_size=32) en todos los expertos enrutados; FP8 float8_e4m3fn con escala escalar en la tabla de embedding PLE de la capa 2; BF16 en atencion, routers, expertos compartidos, hyper-connections, embeddings de tokens, lm_head, torre de vision y capa MTP |
| Idiomas soportados | No disponible (los datos de calibracion incluyen instrucciones multi-turno en ingles y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 256 expertos enrutados por capa, atencion GDN y QSA, expertos compartidos, hyper-connections, una tabla de embedding PLE por n-gramas en la capa 2, torre de vision y una capa MTP (multi-token prediction) pensada para decodificacion especulativa. La cuantizacion de sumengts aplica MXFP4 unicamente a las matrices gate_proj, up_proj y down_proj de los expertos enrutados (40 capas x 256 expertos), es decir, a la mayor parte de los parametros pero no a las rutas criticas de atencion, enrutado y salida.

El procedimiento de cuantizacion es GPTQ guiado por Hessian por capas de forma secuencial, con ordenacion de bloques por Hessian, busqueda de exponente E8M0 por bloque, propagacion de QDQ intra e inter-capa y refinamiento final mediante descenso de coordenadas por bloques con Hessian completa. La calibracion uso 768 secuencias de 2.048 tokens (1,57 millones de tokens) muestreadas de los splits de entrenamiento: math CoT, codigo, instrucciones multi-turno en ingles y chino, tool calling y prosa. La capa MTP se conserva en BF16 para permitir decodificacion especulativa NEXTN.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text con torre de vision).
- Razonamiento matematico con modo thinking, segun la evaluacion de MATH-500 con thinking activado y max_tokens=16384.
- Generacion de codigo: HumanEval pass@1 de 92,68% en la version cuantizada.
- Tool calling y function calling: los parsers `qwen4` de tool-call y reasoning estan soportados en SGLang y vLLM.
- Razonamiento multi-paso y agentes: la calibracion incluyo datos de tool calling y CoT matematico.
- Multilingue: los datos de calibracion cubren ingles y chino; no hay lista oficial de idiomas para el modelo.
- Decodificacion especulativa con la capa MTP: soportada en vLLM (`method: mtp`, 3 tokens especulativos) y en SGLang (algoritmo NEXTN).
- Activaciones FP8 dinamicas opcionales (W4A8) bajo el backend Humming de SGLang, configurable via la variable de entorno `SGLANG_HUMMING_INPUT_QUANT_CONFIG`.

## Casos de uso

- Inferencia multimodal en produccion con presupuesto de memoria ajustado: el formato MXFP4 reduce el peso de los expertos, que son la mayor parte del modelo, y permite servir el modelo en GPUs donde la version BF16 no cabe, con la recuperacion de precision reportada (>99% en GSM8K y HumanEval).
- Asistentes de codigo en pipelines de CI/CD: con HumanEval pass@1 de 92,68% y soporte de tool calling y parser `qwen4`, el modelo puede generar parches, invocar herramientas y integrarse en servidores vLLM o SGLang expuestos como API OpenAI-compatible (`endpoints_compatible`).
- Agentes con razonamiento matematico y verificacion: el modo thinking con hasta 16.384 tokens permite resolver problemas tipo MATH-500 (83,60%) con trazas de razonamiento antes de dar la respuesta final.
- Atencion al cliente multimodal: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o fotos junto con texto en conversaciones multi-turno; la longitud de contexto concreta no esta publicada, por lo que debe verificarse en el modelo base.
- Analisis de documentos e imagenes con explicacion: la torre de vision se mantiene en BF16, de modo que la cuantizacion no afecta a la calidad de la extraccion visual; adecuado para tareas de VQA, OCR asistido y resumen de figuras.
- Despliegue de alto throughput con decodificacion especulativa: la capa MTP en BF16 permite activar NEXTN en SGLang o MTP en vLLM para reducir la latencia por token en entornos con muchos usuarios concurrentes.
- Evaluacion y experimentacion en investigacion: al ser una cuantizacion Apache 2.0 con safetensors y `compressed-tensors`, se puede cargar con transformers y comparar directamente contra el modelo base en los mismos benchmarks.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion, evaluados sobre los splits de test completos con temperatura 0, cache KV en FP8 y PLE en FP8 escalar. MATH-500 con thinking activado (max_tokens=16384); GSM8K y HumanEval sin thinking.

| Benchmark | Qwen4-35B-A3B (BF16) | Qwen4-35B-A3B-MXFP4 | Recuperacion |
|---|---:|---:|---:|
| WikiText-2 PPL (↓) | 7,2696 | 7,2612 | 100,12% |
| GSM8K (↑) | 95,83% | 95,75% | 99,92% |
| HumanEval pass@1 (↑) | 92,07% | 92,68% | 100,66% |
| MATH-500 (↑) | 81,80% | 83,60% | 102,20% |

No se han publicado resultados de benchmarks frente a otros modelos de la misma categoria en la informacion disponible.

## Requisitos de hardware

- El repo de safetensors ocupa 45,9 GB; no se han publicado cifras verificadas de VRAM para inferencia. El recuento de parametros del Hub no esta verificado y no debe usarse para inferir el tamano en memoria.
- Con 35B de parametros totales y activacion de 3B, el peso de los expertos en MXFP4 reduce el footprint frente a una distribucion BF16, pero los tensores en BF16 (atencion, embeddings, torre de vision, lm_head, MTP) mantienen un consumo base no despreciable. El despliegue en una sola GPU consumer de 24 GB no esta confirmado en la informacion disponible.
- GPU recomendadas: no disponibles de forma oficial; por el backend Humming de SGLang y el flag `--ple-offload-embedding`, el despliegue esta orientado a GPUs de datacenter (A100, H100 o equivalentes) con posibilidad de offload de la tabla PLE a CPU.
- Opciones de despliegue documentadas: SGLang con `--quantization humming` (backends flashinfer para prefill/decode y triton para verify de atencion linear, `--mamba-ssm-dtype bfloat16`), vLLM con `--trust-remote-code` y configuracion especulativa MTP, y carga en transformers con `compressed-tensors`. No se menciona soporte GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponible. La capa MTP en BF16 permite activar NEXTN en SGLang (`--speculative-num-steps 3`, `--speculative-eagle-topk 1`, `--speculative-num-draft-tokens 4`) o MTP en vLLM (`num_speculative_tokens: 3`) para mejorar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MXFP4 | 35B totales / 3B activos (identificador) | No disponible | GSM8K 95,75%; HumanEval 92,68%; MATH-500 83,60%; WikiText-2 PPL 7,2612 | Apache 2.0 | Hugging Face, 84 descargas, 0 likes |
| Qwen4-35B-A3B (BF16, base) | 35B totales / 3B activos | No disponible | GSM8K 95,83%; HumanEval 92,07%; MATH-500 81,80%; WikiText-2 PPL 7,2696 | Apache 2.0 | Hugging Face (modelo oficial Qwen) |
| Otras cuantizaciones de Qwen4-35B-A3B | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion MXFP4 afecta por diseno a los expertos enrutados; los routers, expertos compartidos, atencion y torre de vision se mantienen en BF16, pero cualquier degradacion en tareas no evaluadas (generacion creativa, idiomas distintos del ingles y el chino, vision detallada) no ha sido medida en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 35B en modo generativo; no hay datos de evaluacion de tasas de alucinacion para esta cuantizacion.
- La evaluacion se hizo con configuracion fija (temperatura 0, FP8 KV cache, PLE en FP8 escalar); los resultados pueden variar con otros ajustes, en particular si se activan activaciones FP8 dinamicas (W4A8) bajo Humming.
- La longitud de contexto y la lista de idiomas oficiales no estan publicadas en la informacion disponible; deben consultarse en la model card del modelo base Qwen/Qwen4-35B-A3B antes de disenar aplicaciones que dependan de ventanas largas o de idiomas distintos del ingles y el chino.
- Requiere `--trust-remote-code` en SGLang y vLLM por el codigo especifico del modelo Qwen4; esto implica auditar el codigo remoto antes de su uso en entornos de produccion.
- El recuento de parametros del Hub no esta verificado y la model card del cuantizador no detalla las especificaciones del modelo base; los datos de arquitectura estan tomados del identificador del modelo base y de la descripcion de la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar las condiciones del modelo Qwen4-35B-A3B original.
- Repositorio con 84 descargas y 0 likes, actualizado en diciembre de 2026: es una cuantizacion reciente y de terceros, sin amplia validacion de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/sumengts/Qwen4-35B-A3B-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookbook/autoregressive/Qwen/Qwen4-35B-A3B
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
