# smalinin/Qwen4-35B-A3B-GSQ-RCO-mobile-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-mobile-GGUF es un conjunto de cuantizaciones GGUF de precisión mixta (no uniformes) del modelo Qwen4-35B-A3B, publicadas por el usuario smalinin a partir de los métodos GSQ y RCO desarrollados en el Deep Algorithms and Systems Lab (DASLab) del Institute of Science and Technology Austria (ISTA). El modelo base es un MoE disperso de 35B parámetros con 3B activos por token, 40 capas con atención híbrida (30 capas de atención lineal Gated DeltaNet y 10 de Qwen Sparse Attention), 256 expertos enrutados por capa (8 activos más un experto compartido), una tabla de embeddings n-gram de 20B parámetros y una ventana de contexto de 1M tokens.

El propósito del repositorio es ofrecer versiones de menor huella de memoria que conserven la calidad del modelo original. En lugar de aplicar un único tipo de cuantización a todos los tensores, cada tensor recibe un tipo distinto asignado mediante una búsqueda basada en gradientes que reparte la precisión según la sensibilidad por tensor bajo un presupuesto de tamaño total. El repositorio ofrece ocho builds en dos familias (IQ y K), desde 2,75 hasta 4,50 bits por peso, con el embedding de tokens en BF16 y la tabla n-gram como archivo separado.

Es relevante porque demuestra que es posible reducir un MoE de 35B a formatos escalares estándar compatibles con llama.cpp (GGUF) sin salir del ecosistema de cuantización escalar, y porque incluye benchmarks comparativos frente al modelo base en tareas de razonamiento y código. A fecha de creación (30 de diciembre de 2026) el repositorio tiene 0 descargas y 0 likes, lo que indica que es una publicación reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE disperso con atención híbrida: 40 capas (30 de atención lineal Gated DeltaNet + 10 de Qwen Sparse Attention, patrón de 3 lineales por 1 dispersa) |
| Parametros totales | 35B (34,5B medibles en pesos de bit-width; 32,2B en expertos enrutados) + 20B de embedding n-gram |
| Parametros activos | 3B por token (8 de 256 expertos enrutados + 1 experto compartido por capa) |
| Longitud de contexto | 1 000 000 tokens (1M) |
| Tipos de cuantizacion | 8 builds: IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50). Tipos escalares usados: Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0. Embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 (archivo aparte) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla n-gram separada en `ngram/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención en sus 40 capas: 30 capas usan Gated DeltaNet (atención lineal) y 10 usan Qwen Sparse Attention, dispuestas en un patrón repetido de tres capas lineales seguidas de una capa dispersa. Cada capa contiene 256 expertos enrutados, de los cuales 8 se activan por token, más un experto compartido. Los expertos enrutados concentran 32,2B de los 34,5B pesos sobre los que se mide el bit-width, por lo que acaparan también el presupuesto de tamaño. El modelo incluye además una tabla de embeddings n-gram de 20B parámetros que llama.cpp lee desde SSD y mantiene fuera de la VRAM, y un embedding de tokens que permanece en BF16 en todas las builds.

Sobre el modelo base se aplican dos técnicas post-entrenamiento desarrolladas en DASLab (ISTA). GSQ (Gumbel-Softmax Quantization, arXiv:2604.18556) es una cuantización escalar post-entrenamiento que aprende conjuntamente las asignaciones de rejilla por coordenada y las escalas por grupo mediante una relajación de Gumbel-Softmax, cerrando buena parte de la brecha entre cuantización escalar y vectorial a 2-3 bits y manteniendo compatibilidad con formatos escalares como GGUF. RCO (Riemannian Constrained Optimization, arXiv:2605.00649) asigna uno de K tipos de cuantización a cada uno de N tensores bajo un presupuesto de tamaño total, reformulando la restricción de presupuesto como una variedad riemanniana suave en el espacio de logits que permite optimizar directamente sobre la pérdida de tarea imponiendo el presupuesto exacto sin hiperparámetros específicos. La búsqueda asigna el tipo de cuantización por capa (GGUF no puede expresarlo por experto), de forma separada para las proyecciones gate y up y para la proyección down. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si se usaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multietapa en un MoE de 35B con 3B activos por token.
- Razonamiento matemático y de competición (AIME25, GPQA-Diamond en los benchmarks del repositorio).
- Generación y edición de código (LiveCodeBench v6, Terminal-Bench 2.1, DeepSWE 1.1).
- Procesamiento image-text-to-text según el pipeline declarado en el repositorio.
- Ventana de contexto de 1M tokens para tareas de contexto largo.
- Ejecución en llama.cpp mediante GGUF, con soporte de la frontera n-gram de Qwen4 y el motor Strata para cargas de alta concurrencia con builds escalares.
- Capacidades multilingües: no disponible (idiomas no especificados en la model card).
- Tool calling, function calling, modo thinking, visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente de código en local:** usar los builds Q3_K (3,50 bpw) o Q4_K_S (4,50 bpw) con llama.cpp para autocompletado y revisión de código en un portátil o estación de trabajo con GPU consumer, aprovechando que el modelo está evaluado en LiveCodeBench v6 y Terminal-Bench 2.1.
- **Agente de terminal y automatización de CI/CD:** desplegar en builds escalares junto con el motor Strata para cargas concurrentes; el modelo está evaluado en Terminal-Bench 2.1, tarea orientada a interacción con entornos de línea de comandos.
- **Análisis de documentos largos:** explotar la ventana de 1M tokens para resumir o extraer información de repositorios, contratos o logs extensos sin trocear el contexto.
- **Razonamiento matemático en entornos con memoria limitada:** los builds IQ2_S (2,75 bpw) e IQ3_XXS (3,25 bpw) permiten ejecutar un MoE de 35B en hardware que no aguantaría las cuantizaciones mayores; los benchmarks del repositorio cubren AIME25 y GPQA-Diamond para validar la degradación.
- **Servicio de inferencia de alta concurrencia:** combinando un build escalar (Q3_K o Q3_K_XL) con el motor Strata, el repositorio recomienda esta configuración para cargas con muchas peticiones simultáneas, ya que los tipos escalares tienen mejor rendimiento en llama.cpp que los IQ.
- **Despliegue en memoria unificada o GPU de 24 GB:** el embedding de tokens permanece en memoria de sistema y la tabla n-gram se lee desde SSD, por lo que no consumen VRAM; con Q3_K (3,50 bpw) el modelo cabe en tarjetas de 24 GB (véase la sección de requisitos).

## Benchmarks y rendimiento

El repositorio incluye gráficos comparativos del modelo base frente a los builds GSQ-RCO en AIME25, GPQA-Diamond, LiveCodeBench v6, Terminal-Bench 2.1 y DeepSWE 1.1, desglosados para builds IQ y escalares. Los valores numéricos concretos no están disponibles en la información proporcionada (solo se referencia la imagen de los gráficos). El autor indica que sus benchmarks no muestran diferencias significativas entre Q3_K, Q3_K_XL y Q4_K_S, y recomienda Q3_K por equilibrio entre velocidad y calidad.

| Benchmark | Resultado disponible |
|---|---|
| AIME25 | no disponible (solo gráfico) |
| GPQA-Diamond | no disponible (solo gráfico) |
| LiveCodeBench v6 | no disponible (solo gráfico) |
| Terminal-Bench 2.1 | no disponible (solo gráfico) |
| DeepSWE 1.1 | no disponible (solo gráfico) |

## Requisitos de hardware

- **VRAM estimada:** el repositorio tiene 14,8 GB en total, pero reparte ese tamaño entre las ocho builds y los archivos n-gram; el tamaño de un modelo individual no consta de forma explícita. Con los bpw declarados y 34,5B pesos, el peso en disco de una build ronda aproximadamente 12 GB (2,75 bpw) hasta 19 GB (4,50 bpw), sin contar la tabla n-gram. El embedding de tokens (BF16) y la tabla n-gram se mantienen fuera de la VRAM en llama.cpp.
- **GPU recomendadas:** no especificadas en la información disponible. Por tamaño, las builds Q3_K y Q4_K_S se sitúan en el rango de GPUs de 24 GB (RTX 4090, RTX 3090, L4, A6000); las builds IQ2_S e IQ3_XXS apuntan a escenarios con menos memoria.
- **Cabe en GPU consumer:** previsiblemente sí, en tarjetas de 24 GB con los builds Q3_K en adelante; con IQ2_S podría caber en configuraciones de 16 GB, aunque el repositorio no lo confirma.
- **Opciones de despliegue:** llama.cpp (compatibilidad con la frontera Qwen4 de n-gram y el archivo `ngram/` separado), builds escalares con el motor Strata para alta concurrencia. vLLM, Ollama y TGI no se mencionan en la información disponible.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO (este) | 35B totales / 3B activos + 20B n-gram | 1M | Apache 2.0 | MoE híbrido, 8 builds GGUF de 2,75 a 4,50 bpw |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos + 20B n-gram | 1M | Apache 2.0 | Modelo sin cuantizar; precisiones originales BF16 |
| Otras cuantizaciones GGUF de Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1M | heredada (Apache 2.0) | No disponibles en la información proporcionada |

Los modelos comparables de la misma categoría (otros MoE de ~35B con atención híbrida o lineal) no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de precisión mixta a 2-3 bits introduce degradación de calidad frente al base; el autor recomienda Q3_K y advierte de que las builds IQ son la opción para memoria ajustada, pero no recomienda usar IQ en cargas de alta concurrencia.
- GGUF no permite asignar un tipo de cuantización distinto por experto, solo por capa, por lo que la búsqueda de RCO tiene esa granularidad máxima en este formato.
- Los builds IQ requieren soporte de tipos IQ en llama.cpp; las builds escalares usan solo tipos escalares (Q2_0, Q2_K, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0) y son las recomendadas para alta concurrencia junto con Strata.
- La tabla n-gram debe colocarse manualmente como `Qwen4-35B-A3B-GSQ-RCO-<ID>-00002-of-00002.gguf` junto al modelo; sin ella el modelo no funciona como espera llama.cpp.
- La tabla n-gram se lee desde SSD en llama.cpp, por lo que se necesita almacenamiento rápido y espacio adicional al del modelo.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia Apache 2.0: no se indican restricciones adicionales de uso comercial en la información proporcionada; en el repositorio no menciona restricciones más allá de licencia: apache-2.0.
- Repositorio con 0 descargas y 0 likes: conviene validar la calidad en el propio entorno de trabajo antes de llevarlo a producción.
- Los resultados numéricos de benchmarks no están publicados en la información disponible, solo las gráficas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/smalinin/Qwen4-35B-A3B-GSQ-RCO-mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper GSQ (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper RCO (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
- Código GSQ: https://github.com/IST-DASLab/GSQ
- Código RCO: https://github.com/IST-DASLab/RCO
- DASLab (ISTA): https://github.com/IST-DASLab
