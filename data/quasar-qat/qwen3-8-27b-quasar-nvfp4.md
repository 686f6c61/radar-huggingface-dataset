# QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4

## Resumen

Qwen3.8-27B-QUASAR-NVFP4 es una version cuantizada a 4 bits en formato NVFP4 (W4A4, pesos y activaciones en FP4) del modelo multimodal Qwen/Qwen3.8-27B, desarrollada por QUASAR-QAT mediante entrenamiento consciente de la cuantizacion (QAT). El modelo base es un transformer multimodal de 27.000 millones de parametros con capacidades de vision, razonamiento con modo thinking, contexto largo, uso de herramientas y decodificacion especulativa mediante MTP.

La relevancia de este checkpoint reside en que consigue aplicar NVFP4 a las 496 capas lineales del transformer (incluidas atencion y gated delta-net) con una perdida de calidad minima frente al BF16 original: ocupa 19,7 GB (frente a 55,6 GB del BF16) y obtiene 90,91 en GPQA-Diamond frente a 91,41 del original. Se sirve directamente con vLLM sin pasos de conversion y esta pensado para GPU NVIDIA Blackwell con soporte nativo de FP4.

La licencia Apache 2.0 y la compatibilidad con el ecosistema vLLM/SGLang lo hacen util para despliegues de inferencia en produccion donde el ahorro de memoria y el throughput importan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atencion y gated delta-net; decodificacion especulativa MTP |
| Parametros totales | 27B (segun denominacion del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens en vLLM; 65.536 recomendado en GPU de 32 GB |
| Tipos de cuantizacion | NVFP4 W4A4 (pesos y activaciones en FP4), 496/496 lineales cuantizadas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con vision, razonamiento en modo thinking, atencion de contexto largo, soporte agentico y decodificacion especulativa MTP. QUASAR cuantiza las 496 capas lineales del transformer a NVFP4, incluyendo atencion y gated delta-net, sin ruta de inferencia personalizada: exporta pesos NVFP4 estandar.

El entrenamiento QUASAR consiste en una epoca de destilacion con QAT y reconstruccion consciente de la perdida (loss-aware reconstruction) frente al profesor BF16 congelado, con batch global de 32, learning rate de 1e-6 y 2446 pasos. Los pesos NVFP4 se entrenan directamente contra el modelo BF16 congelado para preservar la calidad cercana a BF16.

## Capacidades

- Generacion de texto y razonamiento avanzado, con modo thinking.
- Capacidades multimodales de imagen a texto (vision).
- Generacion y comprension de codigo, matematicas y razonamiento cientifico.
- Soporte de tool calling / function calling (parser qwen3_xml en vLLM).
- Capacidades agenticas y razonamiento multi-paso.
- Contexto largo (hasta 262K tokens) con buen rendimiento en tareas de recuperacion multi-aguja (MRCR).
- Decodificacion especulativa mediante MTP.
- Compatibilidad directa con vLLM y SGLang.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 262K tokens para mantener el historial y documentos de referencia, con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: integracion en pipelines CI/CD mediante function calling y parser de herramientas de vLLM para tareas de revision y autocompletado.
- Analisis de documentos e imagen a texto: el pipeline image-text-to-text permite extraer informacion de capturas, tablas o graficos en flujos de trabajo empresariales.
- Razonamiento cientifico y matematico: con 90,9 en GPQA-Diamond y 100% en AIME'26, es adecuado para asistencia en resolucion de problemas tecnicos y validacion de resultados.
- Agentes autonomos con contexto largo: la combinacion de tool calling, razonamiento multi-paso y decodificacion especulativa lo hace apto para agentes que ejecutan cadenas de acciones.
- Despliegue con restricciones de memoria: al ocupar 19,7 GB frente a 55,6 GB del BF16 y servir con vLLM sin conversion, encaja en servicios multiusuario con GPU de 32 GB (RTX 5090) ajustando el contexto a 65.536 tokens.
- Busqueda y resumen en corpus extensos: aprovechando RULER 128K con 95,8 y MRCR para recuperacion de informacion en documentos largos.

## Benchmarks y rendimiento

| Modelo | Tamano | Lineales NVFP4 | GPQA-D | AIME'26 |
|---|---:|---:|---:|---:|
| QUASAR (este modelo) | 19,7 GB | 496/496 | 90,91 | 100,0 |
| BF16 original | 55,6 GB | — | 91,41 | 100,0 |
| Unsloth NVFP4 | 23,4 GB | 168/496 | 89,39 | 97,78 |
| Inferact NVFP4 | 26,4 GB | 304/496 | 87,63 | 96,67 |

| Modelo | MRCR | MRCR 8-needle | HMMT'26 | SuperGPQA | LiveCodeBench | RULER 32K | RULER 64K | RULER 128K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| QUASAR (este modelo) | 79,1 | 52,7 | 73,4 | 62,4 | 79,2 | 96,3 | 96,2 | 95,8 |
| BF16 original | 83,4 | 58,5 | 75,8 | 63,0 | 81,0 | 96,7 | 96,6 | 95,9 |
| GPTQ NVFP4 (LLM Compressor) | 61,3 | 35,5 | 69,7 | 58,9 | 77,9 | 96,0 | 95,4 | 95,3 |
| RTN NVFP4 (LLM Compressor) | 57,3 | 32,8 | 66,9 | 58,6 | 77,9 | 96,2 | 96,1 | 95,3 |

Evaluacion con GPQA-Diamond (2 ejecuciones, n=396) y AIME'26 (3 repeticiones, n=90).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB para los pesos en NVFP4, mas overhead de contexto y KV cache; con contexto de 65.536 tokens cabe en GPU de 32 GB con `--gpu-memory-utilization 0.85`.
- GPU recomendadas: NVIDIA Blackwell con soporte FP4 (compute capability 10.0+), como H100, B200 o RTX 5090. Requiere FP4 nativo; no hay ruta de inferencia personalizada.
- Cabe en consumer GPU: si, en RTX 5090 (32 GB) con contexto reducido a 65.536 tokens.
- Opciones de despliegue: vLLM (>=0.27) con `--speculative-config '{"method": "mtp", "num_speculative_tokens": 2}'`; SGLang; compatible con compressed-tensors. No se indica soporte para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible (no se publican datos numericos; el uso de MTP y NVFP4 reduce memoria y permite mayor batch).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA-D / AIME'26 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B QUASAR NVFP4 | 27B | 262K tokens (vLLM) | 90,91 / 100,0 | Apache 2.0 | HF, vLLM |
| Qwen3.8-27B BF16 | 27B | 262K tokens | 91,41 / 100,0 | Apache 2.0 | HF |
| Unsloth NVFP4 Qwen3.8-27B | 27B | no disponible | 89,39 / 97,78 | no disponible | HF |
| Inferact NVFP4 Qwen3.8-27B | 27B | no disponible | 87,63 / 96,67 | no disponible | HF |

Frente a los otros NVFP4 publicos del mismo modelo base, QUASAR es el mas pequeno (19,7 GB frente a 23,4 y 26,4 GB), cuantiza todas las lineales (496/496 frente a 168 y 304) y obtiene las mejores metricas en GPQA-Diamond y AIME'26.

## Limitaciones y advertencias

- Requiere GPU NVIDIA Blackwell (compute capability 10.0+); no funciona en hardware sin soporte FP4.
- La perdida de calidad frente al BF16 es pequena pero existente (GPQA-D 90,91 frente a 91,41; MRCR 79,1 frente a 83,4).
- El contexto maximo de 262K solo es viable con suficiente VRAM; en 32 GB debe limitarse a 65.536 tokens.
- Riesgo de alucinacion: no se proporcionan datos especificos sobre tasas de alucinacion.
- Sesgos conocidos: no se proporciona informacion sobre sesgos en la model card ni en la informacion disponible.
- Idiomas soportados: no disponible; no se documenta la cobertura multilingue especifica de este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los terminos del modelo base Qwen3.8-27B.
- Al ser un modelo multimodal y de razonamiento, el consumo de tokens en modo thinking puede incrementar coste y latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper QUASAR: https://arxiv.org/abs/2608.13966
- Pagina del proyecto: https://quasar-qat.github.io/
- Codigo: https://github.com/vincentcounathe/quasar-qat
- Discusion de evaluacion independiente NVFP4: https://huggingface.co/Qwen/Qwen3.8-27B/discussions/192
- Unsloth NVFP4: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Inferact NVFP4: https://huggingface.co/Inferact/Qwen3.8-27B-NVFP4
- Coleccion QUASAR-QAT: https://huggingface.co/collections/QUASAR-QAT/quasar-qat-models-6aa3452a0caa78ce72bbbe0f
