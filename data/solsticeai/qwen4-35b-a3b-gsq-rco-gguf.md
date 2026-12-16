# SolsticeAI/Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-GGUF es un espejo no oficial de las cuantizaciones GGUF de precisión mixta publicadas por el laboratorio ISTA-DASLab (Institute of Science and Technology Austria) para el modelo Qwen4-35B-A3B de Qwen. El modelo base es un transformer de mezcla de expertos (MoE) dispersa con 35B parámetros totales, 3B activos por token y una ventana de contexto de 1M de tokens, al que se añade una tabla de embeddings n-gram de 20B parámetros.

El interés técnico de esta publicación reside en el método de cuantización: en lugar de aplicar un único tipo de cuantización uniforme a todos los tensores, GSQ (Gumbel-Softmax Quantization) y RCO (Riemannian Constrained Optimization) asignan un tipo distinto a cada tensor mediante una búsqueda basada en gradientes que reparte el presupuesto de bits según la sensibilidad de cada tensor. Se ofrecen cuatro builds (IQ2_S a 2,75 bits por peso, Q2_K_XL a 3,00, IQ3_XXS a 3,25 e IQ3_S a 3,50) en formato GGUF estándar, ejecutables con llama.cpp.

Este repositorio de SolsticeAI replica byte a byte el commit `e16ce2d` del repositorio original de DASLab, con verificación de tamaños y hashes SHA-256 de los 15 ficheros. Es relevante ahora porque permite ejecutar un MoE de 35B con contexto de 1M en hardware de consumo con cuantizaciones de 2 a 3,5 bits que, según el autor original, cierran buena parte de la brecha entre cuantización escalar y vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa; 40 capas con atencion hibrida: 30 capas de Gated DeltaNet (atencion lineal) y 10 de Qwen Sparse Attention, en patron de 3 lineales por cada 1 dispersa |
| Parametros totales | 35B en el modelo base (34,5B sobre los que se mide el ancho de bits); los metadatos del Hub reportan 20.480.458.752 parametros de pesos, mas una tabla de embeddings n-gram de 20B |
| Parametros activos | 3B por token (8 expertos enrutados activos de 256 por capa, mas 1 experto compartido) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | IQ2_S (2,75 bits/peso), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50); asignacion no uniforme por tensor (por capa, separando gate/up y down en los expertos enrutados). Embedding de tokens en BF16; n-gram embedding en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros divididos en shards, mas un fichero separado para la tabla n-gram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE disperso de 35B parámetros con 3B activos por token. Sus 40 capas combinan dos mecanismos de atención en un patrón repetido de tres capas de Gated DeltaNet (atención lineal) seguidas de una capa de Qwen Sparse Attention. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, más un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B parámetros sobre los que se mide el ancho de bits, por lo que dominan el presupuesto de tamaño. Adicionalmente, el modelo incorpora una tabla de embeddings n-gram de 20B parámetros.

La cuantización se realiza en dos fases. GSQ (Gumbel-Softmax Quantization, arXiv 2604.18556) es un método de cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits manteniendo compatibilidad con formatos escalares estándar como GGUF. RCO (Riemannian Constrained Optimization, arXiv 2605.00649) asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto total de tamaño, reformulando la restricción como una variedad riemanniana suave en espacio logarítmico. La búsqueda asigna el tipo de cuantización por capa (no por experto, algo que GGUF no puede expresar), separando las proyecciones gate/up de la proyección down. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto en formato GGUF para llama.cpp, con soporte de Qwen4 añadido en el PR ggml-org/llama.cpp#33626.
- Razonamiento y matemáticas: el autor original reporta evaluaciones en AIME25 y GPQA-Diamond.
- Generación de código: evaluación reportada en LiveCodeBench v6.
- Ventana de contexto de 1M tokens, adecuada para tareas de contexto largo.
- MoE disperso con 3B parámetros activos por token, lo que reduce el coste computacional por token frente a un modelo denso de 35B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode), visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: las builds de 2,75 a 3,5 bits permiten cargar un MoE de 35B en GPUs con 16-24 GB de VRAM usando llama.cpp con descarga de capas a GPU (`-ngl 99`), algo inviable con los pesos en BF16.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar contratos, informes o bases de código completas en una sola pasada sin troceado ni recuperación externa.
- Asistente de código en local: el modelo puede integrarse en editores o pipelines de CI/CD mediante llama.cpp, aprovechando los 3B parámetros activos para mantener latencia baja en generación de código.
- Razonamiento matemático y científico offline: los benchmarks reportados por el autor (AIME25, GPQA-Diamond) lo sitúan como candidato para entornos sin conexión donde no se puede enviar datos a APIs externas.
- Servidores de inferencia con presupuesto de memoria ajustado: al ser MoE con 3B activos, el coste por token es menor que el de un denso de 35B, útil en despliegues multi-usuario con vLLM o llama.cpp server.
- Investigación en cuantización: los cuatro niveles de bits permiten estudiar la relación entre presupuesto de cuantización y calidad en tareas de razonamiento, comparando directamente IQ2_S, Q2_K_XL, IQ3_XXS e IQ3_S.
- Evaluación reproducible: el espejo incluye comandos de verificación y log de hashes en `reproduce/`, útil para auditorías de integridad de artefactos en entornos regulados.

## Benchmarks y rendimiento

El autor original (DASLab) reporta comparativas entre el modelo base y las cuantizaciones GSQ-RCO en AIME25, GPQA-Diamond y LiveCodeBench v6 (gráfico de barras en el repositorio). Los valores numéricos concretos no están disponibles en la información proporcionada; no se han reproducido mediciones en este espejo.

| Benchmark | Base | IQ2_S | Q2_K_XL | IQ3_XXS | IQ3_S |
|---|---|---|---|---|---|
| AIME25 | no disponible | no disponible | no disponible | no disponible | no disponible |
| GPQA-Diamond | no disponible | no disponible | no disponible | no disponible | no disponible |
| LiveCodeBench v6 | no disponible | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: depende de la build. A 2,75 bits/peso sobre 34,5B parámetros, los pesos ocupan aproximadamente 11,9 GB; a 3,00 bits, unos 12,9 GB; a 3,25 bits, unos 14,0 GB; a 3,50 bits, unos 15,1 GB. A ello se suman las estructuras de atención y el KV cache, que con 1M de contexto puede ser muy grande. El embedding de tokens (BF16) y la tabla n-gram (BF16 o Q8_0) los mantiene llama.cpp en memoria del sistema, por lo que no consumen VRAM.
- GPU recomendadas: RTX 4090 (24 GB) y RTX 3090 (24 GB) pueden alojar las builds IQ2_S a IQ3_S con margen para KV cache moderado; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16GB) pueden alojar IQ2_S e IQ3_XXS con contexto reducido. A100 (40/80 GB) y H100 permiten contexto largo y mayor paralelismo.
- Cabe en GPU de consumo: sí, en GPUs de 16-24 GB según la build y la longitud de contexto.
- Opciones de despliegue: llama.cpp (requiere la versión con soporte de Qwen4, PR ggml-org/llama.cpp#33626). El formato GGUF es compatible con llama-cli y llama-server; no se mencionan otros motores (vLLM, TGI, Ollama) en la información disponible.
- Latencia y throughput: no disponibles. Cabe esperar que el patrón MoE con 3B activos reduzca el coste por token frente a un denso de 35B, pero no hay cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B | 3B | 1M | BF16 | Apache 2.0 |
| Qwen4-35B-A3B GSQ-RCO (este) | 35B | 3B | 1M | IQ2_S a IQ3_S (2,75-3,50 bits) | Apache 2.0 |
| Alternativas de cuantización uniforme de Qwen4-35B-A3B | 35B | 3B | 1M | tipos GGUF uniformes | Apache 2.0 |

No se dispone en la información proporcionada de modelos comparables de otros autores con datos verificables de parámetros, contexto y rendimiento. La comparación relevante es frente al modelo base en BF16 y frente a cuantizaciones GGUF uniformes del mismo modelo base, que no se detallan en la información disponible.

## Limitaciones y advertencias

- Este repositorio es un espejo no oficial: SolsticeAI no ha realizado las cuantizaciones; todo el crédito corresponde a ISTA-DASLab. Se recomienda usar el repositorio upstream para actualizaciones.
- Los benchmarks citados son los del autor original y no han sido re-medidos en este espejo.
- Las cuantizaciones de 2,75 a 3,5 bits implican pérdida de calidad frente al modelo en BF16; el grado exacto de degradación por tarea no está cuantificado en la información disponible.
- La ventana de 1M tokens exige un KV cache muy grande; en GPUs de consumo habrá que reducir el contexto efectivo o usar cuantización del KV cache.
- Requiere una versión de llama.cpp con soporte de Qwen4 (PR #33626); versiones anteriores no cargarán los ficheros.
- El fichero de la tabla n-gram debe descargarse por separado y enlazarse con el nombre esperado (ver comandos del README); sin él la inferencia no funciona correctamente.
- La asignación de cuantización es por capa, no por experto, por limitación de GGUF; no se puede ajustar por experto individual.
- Sesgos conocidos, riesgo de alucinación e idiomas soportados: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; el modelo base Qwen4-35B-A3B también es Apache 2.0 según los metadatos.

## Enlaces

- Repositorio espejo: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Repositorio upstream (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Commit fijado: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/e16ce2d2a5dd6d30fbb0b65b53b98043a484ffce
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Paper RCO: https://arxiv.org/abs/2605.00649
- Código RCO: https://github.com/IST-DASLab/RCO
- Laboratorio DASLab: https://github.com/IST-DASLab
- PR de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/pull/33626
- X de SolsticeAI: https://x.com/TheSolsticeAI
- Discord de SolsticeAI: https://discord.gg/rhE9zdKyE4
- GitHub de SolsticeAI: https://github.com/Solstice-Labs
- Web de SolsticeAI: https://solsticeai.ml
