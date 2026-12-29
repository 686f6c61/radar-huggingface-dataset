# tuad88/Qwen4-35B-A3B

## Resumen

Qwen4-35B-A3B es un modelo multimodal de tipo causal language model con codificador de vision, publicado en el repositorio de Hugging Face `tuad88/Qwen4-35B-A3B` bajo licencia Apache 2.0. Segun la model card, pertenece a la serie abierta Qwen4 y emplea una arquitectura hibrida que combina atencion lineal (Gated DeltaNet) y atencion dispersa (Qwen Sparse Attention) con una capa de mezcla de expertos (MoE).

El modelo declara 35.000 millones de parametros totales con 3.000 millones activos, mas 20.000 millones adicionales en embeddings n-gram y 2.000 millones en un modulo MTP (Multi-Token Prediction). Su rasgo diferencial es una ventana de contexto nativa de 1.048.576 tokens, orientada a tareas agenticas de largo horizonte.

Es relevante porque representa una propuesta de inferencia eficiente para despliegues locales y autoalojados: el bajo numero de parametros activos reduce el coste por token, mientras que la atencion lineal y dispersa disminuye la huella de cache KV en secuencias largas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con codificador de vision |
| Parametros totales | 35B (mas 20B de embedding n-gram y 2B de MTP); metadatos del Hub: 56.823.261.843 |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles adicionales de configuracion declarados en la model card:

| Componente | Valor |
|---|---|
| Dimension oculta | 2048 |
| Token embedding | 248.320 (padded) |
| N-gram embedding | 10.000.000 (bigramas/trigramas en la capa 2) |
| Numero de capas | 40 |
| Disposicion | 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)) |
| Cabezas de atencion lineal | 32 para V, 16 para QK; dimension de cabeza 128 |
| Cabezas de atencion dispersa | 16 para Q, 2 para KV; dimension 256; RoPE de 64 |
| Indexador de atencion dispersa | MQA con 4 cabezas de consulta y 1 cabeza de clave compartida; dimension 128 |
| Presupuesto de atencion dispersa | 512 bloques o 2048 tokens |
| Expertos | 256 en total; 8 enrutados + 1 compartido activos; dimension intermedia 512 |
| Gated residual | 4 ramas, rango de cuello de botella 256 |
| Salida LM | 248.320 (padded) |
| MTP | 1 capa, entrenada con multiples pasos |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal hibrido con codificador de vision. El bloque se repite 40 veces segun el patron 10 × (3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE)): tres capas de atencion lineal seguidas de una capa de atencion dispersa, cada una acompanada de una capa MoE. La atencion lineal Gated DeltaNet usa 32 cabezas para V y 16 para QK con dimension 128. La atencion dispersa Qwen usa 16 cabezas de consulta y 2 de clave/valor con dimension 256, RoPE de dimension 64 y un indexador MQA de 4 cabezas de consulta y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens.

La capa MoE tiene 256 expertos, de los cuales se activan 8 enrutados mas 1 compartido, con dimension intermedia 512. Se anaden embeddings n-gram de 10 millones de entradas en la capa 2, que segun la model card mejoran la calidad sin coste adicional de computo ni de memoria del acelerador. El modulo MTP de una capa, entrenado con multiples pasos, se actualizo el 7 de diciembre de 2026 para mejorar la velocidad de generacion; los pesos principales no cambiaron.

La model card indica que el modelo paso por preentrenamiento y postentrenamiento, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon RLHF o DPO. Tampoco se especifican los datos del codificador de vision. Las innovaciones tecnicas destacadas son la combinacion de atencion lineal y dispersa, los embeddings n-gram y el modulo MTP para decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento en un modelo causal con ventana de 1.048.576 tokens.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con un codificador de vision integrado.
- Capacidades agenticas de largo horizonte: la model card menciona tareas sostenidas de entrega prolongada y flujos de trabajo de conocimiento profesional.
- Programacion orientada a entregables visuales y creativos: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Eficiencia de tokens: la model card afirma que las tareas requieren menos rondas de interaccion y un razonamiento mas conciso en todos los niveles de esfuerzo.
- Compatibilidad declarada con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible; la model card solo indica que la API gestionada de Qwen Cloud incorpora herramientas integradas oficiales.
- Idiomas soportados: no disponible.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar libros, expedientes o bases de codigo completas en una sola pasada gracias a su contexto nativo de 1.048.576 tokens, con una cache KV reducida por el uso de atencion lineal y dispersa.
- Agentes de automatizacion de flujos de trabajo: con 3B de parametros activos, es viable mantener sesiones agenticas multi-paso de larga duracion a un coste por token bajo, adecuado para tareas de conocimiento profesional citadas en la model card.
- Desarrollo frontend asistido por imagen: al aceptar entradas de imagen y texto, puede recibir capturas o mockups y generar codigo de interfaz, un escenario que la model card menciona de forma explicita.
- Modelado 3D y desarrollo de videojuegos: la model card cita estos dominios como areas de mejora en programacion con herramientas profesionales; el modelo puede asistir en la generacion y edicion de scripts para dichos entornos.
- Revision de codigo en pipelines de CI/CD: los 40 capas con MoE y contexto largo permiten analizar un repositorio completo y localizar problemas entre archivos; la integracion con vLLM o SGLang facilita el despliegue como servicio.
- Despliegue autoalojado en local: con 3B de parametros activos y licencia Apache 2.0, encaja en entornos con restricciones de privacidad donde no se puede usar una API externa.
- Lectura y sintesis de graficos: la model card cita ChartoGraphy como benchmark de evaluacion con `min_pixels` de 4096×32×32, lo que indica capacidad para interpretar graficos y figuras.

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de benchmarks (`score.png`) sin transcripcion numerica en el texto disponible. Los benchmarks citados son Terminal Bench 4.1, FrontierCode-AA 2.0, AA-Briefcase v1.1, AutomationBench-AA (puntuaciones de Artificial Analysis), APEX-Agents v1.1 (leaderboard de Mercor), Work360 (benchmark interno de Qwen) y ChartoGraphy.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Terminal Bench 4.1 | no disponible (solo en imagen) | Artificial Analysis |
| FrontierCode-AA 2.0 | no disponible (solo en imagen) | Artificial Analysis |
| AA-Briefcase v1.1 | no disponible (solo en imagen) | Artificial Analysis |
| AutomationBench-AA | no disponible (solo en imagen) | Artificial Analysis |
| APEX-Agents v1.1 | no disponible (solo en imagen) | Mercor |
| Work360 | no disponible (solo en imagen) | Benchmark interno de Qwen |
| ChartoGraphy | no disponible (solo en imagen) | Qwen, con min_pixels 4096×32×32 |

No se han publicado resultados numericos de MMLU, HumanEval, GSM8K ni de otros benchmarks en el texto de la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los 35B de parametros en BF16 ocuparian en torno a 70 GB, y los metadatos del Hub indican 56.823.261.843 parametros totales (unos 113 GB en BF16, coherente con el tamano del repositorio de 113,7 GB). El peso de los embeddings n-gram y del modulo MTP incrementa la huella respecto a un MoE de 35B convencional.
- Con cuantizacion de 8 bits la huella rondaria los 57 GB y en 4 bits unos 28 GB, siempre solo para los pesos; estas cifras son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. Los frameworks citados por la model card (vLLM, SGLang, TokenSpeed) apuntan a GPU de datacenter como A100, H100 o H200 para despliegue de produccion.
- Cabe en GPU de consumo: no disponible. En 4 bits podria aproximarse a tarjetas de 24 GB, pero los 3B activos no reducen la VRAM necesaria para cargar todos los pesos, de modo que no es una garantia.
- Opciones de despliegue: Transformers, vLLM, SGLang y TokenSpeed, segun la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. La actualizacion del modulo MTP del 7 de diciembre de 2026 busca mejorar la velocidad de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B | 35B (+20B n-gram, +2B MTP) | 3B | 1.048.576 | Texto e imagen | Apache 2.0 | Arquitectura hibrida lineal + dispersa |
| Qwen3.8-Flash-Next | no disponible | no disponible | no disponible | no disponible | no disponible | Mencionado en la model card como version previa de la familia Qwen |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo insigne de la serie Qwen4, ultra-disperso, segun la model card |
| Otros MoE de ~35B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion proporcionada |

No se dispone de datos de parametros, contexto, rendimiento ni licencia de las alternativas fuera de lo que cita la propia model card, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion publicada.
- Riesgo de alucinacion: el modelo se presenta como un asistente de trabajo con tareas agenticas largas; en ausencia de datos de evaluacion de fidelidad, debe supervisarse su salida en produccion.
- Idiomas: no se informa de los idiomas soportados, por lo que la cobertura multilingue es desconocida.
- La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens ni si se aplicaron tecnicas de alineacion como RLHF o DPO.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay clausulas conocidas que lo restrinjan.
- El repositorio tiene 0 descargas y 0 likes y fue creado el mismo dia de la actualizacion, por lo que no hay evidencia de uso en la comunidad.
- El autor del repositorio (`tuad88`) no coincide con una cuenta organizacional de Qwen; conviene verificar la procedencia de los pesos antes de usarlos en produccion.
- El tamano del repositorio (113,7 GB) y el peso de los embeddings n-gram y del MTP elevan los requisitos de memoria por encima de lo que sugiere el conteo de 35B.
- Los resultados de benchmarks solo estan disponibles como imagen, sin cifras verificables en texto.
- La eficiencia de inferencia depende fuertemente de la version del framework; la model card recomienda usar las ultimas versiones de vLLM, SGLang o TokenSpeed.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuad88/Qwen4-35B-A3B
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Ficha del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- SGLang: https://www.sglang.io/
- Cookbook de SGLang para Qwen4-35B-A3B: https://docs.sglang.io/cookb (enlace truncado en la informacion disponible)
- Imagen de benchmarks: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Artificial Analysis: https://artificialanalysis.ai/
- Leaderboard APEX-Agents de Mercor: https://www.mercor.com/apex/apex-agents-leaderboard/
