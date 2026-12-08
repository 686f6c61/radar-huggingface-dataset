# The-freezer/Cyber-Frost-35B-RCO-Imatrix-GGUF

## Resumen

Cyber-Frost-35B-RCO-Imatrix-GGUF es una colección de cuantizaciones GGUF de precisión mixta del modelo base Blackfrost-AI/Cyber-Frost-35B, publicado por el usuario The-freezer dentro del espacio comunitario "The Freezer" de Blackfrost AI. El modelo base es un derivado de Qwen/Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) con 35 mil millones de parámetros totales y 3 mil millones activos por token, modificado por Blackfrost AI para tareas de ciberseguridad (red-team, purple-team) y con un contexto nativo de hasta 1 millón de tokens. Esta ficha describe el repositorio de cuantizaciones, no los pesos BF16 originales.

El repositorio ofrece cuatro niveles de cuantización no uniforme (de 2,75 a 3,50 bits por peso) construidos con la metodología RCO-Imatrix, que combina un mapa de precisión por tensor derivado de optimización con restricciones riemannianas (RCO, arXiv:2605.00649) con calibración escalar mediante llama-imatrix. El objetivo es reducir la huella de VRAM a un rango de aproximadamente 11,9 a 15,1 GB, permitiendo ejecutar un modelo de 35B en GPUs de consumo de 12 a 24 GB y en Apple Silicon, preservando la arquitectura MoE completa, el proyector de visión (mmproj) y la cabeza de predicción multi-token (MTP) actualizada.

El modelo resulta relevante para desarrolladores e investigadores que necesitan desplegar un modelo de razonamiento y ciberseguridad con contexto extremadamente largo y capacidades multimodales en hardware asequible. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el estado de publicación de los pesos es todavía incipiente: el repositorio se creó el 8 de diciembre de 2026, no registra descargas y la propia model card indica que la construcción y verificación están en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (variante Qwen4), con cabeza MTP (multi-token prediction) y proyector de visión |
| Parametros totales | 35B (modelo base); tabla n-gram de 20,5B almacenada aparte |
| Parametros activos | 3B (por token) |
| Longitud de contexto | 1M tokens nativos (según tags y model card) |
| Tipos de cuantizacion | IQ2_S (2,75 bpw), Q2_K_XL (3,00 bpw), IQ3_XXS (3,25 bpw), IQ3_S (3,50 bpw); tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards de 2 partes y mmproj BF16 para visión |

## Arquitectura y entrenamiento

El modelo base Cyber-Frost-35B es un derivado de Qwen/Qwen4-35B-A3B con modificación de pesos de dominio ("domain-weight-modified") orientada a ciberseguridad, según declara el autor. La arquitectura es un transformer con mezcla de expertos: 35B parámetros totales con 3B activos por token, atención densa, expertos compartidos y "hyper-connections". Incorpora una cabeza de predicción multi-token (MTP, capa blk.40) actualizada por Qwen el 7 de diciembre de 2026, que permite decodificación especulativa. También incluye una tabla n-gram de 20,5B parámetros para decodificación asistida por n-gramas, almacenada por separado y mapeada en memoria desde disco sin ocupar VRAM.

El proceso de cuantización de este repositorio (RCO-Imatrix) reproduce las 911 asignaciones de tipo GGML por tensor publicadas por ISTA-DASLab para Qwen4-35B-A3B-GSQ-RCO, derivadas de optimización con restricciones riemannianas (RCO). Las capas críticas se protegen con mayor precisión: atención densa, expertos compartidos en Q8_0, hyper-connections en Q8_0, embeddings en BF16 y capa de salida en Q5_K/Q6_K; las proyecciones de expertos enrutados (ffn_gate_exps, ffn_up_exps, ffn_down_exps) se asignan de forma no uniforme por sensibilidad. Como el refinador GSQ IQuant de ISTA-DASLab no está disponible en abierto, cada tensor se cuantiza con llama-quantize guiado por una matriz de importancia (imatrix) calculada específicamente sobre el modelo base, incluyendo cobertura de la capa MTP. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso, con soporte de modo de razonamiento (tag "reasoning" en el repositorio).
- Capacidades multimodales de imagen a texto mediante el proyector de visión mmproj-BF16 (pipeline image-text-to-text).
- Especialización en ciberseguridad: casos de red-team y purple-team según los tags del repositorio.
- Contexto nativo de 1 millón de tokens, adecuado para documentos y conversaciones muy extensas.
- Decodificación especulativa mediante la cabeza MTP y decodificación asistida por n-gramas con la tabla de 20,5B parámetros.
- No se especifica en la información disponible soporte explícito de tool calling o function calling.
- Idiomas soportados: no disponible.

## Casos de uso

- Análisis de seguridad de código y configuración: el modelo puede revisar repositorios o ficheros de configuración extensos en una sola pasada gracias al contexto de 1M tokens, señalando patrones de riesgo y malas prácticas.
- Ejercicios de red-team asistidos: generación de hipótesis de ataque, revisión de superficies de exposición y redacción de informes de hallazgos, aprovechando el ajuste de dominio en ciberseguridad del modelo base.
- Análisis de registros (logs) y telemetría: ingestión de volúmenes grandes de eventos en el contexto largo para correlacionar incidentes y resumir cronologías.
- Revisión de documentos técnicos y normativos: lectura de especificaciones, políticas o runbooks completos con preguntas de seguimiento multi-turno sin perder el hilo.
- Asistencia multimodal en operaciones: interpretación de capturas de pantalla, diagramas de red o paneles de monitorización mediante el proyector de visión.
- Despliegue en estaciones de trabajo con GPU de consumo: al ocupar entre 11,9 y 15,1 GB de VRAM con -ngl 99, permite ejecutar un modelo de 35B en tarjetas de 12 a 24 GB o en Apple Silicon, útil para entornos de laboratorio sin clúster.
- Evaluación e investigación de cuantización: los audits por tensor publicados en tensor-allocation/ permiten estudiar el impacto de la asignación de precisión por capa en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las mediciones de perplejidad en WikiText-2 frente al maestro BF16 y las comprobaciones de coherencia están pendientes ("Pending") y se publicarán al finalizar la construcción. No se inventan cifras.

## Requisitos de hardware

- VRAM estimada en GPU con -ngl 99: aproximadamente 11,88 GB (IQ2_S), 12,96 GB (Q2_K_XL), 14,03 GB (IQ3_XXS) y 15,11 GB (IQ3_S); el proyector de visión añade unos 0,90 GB.
- Embeddings de tokens: 1,02 GB adicionales en RAM (BF16).
- Tabla n-gram: 0 GB de VRAM; se mapea desde SSD (unos 40,96 GB en BF16 o 21,76 GB en Q8_0).
- GPUs objetivo: tarjetas de consumo de 12 a 24 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090 24 GB) y sistemas Apple Silicon; no se mencionan A100 ni H100 en la información disponible.
- Opciones de despliegue: llama.cpp, con compilación que incluya soporte Qwen4 (PR ggml-org/llama.cpp#33626 o master posterior). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Frost-35B-RCO-Imatrix-GGUF (este) | 35B totales / 3B activos | 1M | GGUF 2,75–3,50 bpw | Apache 2.0 | Pesos en construccion, 0 descargas |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | 1M (heredado de Qwen4) | GGUF GSQ-RCO | no disponible en la informacion | Publicado segun la model card |
| Blackfrost-AI/Cyber-Frost-35B (modelo base) | 35B totales / 3B activos | 1M | BF16 | Apache 2.0 | Publicado |

La comparación con el modelo base y con la cuantización de referencia de ISTA-DASLab se basa únicamente en lo citado en la model card; no se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- El repositorio se encontraba en construcción en el momento de la información: los shards GGUF, las métricas de perplejidad y los SHA256SUMS estaban pendientes de subida, y el tamaño del repo figura como 0,0 GB. No es un artefacto listo para producción.
- El ajuste de dominio en ciberseguridad puede incrementar el riesgo de respuestas sesgadas hacia escenarios ofensivos; debe revisarse su uso en entornos controlados.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado en cuantizaciones de 2–3 bits; la propia model card advierte que un tier de 2 bits podría degradarse materialmente frente a GSQ.
- La cuantización es RCO-Imatrix, no GSQ-RCO: la asignación por tensor se replica, pero la cuantización escalar usa imatrix, lo que puede diferir del resultado de referencia.
- Idiomas soportados no disponibles; no se garantiza un rendimiento adecuado en castellano.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales de Qwen4.
- Requiere una compilación de llama.cpp con soporte Qwen4; versiones anteriores no cargarán el modelo.
- El contexto de 1M tokens implica un coste de memoria KV considerable que no se cuantifica en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/The-freezer/Cyber-Frost-35B-RCO-Imatrix-GGUF
- Modelo base: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Cuantización de referencia GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper RCO: https://arxiv.org/abs/2605.00649
- Repositorio GSQ (issue de refinador IQuant): https://github.com/IST-DASLab/GSQ/issues/9
- PR de soporte Qwen4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
