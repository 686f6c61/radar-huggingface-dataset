# Xylolabs/Qwen4-35B-A3B-Basalt

## Resumen

Qwen4-35B-A3B-Basalt es un paquete de cuantización en formato Basalt v8 del modelo Qwen/Qwen4-35B-A3B, publicado por Xylolabs. Se distribuye como ficheros únicos `.basalt` pensados para GPUs NVIDIA Blackwell (`sm_120`/`sm_121`) y agrupa proyecciones densas en INT8, hiperconexiones en FP8, la tabla de n-gramas en `IQ4_NL`, el codificador de visión, el drafter MTP y el drafter DFlash 2 de RadixArk. El modelo base es un transformer híbrido de atención lineal y atención dispersa con arquitectura MoE (35B parámetros totales, 3B activos) y una ventana de contexto nativa de 1.000.000 de tokens.

La relevancia de esta ficha radica en que ofrece variantes cuantizadas de un modelo multimodal (image-text-to-text) de gran contexto para despliegue local en hardware Blackwell, con métricas de divergencia KL frente a BF16 y soporte de decodificación especulativa mediante DFlash 2, que eleva el throughput de 64-66 tok/s a 105-112 tok/s en una DGX Spark. El paquete se publica bajo licencia Apache 2.0, la misma que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención lineal + atención dispersa) con MoE y embeddings n-gram; codificador de visión incluido |
| Parametros totales | 35B (según el nombre del modelo base) |
| Parametros activos | 3B (según el nombre del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativa, según Qwen4 Highlights) |
| Tipos de cuantizacion | Basalt v8: INT8 en proyecciones densas, FP8 en hiperconexiones, `IQ4_NL` en tabla de n-gramas; variantes STQ a 4, 3 y 2,25 bpw en expertos enrutados; KV cache NVFP4 opcional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribución en NOTICE) |
| Formato de pesos | `.basalt` (Basalt v8); también disponibles GGUF, GSQ-RCO, NVFP4, MLX-4bit, Sushi-STQ y Strata en repositorios separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina atención lineal con atención dispersa, lo que reduce el coste de inferencia y la huella de caché en secuencias largas y permite una ventana nativa de 1.000.000 de tokens. Sobre esa base se añaden embeddings n-gram, que mejoran la calidad sin incrementar el cómputo ni la memoria del acelerador, y un módulo de predicción multi-token (MTP) actualizado en diciembre de 2026 para acelerar la generación. El modelo es MoE, con 35B parámetros totales y 3B activos por token.

La variante Basalt no reentrena el modelo: es una cuantización del checkpoint `c93e56b88723` de Qwen/Qwen4-35B-A3B. El paquete incluye proyecciones densas en INT8, hiperconexiones en FP8, tabla de n-gramas en `IQ4_NL`, codificador de visión, drafter MTP y drafter DFlash 2 de RadixArk para decodificación especulativa. Las variantes STQ cuantizan los expertos enrutados por debajo de 4,5 bits por peso. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`), con codificador de visión incluido en el paquete.
- Contexto nativo de 1.000.000 de tokens, adecuado para tareas de largo horizonte.
- Capacidades agénticas de largo plazo, según los Qwen4 Highlights del modelo base.
- Generación de código (mencionada en la documentación del modelo base).
- Decodificación especulativa mediante drafter MTP y DFlash 2, con incremento de throughput de aproximadamente 1,6-1,7x en DGX Spark.
- Soporte de KV cache en NVFP4 (`--kv nvfp4`) y gestión de la tabla de n-gramas en RAM o acceso directo (`--ple-io ram` / `--ple-io direct`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a su ventana nativa de 1.000.000 de tokens, manteniendo el historial completo sin truncamiento.
- Análisis de documentos extensos con imágenes: al ser un modelo image-text-to-text, puede procesar informes, facturas o capturas junto con texto largo en una sola pasada.
- Asistentes agénticos de largo horizonte: el modelo base está diseñado para tareas de entrega sostenida, por lo que encaja en flujos de trabajo que requieren múltiples pasos y estado persistente.
- Despliegue local en estaciones Blackwell: las variantes STQ de 25-32 GB caben en GPUs con 24-32 GB de VRAM, permitiendo inferencia privada sin conexión.
- Generación de código asistida en pipelines de desarrollo: el modelo base declara capacidades de código; el paquete Basalt permite servirlo localmente con `basalt serve`.
- Procesamiento por lotes de alto throughput: con DFlash 2 se alcanzan 104,9-112,1 tok/s en DGX Spark, útil para tareas de resumen o extracción masiva.
- Investigación en cuantización: las métricas KL publicadas por variante permiten evaluar el compromiso entre tamaño y fidelidad frente a BF16.

## Benchmarks y rendimiento

Métricas de divergencia KL de los expertos enrutados frente a log-probabilidades BF16 exactas (WikiText-2, chat y texto reservado), según la model card:

| Fichero | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|
| `Qwen4-35B-A3B-NVFP4.basalt` | 34,25 GB | 0,065372 | 0,027413 | 0,074712 | 0,055832 | 7/7 |
| `Qwen4-35B-A3B-STQ-4bpw.basalt` | 32,40 GB | 0,053673 | 0,025427 | 0,053775 | 0,044292 | 7/7 |
| `Qwen4-35B-A3B-STQ-3bpw.basalt` | 28,37 GB | 0,089854 | 0,042563 | 0,083656 | 0,072025 | 7/7 |
| `Qwen4-35B-A3B-STQ-2.25bpw.basalt` | 25,35 GB | 0,161252 | 0,084552 | 0,146374 | 0,130726 | 7/7 |

Throughput en NVIDIA DGX Spark (Blackwell GB10 `sm_121`): 64,1-66,1 tok/s en modo plano y 104,9-112,1 tok/s con DFlash 2, con 7/7 comprobaciones greedy superadas en NVFP4, STQ-3bpw y STQ-2.25bpw.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 25,35 GB (STQ-2.25bpw) y 34,25 GB (NVFP4) para los pesos; el repositorio completo ocupa 120,4 GB.
- GPU recomendadas: NVIDIA Blackwell `sm_120`/`sm_121` (por ejemplo, DGX Spark GB10). No se indica compatibilidad con generaciones anteriores.
- Cabe en GPU consumer: las variantes STQ-2.25bpw (25,35 GB) y STQ-3bpw (28,37 GB) pueden caber en GPUs de 32 GB; NVFP4 (34,25 GB) requiere más de 34 GB.
- Opciones de despliegue: `basalt serve` (repositorio jesdga95/basalt). El modelo base es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed, pero el formato `.basalt` requiere el runtime Basalt.
- Latencia y throughput: 64,1-66,1 tok/s en plano y 104,9-112,1 tok/s con DFlash 2 en DGX Spark.
- Opciones de memoria: `--ple-io direct` para hosts con poca RAM o `--ple-io ram` para fijar la tabla de n-gramas en RAM; `--kv nvfp4` para caché KV cuantizada; `--vision dynamic` para el codificador de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | 1.000.000 | Basalt v8 | Apache 2.0 | Cuantización para Blackwell con DFlash 2 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1.000.000 | Transformers (BF16) | Apache 2.0 | Checkpoint original; compatible con vLLM, SGLang, TokenSpeed |
| Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | 1.000.000 | GGUF | Apache 2.0 | Variante GGUF del mismo modelo base |
| Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | 1.000.000 | NVFP4 | Apache 2.0 | Variante NVFP4 del mismo modelo base |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Restricción de hardware: el formato Basalt v8 está diseñado para GPUs NVIDIA Blackwell (`sm_120`/`sm_121`); no se garantiza funcionamiento en generaciones anteriores.
- Las variantes STQ por debajo de 4,5 bits por peso están destinadas a entornos con memoria limitada y presentan mayor divergencia KL (hasta 0,130726 de media en STQ-2.25bpw frente a 0,044292 en STQ-4bpw).
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 con atribución obligatoria en NOTICE; el uso comercial está permitido siempre que se respete la atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria publicada.
- La model card advierte de que las métricas KL se evalúan solo sobre expertos enrutados y no cubren el resto de componentes del paquete.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GGUF
- Variante GSQ-RCO: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-NVFP4
- Variante MLX-4bit: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-4bit
- Variante Sushi-STQ: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Sushi-STQ-3bpw
- Variante Strata: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Strata
- Runtime Basalt: https://github.com/jesdga95/basalt
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Servicio Qwen Cloud: https://www.qwencloud.com
- Ficha Qwen4-35B-A3B en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
