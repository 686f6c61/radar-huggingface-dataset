# NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw

## Resumen

Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B, publicada por NeoAiLabs mediante su pipeline NeoQuant sobre ExLlamaV3 (v1.7.0). El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer con arquitectura MoE (mixture of experts) de 35.000 millones de parámetros nominales, de los cuales se activan aproximadamente 3.000 millones por token, y con capacidad de entrada imagen-texto. Esta versión cuantizada almacena los pesos lineales a 6,136 bits por peso (bpw) en formato EXL3, manteniendo el `lm_head` y la torre de visión a 6 bits y el módulo MTP a 4 bits, con el objetivo de reducir el espacio en disco y la VRAM necesaria sin degradar de forma apreciable la perplejidad respecto al BF16 de referencia.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de 35B en hardware de consumo o en estaciones compactas como la NVIDIA GB10 (DGX Spark), donde el autor reporta 49,8 tok/s en decodificación con concurrencia 1 y 189 tok/s agregados con concurrencia 8, además de prefill de 3.406 tok/s a 32k y 3.418 tok/s a 128k. La perplejidad medida sobre una traza canónica de 54.089 tokens es de 1,5568 frente a 1,5385 del BF16, con un KL medio de 0,0344, lo que sitúa la pérdida de calidad muy cerca del suelo de ruido del propio proceso de evaluación (1,5411 / 0,0264).

Se trata, por tanto, de una opción práctica para desplegar inferencia multimodal y texto con contexto largo (hasta 1M de tokens según el modelo base) en entornos con VRAM limitada, a costa de depender del runtime ExLlamaV3 y de un formato de pesos propietario de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de visión y módulo MTP; cuantización EXL3 |
| Parametros totales | 14.468.931.200 (según safetensors del repo cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M de tokens en el modelo base (no verificado en esta cuantización; el autor solo validó prefill hasta 128k) |
| Tipos de cuantizacion | EXL3 6,136 bpw lineal, `lm_head` 6 bits, visión 6 bits, MTP 4 bits; familia disponible en 3,140 / 4,139 / 5,137 / 6,136 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato EXL3 (requiere ExLlamaV3 v1.7.0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 35.000 millones de parámetros nominales y unos 3.000 millones activos por token, diseñado para entrada multimodal imagen-texto. Incorpora un módulo MTP (multi-token prediction), que en esta cuantización se almacena a 4 bits, y una torre de visión cuantizada a 6 bits. La model card del repositorio cuantizado no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esa información corresponde a la model card del modelo base Qwen/Qwen4-35B-A3B, que no se incluye en la información proporcionada.

La innovación técnica de esta publicación es el proceso NeoQuant: una calibración automática sobre una traza canónica en BF16 de 493.000 tokens generada por el propio modelo base, aplicando la política `-hq` de ExLlamaV3 v1.7.0. El resultado es un artefacto EXL3 con 6,136 bpw de almacenamiento lineal que incluye una tabla `ngram_embedding.safetensors` de entre 8,0 y 15,7 GB, la cual ExLlamaV3 transmite desde disco por defecto (`ngram_stream_from_disk=True`) para no consumir VRAM adicional. El autor reporta procedencia completa y mediciones en `manifest.json` y `benchmark.json`.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión cuantizada a 6 bits.
- Predicción multi-token (MTP) para decodificación especulativa interna, almacenada a 4 bits.
- Capacidad de contexto largo: el autor valida prefill hasta 128k tokens; el modelo base anuncia hasta 1M, aunque no se ha verificado en esta cuantización.
- Modo thinking del modelo base (el autor desactiva el thinking en sus benchmarks de velocidad, lo que implica que existe y es configurable).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible para esta cuantización; debe verificarse en la model card del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Idiomas: no disponible.

## Casos de uso

- Asistente multimodal en estación local: con ~25,9 GiB de VRAM pico en inferencia de texto y la tabla n-gram transmitida desde disco, puede desplegarse en una DGX Spark o en una GPU de 32 GB para responder consultas sobre imágenes y documentos.
- Procesamiento de documentos largos: el prefill de 3.418 tok/s a 128k permite ingerir contratos, informes o expedientes extensos en pocos segundos y hacer preguntas sobre ellos.
- Servicio de chat con concurrencia moderada: los 189 tok/s agregados con concurrencia 8 lo hacen viable para un equipo pequeño o un prototipo interno de atención al usuario.
- Análisis de capturas y diagramas: la torre de visión a 6 bits permite extraer texto y estructura de imágenes en pipelines de documentación técnica.
- Generación asistida en entornos con VRAM ajustada: la variante de 3,140 bpw (~14,2 GiB) permite ejecutar el mismo modelo en GPUs de 16-24 GB para tareas de menor exigencia.
- Evaluación comparativa de cuantizaciones: la familia NeoQuant publica PPL y KL sobre la misma traza, lo que facilita elegir el punto de equilibrio calidad/VRAM para un caso concreto.
- Investigación sobre cuantización post-entrenamiento: el repositorio incluye manifiesto y benchmarks reproducibles, útil para estudiar el impacto de bpw en modelos MoE multimodales.

## Benchmarks y rendimiento

Datos publicados por el autor sobre una traza canónica de 54.089 tokens en BF16 (referencia PPL 1,5385; suelo de ruido 1,5411 / 0,0264). Velocidad medida en NVIDIA GB10 (DGX Spark) con ExLlamaV3 v1.7.0, temperatura 0, thinking desactivado y sin modelo draft.

| Repo | BPW | Tamano disco | VRAM GPU | Smoke | PPL | KL medio | Decode C=1 | Decode C=8 | Prefill 32k / 128k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3.140bpw | 3,140 | 24,4 GB | ~14,2 GiB | 8/8 | 1,7815 | 0,1653 | 63,4 tok/s | 207,0 tok/s | 3.685 / 3.666 tok/s |
| 4.139bpw | 4,139 | 31,2 GB | ~18,1 GiB | 8/8 | 1,6289 | 0,0798 | 58,6 tok/s | 195,9 tok/s | 3.518 / 3.507 tok/s |
| 5.137bpw | 5,137 | 37,9 GB | ~21,9 GiB | 8/8 | 1,5789 | 0,0486 | 52,6 tok/s | 176,9 tok/s | 3.420 / 3.415 tok/s |
| **6.136bpw** | **6,136** | **44,7 GB** | **~25,9 GiB** | **8/8** | **1,5568** | **0,0344** | **49,8 tok/s** | **189,0 tok/s** | **3.406 / 3.418 tok/s** |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La validación es solo de texto: 8/8 comprobaciones smoke, PPL/KL retenidos y prefill hasta 128k; visión y contexto de 1M no se evaluaron por separado.

## Requisitos de hardware

- VRAM estimada en inferencia de texto: ~25,9 GiB de memoria pico asignada por PyTorch con `ngram_stream_from_disk=True`; añadir ~2,5 GB de caché KV para 128k de contexto.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es la plataforma de referencia del autor; cualquier GPU con 32 GB o más (A100 40 GB, H100, RTX 5090, RTX 6000 Ada) permite holgura para contexto largo.
- GPU de consumo: cabe en RTX 4090 (24 GB) solo con la variante de 3,140 bpw (~14,2 GiB); la de 6,136 bpw requiere 32 GB o más.
- Despliegue: exclusivamente mediante ExLlamaV3 v1.7.0 (librería `exllamav3`); no es compatible con vLLM, llama.cpp, Ollama ni TGI al usar formato EXL3.
- Latencia y throughput: 49,8 tok/s en decodificación individual y 189,0 tok/s agregados con concurrencia 8 en GB10; prefill de 3.406 tok/s a 32k y 3.418 tok/s a 128k.
- Almacenamiento: 44,7 GB de repo, incluyendo la tabla n-gram de 8,0-15,7 GB que se lee desde disco; conviene SSD NVMe para evitar cuellos de botella.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw | 14,47B en safetensors (base 35B-A3B) | 1M (base, no verificado aquí) | EXL3 / ExLlamaV3 | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B-NeoQuant-EXL3-3.140bpw | Mismo base | 1M (base) | EXL3 / ExLlamaV3 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | 1M | safetensors / transformers | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ, etc.) | 35B-A3B | 1M | GGUF, AWQ, etc. | Apache 2.0 | No disponible en la información proporcionada |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento cualitativo frente a alternativas; la comparación disponible se limita a PPL, KL y velocidad dentro de la propia familia NeoQuant.

## Limitaciones y advertencias

- La validación publicada es solo de texto: visión y contexto de 1M no se han evaluado por separado, por lo que su comportamiento en producción no está garantizado.
- Dependencia exclusiva de ExLlamaV3 v1.7.0: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en stacks estándar.
- El repo de 44,7 GB incluye una tabla n-gram que debe transmitirse desde disco; sin SSD rápido, la latencia de arranque y la primera generación pueden degradarse.
- El autor advierte de usar el tokenizador canónico de Qwen4 con `trust_remote_code=True`; un fallback Jinja genérico puede producir resultados incorrectos.
- Riesgo de alucinación inherente al modelo base, no caracterizado en esta cuantización.
- Sesgos conocidos del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponible; conviene verificar la model card del modelo base antes de desplegar en producción multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución y las condiciones del modelo base.
- Al ser una cuantización de 6,136 bpw, la pérdida de calidad es pequeña (PPL 1,5568 frente a 1,5385), pero no nula; para tareas sensibles a la fidelidad, comparar con BF16.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-6.136bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 3,140 bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-3.140bpw
- Variante 4,139 bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-4.139bpw
- Variante 5,137 bpw: https://huggingface.co/NeoAiLabs/Qwen4-35B-A3B-NeoQuant-EXL3-5.137bpw
- Repositorio de ExLlamaV3: https://github.com/turboderp-org/exllamav3
