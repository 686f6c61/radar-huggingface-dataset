# nota-ai/Amazon-Ergo-NVFP4-Global-Pruned-15

## Resumen

Amazon-Ergo-NVFP4-Global-Pruned-15 es una versión comprimida y optimizada del modelo Amazon-FMR/Ergo-bf16, desarrollada por Nota Inc. (nota-ai). Combina dos técnicas de compresión: cuantización NVFP4 (formato de 4 bits de NVIDIA, vía ModelOpt) y una poda no uniforme de expertos enrutados del 15% (de 16.128 a 13.712 expertos). El resultado es un checkpoint de 529 GiB frente a los 583 GiB del original, con 943.376.332.176 parámetros totales y una arquitectura MoE.

El modelo está pensado para servir el Ergo original con la mitad de GPUs: la model card demuestra un contexto de 1M tokens con decodificación especulativa DSpark sobre 4 × B200 (TP4) en lugar de 8 × B200, manteniendo una media de benchmarks de 87,17 frente a 88,18 del original (una caída de 1,01 puntos). Es relevante porque reduce el coste de despliegue de un modelo de casi un billón de parámetros sin degradar de forma significativa tareas de instrucciones, matemáticas y código.

La ficha describe una variante de inferencia (no un modelo base nuevo): requiere una imagen específica de vLLM (`vllm/vllm-openai:amazon-fmr-ergo`) y un parche para cargar los pesos NVFP4 de los expertos enrutados y los recuentos de expertos por capa. La licencia es la Amazon Ergo Open-Weights License y el modelo no es una release oficial de Amazon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) transformer; capa 0 densa, capas 1–63 MoE; expertos enrutados 200–256 por capa (capas 1, 2, 62 y 63 conservan los 256) |
| Parametros totales | 943.376.332.176 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt) en expertos enrutados; KV cache en fp8; checkpoint original en MXFP4 como referencia |
| Idiomas soportados | en, ko |
| Licencia | amazon-ergo-open-weight-license (Amazon Ergo Open-Weights License, con Acceptable Use Policy en Exhibit A) |
| Formato de pesos | safetensors (NVFP4), librería vLLM |
| Expertos enrutados | 16.128 → 13.712 (15% podados, poda no uniforme de Nota) |
| Tamano del checkpoint | 529 GiB (original: 583 GiB) |
| Tamano del repo | 568,5 GB |
| Modelo base | Amazon-FMR/Ergo-bf16 |
| Decodificacion especulativa | DSpark (modelo draft Amazon-FMR/Ergo-dspark, 8 tokens especulativos) |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo-bf16 es un transformer con arquitectura MoE: la capa 0 es densa y las capas 1 a 63 son capas MoE con entre 200 y 256 expertos enrutados por capa (las capas 1, 2, 62 y 63 mantienen los 256 completos). Nota Inc. aplica sobre él una poda no uniforme de expertos que elimina el 15% de los expertos enrutados (de 16.128 a 13.712), respetando los recuentos por capa y conservando intactas las capas citadas. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset del modelo base.

Sobre el checkpoint podado se aplica cuantización NVFP4 mediante ModelOpt de NVIDIA, que cuantiza a 4 bits los pesos de los expertos enrutados. La innovación operativa más destacable es el soporte de decodificación especulativa DSpark con 8 tokens especulativos y un modelo draft separado (`Amazon-FMR/Ergo-dspark`), que permite mantener el contexto de 1M tokens sobre 4 × B200 con TP4 en lugar de 8 × B200. Además, se incluye un fichero de tácticas de kernel MoE (`ergo_nvfp4_p15_tactics.json`) generado en B200 con FlashInfer 0.7.4, CUDA 13.0 y cuDNN 9.24.0, que evita el autotune de kernels en cada arranque y reduce el tiempo de inicio del servidor de 70 min 17 s a 6 min 32 s.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 1M tokens.
- Razonamiento matemático (AIME 2026 con 100,00 en la variante comprimida).
- Generación de código (LiveCodeBench v6 con 81,32).
- Razonamiento de conocimiento general y científico (GPQA-Diamond con 88,89).
- Seguimiento de instrucciones (IFEval 94,82; IFBench 70,67).
- Tool calling / function calling: soportado vía `--enable-auto-tool-choice --tool-call-parser ergo --tool-strict-level function`.
- Modo de razonamiento explícito: parser de razonamiento dedicado (`--reasoning-parser ergo`).
- Capacidades multilingües limitadas a inglés y coreano (BenchMAX IFEval-ko, KoBALT, CLIcK).
- Decodificación especulativa DSpark para acelerar la generación.
- Soporte de expert parallelism y tensor parallelism en vLLM.

## Casos de uso

- **Atención al cliente automatizada en inglés y coreano**: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales de cliente, documentación de producto y políticas en la misma ventana sin truncar. Adecuado para mercados coreano y angloparlante.
- **Generación de código en producción**: con LiveCodeBench v6 de 81,32 y soporte de tool calling, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y corrección automática de errores mediante llamadas a herramientas.
- **Razonamiento matemático y científico asistido**: los resultados en AIME 2026 (100,00) y GPQA-Diamond (88,89) lo hacen apto para asistentes de investigación que resuelven problemas de varios pasos con verificación intermedia.
- **Análisis de documentación extensa**: con 1M tokens de contexto puede procesar informes anuales, expedientes legales o bases de código completas en una sola pasada, extrayendo respuestas con referencias al documento original.
- **Agentes autónomos multi-step**: el soporte de function calling estricto y el parser de razonamiento permiten construir agentes que planifican, invocan APIs y validan resultados en cadena.
- **Despliegue económico de un modelo de gran escala**: al reducir de 8 × B200 a 4 × B200 con TP4, permite ofrecer un modelo de casi un billón de parámetros en infraestructura de 4 GPUs B200, con tiempos de arranque de servidor de 6 min 32 s gracias al fichero de tácticas.
- **Evaluación comparativa de técnicas de compresión**: sirve como referencia para medir el impacto de la poda de expertos y la cuantización NVFP4 sobre benchmarks de instrucciones, código y matemáticas en inglés y coreano.

## Benchmarks y rendimiento

| Benchmark | Original MXFP4 (B200 × 8) | Esta versión (B200 × 4) | Δ |
|---|---|---|---|
| IFEval (inglés) | 94,82 | 94,82 | +0,00 |
| IFBench (inglés) | 68,33 | 70,67 | +2,34 |
| GPQA-Diamond (inglés) | 91,41 | 88,89 | -2,52 |
| AIME 2026 (inglés) | 100,00 | 100,00 | +0,00 |
| LiveCodeBench v6 (inglés) | 84,07 | 81,32 | -2,75 |
| BenchMAX IFEval-ko (coreano) | 95,10 | 93,71 | -1,39 |
| KoBALT (coreano) | 80,00 | 78,14 | -1,86 |
| CLIcK (coreano) | 91,68 | 89,82 | -1,86 |
| **Media** | **88,18** | **87,17** | **-1,01** |

Condiciones de evaluación: longitud máxima de generación de 65.536 tokens (incluido razonamiento), temperatura 1,0, top-p 0,99, según el `generation_config.json` de Ergo. El original se ejecutó en B200 × 8 (DP2 × TP4) con los mismos ajustes.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint ocupa 529 GiB en NVFP4; con overhead de activaciones, KV cache en fp8 y contexto de 1M tokens, se requiere un pool de al menos 4 GPUs de 192 GB (B200) para el despliegue de referencia.
- **GPU recomendadas**: NVIDIA B200 × 4 con TP4 y expert parallelism. El fichero de tácticas de kernel MoE solo aplica a B200; en otras GPUs FlashInfer lo ignora y ejecuta el autotune por defecto (más de una hora de arranque, mitigable con `VLLM_ENGINE_READY_TIMEOUT_S=7200`).
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de consumo; el tamaño del checkpoint y la necesidad de NVFP4 con kernels FlashInfer/TRT-LLM impiden su uso en hardware consumer.
- **Opciones de despliegue**: exclusivamente vLLM con la imagen `vllm/vllm-openai:amazon-fmr-ergo` (vLLM `0.1.dev26190+g7fd7b0f93`) parcheada con `patch/apply_patch.py`. Backends requeridos: `--moe-backend flashinfer_trtllm`, `--attention-backend FLASHINFER`, KV cache `fp8` con exclusión de capas `sliding_window`.
- **Latencia y throughput**: no se publican cifras de throughput ni latencia por token. Se documenta el tiempo de arranque del servidor: 70 min 17 s sin fichero de tácticas y 6 min 32 s con `ergo_nvfp4_p15_tactics.json` en B200.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Amazon-Ergo-NVFP4-Global-Pruned-15 (esta versión) | 943,4 B (MoE) | 1.048.576 | Amazon Ergo Open-Weights | Hugging Face, requiere parche vLLM | Media de benchmarks 87,17; 4 × B200 |
| Amazon-FMR/Ergo-bf16 (original) | no disponible | 1.048.576 (según model card del original) | Amazon Ergo Open-Weights | Hugging Face | Media de benchmarks 88,18; 8 × B200; referencia de comparación |
| Amazon-FMR/Ergo (MXFP4) | no disponible | 1.048.576 | Amazon Ergo Open-Weights | Hugging Face | Variante cuantizada MXFP4 del original; base de la columna "Original" en benchmarks |
| Amazon-FMR/Ergo-dspark | no disponible | no disponible | Amazon Ergo Open-Weights | Hugging Face | Modelo draft para decodificación especulativa DSpark |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~1 billón de parámetros con contexto de 1M) en la documentación proporcionada.

## Limitaciones y advertencias

- **Degradación por compresión**: la poda del 15% de expertos y la cuantización NVFP4 provocan caídas medibles en GPQA-Diamond (-2,52), LiveCodeBench v6 (-2,75) y benchmarks coreanos (-1,39 a -1,86). En tareas de razonamiento científico y código conviene validar el comportamiento frente al original.
- **Cobertura lingüística limitada**: solo inglés y coreano; no hay soporte declarado de español ni de otros idiomas.
- **Complejidad de despliegue**: requiere una imagen concreta de vLLM, un parche manual y variables de entorno específicas; no funciona con versiones estándar de vLLM, llama.cpp, Ollama ni TGI.
- **Dependencia de hardware NVIDIA**: el fichero de tácticas MoE solo es válido en B200 con FlashInfer 0.7.4, CUDA 13.0 y cuDNN 9.24.0; en otras GPUs el arranque puede superar la hora por autotune.
- **Riesgo de alucinación**: no se documenta ninguna mitigación específica; como todo modelo generativo, puede producir contenido factualmente incorrecto, especialmente en contextos muy largos.
- **Sesgos**: no se publica información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento del modelo base.
- **Licencia y uso comercial**: se rige por la Amazon Ergo Open-Weights License, incluida su Acceptable Use Policy (Exhibit A). Nota Inc. solicita contacto comercial (`contact@nota.ai`) para usar los componentes comprimidos en fines comerciales. No es una release oficial de Amazon ni está respaldada por Amazon.
- **Restricción de derechos de terceros**: la licencia prohíbe expresamente el uso que infrinja derechos de propiedad intelectual de terceros.
- **Madurez**: el repositorio tiene 0 descargas y 3 likes en el momento de la consulta, y la fecha de creación es 2026-12-03; se trata de una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nota-ai/Amazon-Ergo-NVFP4-Global-Pruned-15
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo original (referencia de benchmarks): https://huggingface.co/Amazon-FMR/Ergo
- Modelo draft DSpark: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Licencia Amazon Ergo Open-Weights: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Contacto comercial de Nota Inc.: contact@nota.ai
