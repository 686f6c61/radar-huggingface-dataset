# Santhoshsathish94/Qwen4-35B-A3B-HG4-16R-OP

## Resumen

Qwen4-35B-A3B-HG4-16R-OP es una conversión cuantizada del modelo Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. La conversión la publica el usuario Santhoshsathish94 bajo el formato propietario Clover HG4-16R-OP, que comprime los pesos a 4,125 bits por peso (bpw) manteniendo routers y capas de atención en precisión FP32 o HG8. Está pensada para ejecutarse sobre el runtime nativo de Clover, escrito en C11 con aceleración CUDA.

El interés de esta ficha reside en su enfoque de cuantización: en lugar de un INT4 de bloque uniforme, aplica una transformada de Hadamard rápida (FWHT-128), una tabla de cuantización gaussiana Lloyd-Max de 15 niveles y calibración Shrinkage-LDLQ sobre 2.048 tokens. Según la model card, esto preserva los enrutadores MoE de 256 expertos con un top-k Jaccard de 1,0000 y una similitud coseno de router de 0,9999999, evitando el cambio de asignación de expertos típico de las cuantizaciones agresivas.

El modelo conserva la ventana de contexto de 1.048.576 tokens del original mediante QwenSparseAttention con indexador comprimido y capas GatedDeltaNet de estado constante, además de un codificador de visión y vídeo nativo de 27 capas. El footprint activo en GPU es de 17,878 GiB, lo que permite ejecutarlo en una única GPU de consumo de 24 GB, con la embedding PLE de 20.500 millones de parámetros mapeada en memoria del host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con capas GatedDeltaNet (SSM) y QwenSparseAttention; 40 capas |
| Parametros totales | 35.000 millones (aproximado, según nombre del modelo) |
| Parametros activos | Aproximadamente 3.000 millones (top_k=8 sobre 256 expertos) |
| Longitud de contexto | 1.048.576 tokens (QSA con indexer_budget de 2.048 bloques comprimidos de 4 tokens, 2 cabezas KV) |
| Tipos de cuantizacion | HG4-16R-OP a 4,125 bpw (FWHT-128 + LUT16 Lloyd-Max gaussiano de 15 niveles + Shrinkage-LDLQ); HG8-16R para atención y expertos compartidos; FP32 para routers y normas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Archivos propietarios .hg4 y .hg8 (meta.bin, layer_XX.hg4, experts_XX.hg4, ple_part_0..7.hg4, vision_encoder.hg8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas que combina dos mecanismos de atención: capas GatedDeltaNet con estado constante O(1) y puerta sigmoide, y capas QwenSparseAttention con un indexador que comprime bloques de 4 tokens y un presupuesto de 2.048 bloques, lo que permite sostener un contexto de 1.048.576 tokens sin almacenar todo el KV en memoria. Cada capa incluye conexiones hiperbólicas de 4 flujos tanto en atención como en MLP, y una cola MoE con 256 expertos y top_k=8. Además incorpora una Per-Layer Embedding (PLE) de 20.500 millones de parámetros en la capa 1, implementada como tabla N-gram con hashing SplitMix64 de módulo primo, y una cabeza de Multi-Token Prediction (MTP) para decodificación especulativa nativa.

La conversión Clover no reentrena el modelo, sino que cuantiza los pesos: aplica rotación ortonormal FWHT-128 por bloques, cuantización gaussiana Lloyd-Max de 15 niveles con tabla LUT16, calibración Shrinkage-LDLQ sobre 2.048 tokens y un ajuste SwiGLU Equilibrium (pre_diag). Los routers MoE se mantienen en FP32 rotado por Hadamard para preservar la asignación de expertos, y la lm_head se calibra sobre los estados ocultos finales, alcanzando un coseno de logits de 0,998022 y un acuerdo top-1 del 92,19% frente al BF16 exacto. El runtime es una biblioteca C11 con dos módulos CUDA (libqwen4_35b_hg4_engine.so y libhg_cuda_accel.so) que incluye agrupación dinámica de peticiones multiagente.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto de hasta 1.048.576 tokens.
- Generación de código y matemáticas (capacidades heredadas del modelo base Qwen4, no verificadas de forma independiente en esta conversión).
- Visión y vídeo: codificador ViT nativo de 27 capas en HG8-16R / FP16.
- Decodificación especulativa mediante la cabeza MTP incluida en el paquete.
- Soporte de tool calling y function calling (heredado del modelo base; no documentado explícitamente en la model card de la conversión).
- Razonamiento multi-paso y flujos de agentes, con agrupación de peticiones multiagente integrada en el runtime C11.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: la model card no menciona etiquetas think para esta conversión.

## Casos de uso

- Procesamiento de documentos largos: análisis y resumen de contratos, informes o expedientes de cientos de miles de tokens aprovechando la ventana de 1.048.576 tokens y la atención dispersa con indexador comprimido.
- Asistencia de código en producción: integración en pipelines de CI/CD para revisión automática de parches y generación de tests, con el modelo servido en una GPU de 24 GB.
- Agentes autónomos multi-paso: el runtime agrupa peticiones de varios agentes en un mismo lote dinámico, lo que reduce el coste por consulta en orquestaciones con muchas llamadas cortas.
- Análisis de vídeo e imagen: el codificador ViT de 27 capas permite tareas de descripción, moderación o extracción de información de fotogramas.
- Despliegue en estación de trabajo: con 17,878 GiB de footprint activo cabe en una RTX 3090 o RTX 4090, útil para prototipado local sin clúster.
- Servicio de atención al cliente con contexto largo: conversaciones multi-turno con historial extenso y recuperación de conocimiento embebido en el prompt.
- Investigación en cuantización: la preservación de routers FP32 y la calibración de lm_head lo hacen útil como referencia para estudiar el impacto de la cuantización en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de fidelidad de la cuantización frente al BF16:

| Metrica | Valor |
|---|---|
| Coseno de logits (lm_head) | 0,998022 |
| Acuerdo top-1 (lm_head) | 92,19% |
| Coseno de router MoE | 0,9999999 |
| Jaccard top-k de expertos | 1,0000 |

## Requisitos de hardware

- VRAM activa en GPU: 17,878 GiB (40 capas + embed + lm_head + expertos MoE en 15,49 GiB).
- PLE en memoria del host: 9,835 GiB vía mmap, 0 B de VRAM; requiere al menos 10 GB de RAM libre.
- Cabe en GPU de consumo de 24 GB (RTX 3090, RTX 4090) con más de 6 GiB de margen para KV de contexto largo y lotes agrupados.
- GPU profesionales: A100 40/80 GB y H100 permiten contextos máximos y lotes mayores, aunque la model card no aporta cifras de throughput.
- Despliegue: exclusivamente mediante el runtime Clover (libqwen4_35b_hg4_engine.so y libhg_cuda_accel.so). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, dado el formato propietario .hg4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-HG4-16R-OP | 35B totales / ~3B activos | 1.048.576 | HG4-16R-OP 4,125 bpw | Apache-2.0 | Hugging Face, runtime Clover |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1.048.576 | BF16 | Apache-2.0 | Hugging Face, ecosistema estándar |
| Cuantizaciones GGUF Q4_K_M del base | 35B totales / ~3B activos | 1.048.576 | INT4 de bloque (~4,5-5,0 bpw) | Apache-2.0 | llama.cpp y derivados |

La comparación con el modelo base es la más directa: la conversión Clover reduce el peso a 4,125 bpw con routers en FP32, mientras que las cuantizaciones GGUF genéricas suelen cuantizar también los routers y no soportan la PLE de 20,5B sin offload a Python. No se dispone de datos de benchmarks que permitan comparar calidad de forma objetiva.

## Limitaciones y advertencias

- No hay benchmarks publicados: el rendimiento real frente al modelo base no está verificado de forma independiente.
- Dependencia total del runtime Clover: sin soporte en vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad y la integración en infraestructura estándar.
- La PLE de 20,5B requiere 9,835 GiB de RAM del host; en entornos con memoria limitada puede degradar la latencia.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- Sesgos del modelo base no documentados en la información disponible.
- Idiomas soportados no especificados; no se puede garantizar cobertura multilingüe más allá de la del modelo original.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del runtime Clover, que no se detallan.
- El repositorio tiene 17 descargas y 1 like en el momento de la consulta: es una conversión de un tercero, no oficial de Qwen, con validación comunitaria mínima.
- El acuerdo top-1 del 92,19% en lm_head implica que aproximadamente 8 de cada 100 predicciones difieren del BF16 exacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santhoshsathish94/Qwen4-35B-A3B-HG4-16R-OP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio del runtime Clover: no disponible
- Demo: no disponible
