# Plaguekind/Qwen4-35B-A3B-NVFP4-basalt

## Resumen
Qwen4-35B-A3B-NVFP4-basalt es una conversión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Plaguekind. Se trata de un modelo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, que incorpora 256 expertos con top-k 8, una torre de visión Qwen3-VL y un cabezal de predicción multietapa (MTP) para decodificación especulativa. La conversión transforma los pesos FP8 originales al formato propietario `.basalt` con cuantización NVFP4 en los expertos enrutados, orientado a despliegue eficiente en GPUs Blackwell.

El interés de esta ficha radica en que combina tres elementos poco habituales: cuantización de 4 bits en punto flotante (NVFP4) aplicada a los expertos de un MoE, un formato de empaquetado de fichero único (`.basalt`) con motor propio, y la inclusión del drafter MTP y la sección de visión dentro del mismo artefacto. El resultado es un fichero de aproximadamente 45 GB que, según el autor, permite mantener los expertos y la KV cache en VRAM de una tarjeta Blackwell de 32,6 GB, dejando la tabla PLE de n-gramas en RAM del sistema.

La relevancia actual es doble: por un lado, demuestra una ruta de cuantización reproducible desde la release FP8 oficial de NVIDIA Model Optimizer; por otro, ejemplifica la tendencia a empaquetar modelos multimodales con decodificación especulativa y contexto nativo de 1M de tokens en artefactos optimizados para hardware concreto. No obstante, la información pública es escasa y la mayoría de especificaciones provienen exclusivamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas Gated DeltaNet + 10 capas QSA, 256 expertos, top-k 8, MTP drafter de 1 capa, torre de visión Qwen3-VL, tabla PLE de n-gramas (20B) en capa 2 |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (3B) |
| Longitud de contexto | 1M tokens nativo (KV solo crece en las 10 capas QSA) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), Q8_0 (cabeza de salida, embedding de tokens, tabla PLE, copias de hiperconexión), Q6_K/Q8_0 (proyecciones densas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único, ~45 GB) |
| Dimensiones internas | 2048 hidden / 16 cabezas / 32 cabezas de valor GDN / indexer de 128 / ancho de experto 512 / rango HC 256 |
| Modelo base | Qwen/Qwen4-35B-A3B (release FP8 oficial de NVIDIA Model Optimizer) |
| Libreria / motor | basalt (build con `-DBASALT_MODELS=qwen4exp`) |
| Tamano del repositorio | 45,4 GB |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos y enrutamiento top-k 8, combinando 30 capas Gated DeltaNet (atención lineal de estado recurrente) con 10 capas QSA (atención con indexer de 128 dimensiones). Esta mezcla reduce el coste de atención en contextos largos: la KV cache solo se materializa en las 10 capas QSA, lo que permite sostener 1M de tokens con un crecimiento de memoria contenido. Adicionalmente incorpora una tabla PLE (n-gram embedding) de 20B parámetros en la capa 2, que funciona como lookup y no como cómputo FFN por token, y un drafter MTP de una capa con sus propios 256 expertos para decodificación especulativa.

La conversión a `.basalt` parte de la release FP8 oficial (57 GB, 33 shards) y re-cuantiza los expertos enrutados a NVFP4 usando las escalas de bloque E4M3 128x128 originales y la regla de Model Optimizer. El proceso se ejecuta con `tools/convert/convert.py` del repositorio basalt (build posterior al merge Qwen4-prep, PR #1242) y tarda unos 8 minutos con 8 workers. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la documentación proporcionada.

## Capacidades
- Generación de texto y razonamiento multietapa, con modo de pensamiento (etiquetas think) heredado del modelo base Qwen4.
- Generación de código y resolución de problemas matemáticos, aunque no se han publicado métricas específicas para esta conversión.
- Capacidades de visión: la torre Qwen3-VL está incluida en el pack `.basalt`, por lo que el modelo puede procesar imágenes además de texto.
- Decodificación especulativa mediante el drafter MTP de una capa, incluido en el artefacto.
- Contexto nativo de 1M tokens, adecuado para documentos largos y conversaciones multi-turno extensas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card; debe validarse contra el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso
- Análisis de documentación técnica extensa: con 1M de tokens de contexto y KV cache limitada a 10 capas QSA, el modelo puede ingerir repositorios completos o manuales de varios cientos de páginas en una sola pasada sin fragmentación.
- Asistentes de código en IDE: los 3B parámetros activos por token permiten latencias bajas en GPUs Blackwell, y la torre de visión facilita interpretar capturas de pantalla o diagramas de arquitectura junto al código.
- Procesamiento de documentos escaneados con visión: la inclusión de Qwen3-VL en el pack permite extraer información de facturas, formularios o figuras técnicas sin un pipeline OCR separado.
- Despliegue en estación de trabajo con GPU Blackwell de 32,6 GB: el perfil NVFP4 mantiene expertos y KV en VRAM y la tabla PLE en RAM, lo que hace viable ejecutar un modelo de 35B en hardware de gama alta de escritorio.
- Generación aumentada por recuperación (RAG) sobre corpus masivos: el contexto de 1M tokens reduce la necesidad de chunking agresivo y permite incluir decenas de documentos completos como contexto.
- Investigación en cuantización: el artefacto sirve como referencia reproducible para estudiar el impacto de NVFP4 sobre expertos MoE partiendo de una release FP8 oficial, con un script de conversión documentado.
- Evaluación de decodificación especulativa: el drafter MTP integrado permite medir ganancias de throughput frente a decodificación autoregresiva estándar en el mismo artefacto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con el modelo base FP8 o BF16.

## Requisitos de hardware
- VRAM estimada: el autor indica que en una tarjeta Blackwell de 32,6 GB caben los expertos NVFP4 y la KV cache en VRAM, con la tabla PLE (lookup, no cómputo por token) residente en RAM del sistema.
- GPU recomendadas: GPUs Blackwell (arquitectura que soporta NVFP4 de forma nativa). No se especifican modelos concretos más allá de la referencia a "32,6 GB Blackwell".
- GPU de consumo: no confirmado. La cuantización NVFP4 requiere soporte hardware específico; GPUs consumer basadas en Blackwell podrían ser compatibles, pero no se detalla en la información disponible.
- Opciones de despliegue: exclusivamente el motor basalt, compilado con `-DBASALT_MODELS=qwen4exp`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La presencia del drafter MTP sugiere optimización para decodificación especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-basalt | 35B / ~3B | 1M | NVFP4 + Q8_0/Q6_K | Apache 2.0 | `.basalt` |
| Qwen4-35B-A3B (FP8 oficial) | 35B / ~3B | 1M | FP8 (E4M3) | Apache 2.0 | safetensors (33 shards, 57 GB) |
| Qwen4-35B-A3B (BF16, referencia) | 35B / ~3B | 1M | BF16 | Apache 2.0 | no disponible |

La comparación se limita al linaje Qwen4 porque no se han identificado en la información proporcionada otros modelos MoE de 35B con 3B activos, contexto de 1M y soporte de visión comparables. El pack `.basalt` reduce el tamaño de 57 GB (FP8) a ~45 GB, a costa de requerir un motor específico.

## Limitaciones y advertencias
- Dependencia total del motor basalt: el formato `.basalt` no es compatible con ecosistemas estándar (vLLM, llama.cpp, Transformers), lo que limita la portabilidad y el soporte comunitario.
- Requiere una build concreta de basalt (`-DBASALT_MODELS=qwen4exp`, posterior al PR #1242); versiones anteriores no cargarán el modelo.
- Cuantización NVFP4 en expertos: aunque parte de escalas E4M3 oficiales, la re-cuantización puede introducir degradación de calidad no cuantificada en la model card.
- Sin benchmarks publicados: no hay evidencia empírica del impacto de la cuantización sobre MMLU, HumanEval u otras métricas frente al modelo base.
- Idiomas soportados no documentados; el comportamiento multilingüe debe validarse empíricamente.
- Riesgo de alucinación inherente a los modelos generativos, no mitigado ni documentado en esta conversión.
- Sesgos del modelo base no evaluados en la información disponible.
- La licencia Apache 2.0 del modelo base se mantiene, pero el formato y el motor basalt tienen su propia licencia que debe verificarse antes de uso comercial.
- Repositorio con 0 descargas y 3 likes: sin validación comunitaria ni reportes de uso en producción.
- Fecha de creación futura (2026-12-04) en los metadatos de Hugging Face; conviene verificar la integridad y procedencia del artefacto antes de desplegarlo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Plaguekind/Qwen4-35B-A3B-NVFP4-basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 oficial (origen de la conversión): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio basalt (motor y herramientas de conversión): no disponible en la información proporcionada
- Paper o blog técnico del modelo base: no disponible en la información proporcionada
