# Xylolabs/LingSante-3.1-flash-NVFP4

## Resumen

LingSante-3.1-flash-NVFP4 es una cuantización en formato NVFP4 del modelo inclusionAI/LingSante-3.1-flash, publicada por Xylolabs. Se trata de un modelo de generación de texto con arquitectura híbrida bailing y mezcla de expertos (MoE), cuantizado con la técnica OBS/GPTQ sobre las proyecciones de expertos enrutados, mientras que las capas densas, atención, expertos compartidos, routers, normalizaciones, embeddings y `lm_head` se mantienen en BF16.

El modelo base pertenece a la familia LingSante de inclusionAI y está orientado a conversación y generación de texto. La versión NVFP4 reduce el peso a 345,53 GB distribuidos en 72 shards de safetensors, con licencia MIT. Su relevancia radica en que permite desplegar un modelo MoE de gran tamaño en GPUs NVIDIA con soporte de FP4 (como H200 o Blackwell) manteniendo una degradación de calidad medida y documentada frente al checkpoint FP8 original deconvolucionado a BF16.

La ficha se centra en la versión cuantizada publicada por Xylolabs; los detalles de entrenamiento, contexto e idiomas del modelo base no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida bailing con mezcla de expertos (MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (compressed-tensors, nvfp4-pack-quantized, grupo 16, FP4 E2M1) con OBS/GPTQ; soporte W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (72 shards, 345,53 GB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura híbrida bailing con mezcla de expertos. Según la model card, las proyecciones de expertos enrutados de las capas 4 a 71 y la capa MTP 72 están cuantizadas para W4A16 y W4A4, mientras que las capas densas 0 a 3, los módulos de atención, los expertos compartidos, los routers, las normalizaciones, los embeddings y el `lm_head` permanecen en BF16. La cuantización se realizó con OBS/GPTQ sobre el checkpoint upstream FP8 (revisión 7a627443).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card tampoco detalla innovaciones técnicas adicionales del modelo base más allá de la propia cuantización NVFP4 y el uso de `compressed-tensors` para el empaquetado de pesos FP4.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: no confirmado explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Despliegue de conversación en producción sobre GPUs NVIDIA con soporte FP4: el formato NVFP4 (W4A16 o W4A4) permite servir el modelo en H200 o Blackwell con menor huella de memoria que el checkpoint FP8 o BF16, manteniendo una calidad medida con KL medio de 0,0269 (W4A16) frente al FP8 deconvolucionado.
- Evaluación de cuantizaciones en pipelines de investigación: la model card publica métricas de KL y top-1 sobre WikiText-2, chat y texto held-out, lo que permite comparar NVFP4 con GPTQ frente a cuantizaciones RTN del mismo tamaño.
- Servicio de chat con contexto conversacional: el modelo está etiquetado como `conversational`, por lo que es adecuado para asistentes de chat multi-turno, aunque la longitud de contexto no está documentada.
- Integración en entornos `transformers`: al cargarse con la librería `transformers` y `compressed-tensors`, puede integrarse en pipelines existentes que ya usen el ecosistema Hugging Face.
- Uso como base para fine-tuning o destilación sobre modelos MoE cuantizados: al mantener las capas críticas en BF16, facilita experimentos de adaptación sobre las partes no cuantizadas.
- Benchmarking de kernels FP4: útil para validar el rendimiento de kernels NVFP4 en hardware SM90/SM100 comparando W4A16 y W4A4.

## Benchmarks y rendimiento

La model card incluye métricas de precisión medidas en NVIDIA H200 (PyTorch, `transformers`, streaming de shards de expertos desde RAM del host; W4A4 emulado por software en SM90) frente al checkpoint FP8 upstream deconvolucionado a BF16:

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 345,53 GB | 0,039235 | 95,02% | 0,017114 | 95,78% | 0,024458 | 94,26% | 0,026936 | 40/40 (33/33 + 7/7) |
| Xylolabs NVFP4 (W4A4) | 345,53 GB | 0,075445 | 92,91% | 0,028101 | 94,25% | 0,045484 | 91,88% | 0,049677 | 39/40 (33/33 + 6/7) |
| RTN NVFP4 mismo tamano (W4A16) | 345,53 GB | 0,042818 | 94,69% | 0,021231 | 95,15% | 0,029897 | 93,49% | 0,031315 | - |
| RTN NVFP4 mismo tamano (W4A4) | 345,53 GB | 0,078658 | 92,51% | 0,032126 | 94,05% | 0,051130 | 91,66% | 0,053971 | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 345,53 GB en disco, por lo que la carga completa en memoria requiere al menos esa cantidad más overhead, salvo que se use streaming de shards de expertos desde RAM del host como en la medición de la model card.
- GPU recomendadas: NVIDIA H200 (usada en las mediciones oficiales); se menciona soporte de SM90 (W4A4 emulado por software) y presumiblemente Blackwell para FP4 nativo.
- Cabe en GPU consumer: no disponible; el tamaño del checkpoint (345,53 GB) hace inviable su carga completa en GPUs consumer.
- Opciones de despliegue: `transformers` con `compressed-tensors`; existe una versión GGUF publicada por el mismo autor (Xylolabs/LingSante-3.1-flash-GGUF) para otros backends. No se confirma soporte de vLLM, TGI, llama.cpp u Ollama para el formato NVFP4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LingSante-3.1-flash-NVFP4 | no disponible | no disponible | NVFP4 (W4A16/W4A4) | MIT | Hugging Face |
| inclusionAI/LingSante-3.1-flash (base) | no disponible | no disponible | FP8 (upstream) | no disponible | Hugging Face |
| Xylolabs/LingSante-3.1-flash-GGUF | no disponible | no disponible | GGUF | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; el modelo base no documenta evaluaciones de factualidad en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles (idiomas y longitud de contexto no especificados).
- Restricciones de licencia: licencia MIT, lo que permite uso comercial con atribución; no obstante, la model card remite a LICENSE y NOTICE del repositorio, que deben revisarse antes de uso en producción.
- La cuantización W4A4 introduce mayor degradación que W4A16 (KL medio 0,0497 frente a 0,0269), por lo que en producción conviene validar la variante elegida.
- El checkpoint ocupa 345,53 GB, lo que exige infraestructura de GPU de gama alta o estrategias de streaming de expertos; no es desplegable en hardware consumer.
- La model card no documenta el modelo base en detalle (entrenamiento, contexto, idiomas), por lo que esos aspectos deben consultarse en la ficha de inclusionAI/LingSante-3.1-flash.
- El formato NVFP4 y `compressed-tensors` requieren versiones recientes de `transformers` y hardware compatible con FP4 o emulación por software.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Revisión upstream: https://huggingface.co/inclusionAI/LingSante-3.1-flash/tree/7a6274439e29a425e62f0189dee2b4068ced0301
- Versión GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Repositorio de herramientas (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (referenciado en la model card): BENCHMARKS.md
- CSV de precisión: accuracy-by-size.csv
- Manifiesto de checksums: MANIFEST
