# Xylolabs/Qwen3.5-2B-GGUF

## Resumen

Xylolabs/Qwen3.5-2B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen3.5-2B de Alibaba Qwen, preparada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un decoder de texto de 2B parametros (1.881.825.088 pesos reales) con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention, disenada para inferencia de alto rendimiento con baja latencia. Esta publicacion elimina la torre de vision y el bloque MTP del modelo original, ofreciendo unicamente el decoder de texto, con soporte opcional de entrada multimodal mediante ficheros mmproj separados.

La relevancia de esta ficha radica en que proporciona cuantizaciones calibradas con imatrix y con metricas de divergencia KL frente a BF16 sobre WikiText-2, chat y texto held-out, lo que permite seleccionar el nivel de cuantizacion segun el compromiso entre tamano y fidelidad. El modelo base soporta 201 idiomas y un contexto nativo de 262.144 tokens, y esta pensado para prototipado, fine-tuning especifico y desarrollo. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model hibrido: 6 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)) |
| Parametros totales | 2B (1.881.825.088 pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q4_0, IQ4_NL, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Q2_K, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); mmproj Q8_0 y BF16 para multimodal |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura hibrida con 24 capas y dimension oculta de 2048. El layout alterna bloques de Gated DeltaNet (atencion lineal con 16 cabezas para V y 16 para QK, dimension de cabeza 128) con bloques de Gated Attention (8 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de dimension 64). El FFN tiene dimension intermedia 6144 y el embedding de tokens es de 248.320 (con padding), atado a la salida LM. El modelo fue entrenado con MTP multi-step (multi-token prediction), aunque esta cuantizacion GGUF lo omite.

El entrenamiento del modelo base incluye pre-entrenamiento y post-entrenamiento con fusion temprana multimodal (unified vision-language foundation), RL escalado en entornos de millones de agentes y cobertura linguistica de 201 idiomas. La model card del modelo base menciona mejoras en eficiencia de entrenamiento multimodal cercana al 100% respecto a texto puro y frameworks asincronos de RL. No se dispone de datos sobre numero exacto de tokens de entrenamiento ni composicion del dataset en la informacion proporcionada.

## Capacidades

- Generacion de texto en 201 idiomas y dialectos.
- Razonamiento, codigo, matematicas y agentes (segun highlights del modelo base).
- Soporte de entrada multimodal (vision) mediante ficheros mmproj separados (Q8_0 o BF16) con llama-mtmd-cli.
- Capacidades de agente y razonamiento multi-paso (mencionadas en el modelo base).
- Contexto largo de 262.144 tokens nativos.
- Conversacional (tag conversational en el Hub).
- Compatible con endpoints (tag endpoints_compatible).
- Etiquetas think del modelo base (no verificable en esta cuantizacion).

## Casos de uso

- Prototipado de asistentes conversacionales en local: el modelo cabe en GPU de consumo en cuantizaciones Q4_K_M (1.340 GB) o Q5_K_M (1.435 GB), permitiendo iterar rapidamente en desarrollo sin depender de APIs.
- Generacion de codigo en pipelines de CI/CD: con contexto de 262.144 tokens y soporte de tool calling del modelo base, puede integrarse en herramientas de revision o generacion de parches en entornos con recursos limitados.
- Fine-tuning especifico de tareas: la model card del modelo base indica que el tamano de 2B esta pensado para prototipado y fine-tuning de tarea, por lo que esta cuantizacion sirve para evaluar el modelo antes de ajustar.
- Despliegue en CPU o Apple Silicon: al ser GGUF compatible con llama.cpp, puede ejecutarse en Metal o CPU sin GPU dedicada, util para demos y entornos de borde.
- Analisis de documentos largos: con 262.144 tokens de contexto, permite resumir o extraer informacion de documentos extensos en una sola pasada.
- Aplicaciones multilingues: con 201 idiomas soportados, adecuado para traduccion, atencion al cliente o generacion de contenido en mercados con varios idiomas.
- Evaluacion de cuantizaciones: las metricas KL y top-1 frente a BF16 permiten a investigadores medir el impacto de la cuantizacion en sus propios datasets antes de elegir un nivel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona metricas de fidelidad de cuantizacion (divergencia KL y top-1 frente a BF16) sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL |
|---|---:|---:|---:|---:|
| Q8_0 | 2.012 GB | 0.001003 | 0.001141 | 0.001221 |
| Q6_K | 1.575 GB | 0.003011 | 0.003318 | 0.003675 |
| Q5_K_M | 1.435 GB | 0.004360 | 0.005393 | 0.005634 |
| Q4_K_M | 1.340 GB | 0.008638 | 0.010258 | 0.010763 |
| Q4_K_S | 1.224 GB | 0.015275 | 0.021465 | 0.020324 |
| Q3_K_M | 1.111 GB | 0.040729 | 0.058417 | 0.057588 |
| Q2_K | 1.005 GB | 0.083120 | 0.113319 | 0.108705 |

Los datos completos de top-1 agreement estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM estimada: desde ~0.77 GB (IQ2_XXS) hasta ~2.01 GB (Q8_0) solo para pesos; anadir overhead de contexto KV, que crece con la longitud de contexto (hasta 262.144 tokens).
- GPU recomendadas: cualquier GPU con >= 4 GB VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema en cuantizaciones bajas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas; tambien en CPU y Apple Silicon via Metal.
- Opciones de despliegue: llama.cpp (b12343 o posterior), llama-server, llama-mtmd-cli para multimodal; el modelo base es compatible con Transformers, vLLM, SGLang y KTransformers, pero esta cuantizacion GGUF esta orientada a llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-2B (base) | 2B | 262.144 | Apache 2.0 | Hugging Face (Transformers, vLLM, SGLang) |
| Xylolabs/Qwen3.5-2B-GGUF | 2B | 262.144 | Apache 2.0 | GGUF para llama.cpp |
| Qwen3-VL (mencionado en model card) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Esta cuantizacion omite la torre de vision y el bloque MTP del modelo base; para multimodal hay que cargar los ficheros mmproj separados.
- Requiere llama.cpp b12343 o posterior para cargar el conjunto completo de ficheros.
- Las cuantizaciones por debajo de Q4_K_M muestran divergencias KL significativamente mayores (Q2_K: 0.083 en WikiText-2), con riesgo de degradacion en tareas sensibles.
- El modelo base esta pensado para prototipado, fine-tuning y desarrollo, no necesariamente para produccion a gran escala sin evaluacion previa.
- Riesgo de alucinacion inherente a modelos de 2B; no se han publicado evaluaciones de seguridad o sesgos en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE del repositorio.
- El contexto nativo de 262.144 tokens puede requerir VRAM adicional considerable para el KV cache en longitudes maximas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- llama.cpp (referencia de version b12343): https://github.com/ggml-org/llama.cpp/blob/b12343/src/models/qwen35.cpp#L81-L94
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-2B-GGUF/blob/main/BENCHMARKS.md
