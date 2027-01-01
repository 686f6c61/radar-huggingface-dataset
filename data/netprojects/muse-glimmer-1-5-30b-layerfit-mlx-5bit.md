# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit

## Resumen

Muse Glimmer 1.5 30B LayerFit MLX 5bit es una compilación cuantizada a 5 bits del modelo multimodal Muse-Glimmer-1.5-30B de Meta, preparada por netprojects para ejecutarse en equipos Apple Silicon mediante la librería MLX. Es un modelo denso de 30B parámetros orientado a tareas de código y agentes, con una ventana de contexto de hasta 1M tokens, entrada de imagen y soporte de tool calling.

La aportación principal de esta compilación es la receta LayerFit v3, que busca el rango de redondeo óptimo por grupo de pesos en función de la importancia de cada entrada sobre texto de muestra y decide si conviene asignar más bits a determinadas capas. Según el autor, con el mismo tamaño reduce la KL de 0,057 a 0,042 frente a redondear cada peso por separado, manteniendo el 97,1% de coincidencia de siguiente token en las respuestas propias del modelo.

Es relevante ahora porque permite ejecutar localmente un modelo de 30B con visión y contexto de 1M tokens en un Mac de 36 GB o más (20,9 GB de descarga, 22,1 GB de memoria pico en las pruebas del autor), sin runtime personalizado, usando MLX y MLX-VLM estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con codificador de visión (family muse_glimmer / MLX-VLM); detalles de bloques no disponibles |
| Parametros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.000.000 tokens (límite del modelo base según el autor) |
| Tipos de cuantizacion | 5 bits por defecto en esta compilación (LayerFit v3); el codificador de visión usa los pesos 4-bit y 8-bit de Meta sin modificar; existen otras compilaciones de 2 a 8 bits y variantes TCQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); hay conversiones GGUF para llama.cpp en repositorio aparte |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros de Meta diseñado para código y flujos de agentes, con esfuerzo de razonamiento ajustable. Incluye un codificador de visión multimodal que, en esta compilación, se mantiene en los pesos de 4 bits y 8 bits del autor original. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO.

La innovación técnica de esta ficha es LayerFit v3, la receta de cuantización de netprojects: analiza la importancia de cada entrada sobre texto de muestra, busca el rango de redondeo de cada grupo de pesos y evalúa si asignar más bits a ciertas capas ayuda. En Muse Glimmer 1.5, la asignación uniforme resultó óptima en 3 y 4 bits, por lo que esta compilación aplica 5 bits de forma homogénea (recipe en `layerfit-recipe.json`). El resultado es un build MLX estándar, sin necesidad de código remoto.

## Capacidades

- Generación de texto de propósito general y conversación multi-turno ("conversational").
- Razonamiento con esfuerzo ajustable según la tarea.
- Codificación y trabajo de agente (el autor describe el modelo como pensado para coding y agentes).
- Entrada de imagen: pipeline image-text-to-text con codificador de visión activo.
- Tool calling / function calling: soportado, también en las variantes solo-texto en mlx-lm.
- Razonamiento multi-paso y uso como agente dentro de herramientas.
- Idiomas: no disponible.
- Compilaciones solo-texto disponibles para reducir memoria; mismas puntuaciones, sin visión.
- No se documentan capacidades de audio ni modos de razonamiento con etiquetas think en la información disponible.

## Casos de uso

- Asistentes de programación en local: un desarrollador en un Mac de 36 GB puede integrar el modelo desde MLX-VLM en su editor o CLI para autocompletado, refactorizaciones y explicación de código, sin enviar código a servicios externos; la cuantización de 5 bits conserva el 97,1% de coincidencia de siguiente token respecto al modelo de referencia.
- Flujos de agente con tool calling: el soporte de function calling permite construir agentes que invocan herramientas locales (shell, editores, APIs internas) y ejecutan tareas multi-paso en un bucle de razonamiento gestionado por la aplicación.
- Análisis de capturas de pantalla y diagramas: la entrada de imagen vía MLX-VLM facilita tareas como describir una captura de un error de compilación, extraer datos de una tabla en una foto o interpretar diagramas de arquitectura.
- Protección de datos en entornos regulados: al ejecutarse completamente en Apple Silicon con pesos Apache 2.0, un equipo legal o sanitario puede procesar documentos internos sin salida de datos a terceros; la ventana de 1M tokens del modelo base permite ingerir expedientes largos.
- Sumarización y búsqueda sobre documentos extensos: la longitud de contexto declarada de 1M tokens permite resumir manuales o expedientes completos, aunque en Macs de 36-64 GB conviene vigilar el coste de memoria del KV cache; las variantes de 3-6 bits sirven de palanca en función del equipo.
- Evaluación de cuantizaciones en investigación: el autor publica tablas de KL, coincidencia de siguiente token y GSM8K para compilaciones de 2 a 8 bits, lo que permite usar esta ficha como caso de estudio sobre cuantización con recetas guiadas por importancia en tareas de documento (el 5 bits logra KL 0,042 sobre documentos frente a 0,057 del redondeo naive).
- Generación matemática asistida: el autor reporta 193/200 en GSM8K (200 preguntas) para esta compilación, útil para prototipos locales de resolución de problemas matemáticos de nivel escolar sin comprometer algún dato más allá de los citados.

## Benchmarks y rendimiento

Datos del propio autor (netprojects) sobre esta compilación en 5 bits y su familia, comparados con el build de 8 bits como referencia:

| Compilacion | Tamano | Coincidencia de siguiente token (respuestas propias) | Coincidencia de siguiente token (documentos) | KL (respuestas propias) | KL (documentos) | GSM8K (200 preguntas) | Memoria pico en las pruebas |
|---|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,001 | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,004 | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit (esta compilacion) | 20,9 GB | 97,1% | 92,9% | 0,009 | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,037 | 0,086 | 193/200 | 18,8 GB |
| 3-bit LayerFit | 13,9 GB | 88,2% | 80,7% | 0,137 | 0,220 | 195/200 | 15,3 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,260 | 0,322 | 187/200 | 10,6 GB |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) del modelo base en la información disponible; solo existe la tabla de GSM8K publicada por el autor de la compilación.

## Requisitos de hardware

- VRAM / memoria unificada: el autor recomienda este build de 5 bits para Macs de 36 GB (20,9 GB de descarga y 22,1 GB de memoria pico en las pruebas citadas). Según su tabla de correspondencias: 16 GB usa el 2-bit TCQ texto (7,5 GB); 24 GB el 3-bit (13,9 GB); 32 GB el 4-bit (17,4 GB); 48 GB el 6-bit (24,3 GB); 64 GB o más el 8-bit (33,4 GB).
- GPU recomendadas: chips Apple Silicon (M-series) con memoria unificada suficiente; el modelo es MLX, no está orientado a GPU NVIDIA (para eso existe el repositorio GGUF).
- En consumer GPU tipo RTX: no disponible en esta compilación; se puede explorar la conversión GGUF publicada por separado.
- Opciones de despliegue: MLX y MLX-VLM (build estándar, sin `--trust-remote-code`); para las variantes TCQ sí se exige `--trust-remote-code`; variante solo-texto ejecutable con mlx-lm; llama.cpp/GGUF mediante `netprojects/Muse-Glimmer-1.5-30B-GGUF`.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

La información disponible no incluye resultados de modelos comparables externos; la comparativa se limita a las compilaciones de la misma familia publicadas por el autor.

| Modelo / compilacion | Parametros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base de Meta) | 30B densos | 1M (segun autor) | Apache 2.0 (segun este repo) | Modelo base en Hugging Face | No disponible en la informacion; sirve de referencia para los builds |
| Esta compilacion (5 bits LayerFit MLX) | 30B | 1M | Apache 2.0 | netprojects en Hugging Face | 193/200 GSM8K; KL doc 0,042 |
| 4 bits LayerFit MLX | 30B | 1M | Apache 2.0 | netprojects | 193/200 GSM8K; KL doc 0,086; 17,4 GB |
| 6 bits LayerFit MLX | 30B | 1M | Apache 2.0 | netprojects | 193/200 GSM8K; KL doc 0,021; 24,3 GB |
| GGUF (llama.cpp) | 30B | 1M | Apache 2.0 | netprojects/Muse-Glimmer-1.5-30B-GGUF | No disponible en la informacion |

Otras alternativas de 30B de código/agentes con cuantización para Apple Silicon: no disponible en la información proporcionada.

## Limitaciones y advertencias

- La información de idiomas es no disponible; no se garantiza el rendimiento en castellano ni en lenguas distintas de las del entrenamiento original.
- El tamaño de 30B no verificado en el recuento de parámetros del repo, la descarga real es de 20,9 GB; hay que dimensionar la memoria unificada por encima de la memoria pico declarada (22,1 GB) y añadir el coste del KV cache, que no se cuantifica en la información disponible.
- El autor no publica resultados de benchmarks del modelo base (MMLU, HumanEval); las cifras dadas (GSM8K, KL, coincidencia de siguiente token) son métricas de fidelidad de cuantización y de un benchmark concreto, por lo que hay que tomarlas con cautela para evaluar capacidad global.
- Riesgo de cuantización: aunque la coincidencia de siguiente token en documentos baja al 92,9% respecto al 8-bit, no se han publicado mediciones de calidad en contextos muy largos (1M tokens) tras cuantizar.
- La licencia Apache 2.0 figura en el repo de este build y el autor atribuye el modelo base a Meta, pero la información proporcionada no verifica la licencia original del modelo base de forma independiente; conviene comprobarla antes de uso comercial.
- LayerFit es una marca registrada de NetProjects; la receta es abierta (repositorio en GitHub), pero su validación independiente no está documentada aquí.
- Las variantes TCQ exigen `--trust-remote-code`, lo que implicа ejecutar código de terceros; esta compilación de 5 bits no lo requiere.
- No hay advertencias de sesgos documentadas en la información proporcionada; el razonamiento ajustable y el uso agéntico pueden producir errores en cadenas largas de acciones, por lo que conviene supervisar ejecuciones multi-paso.
- El contexto declarado de 1M tokens es una característica del modelo base según el autor; el comportamiento real y la degradación a esa longitud tras la cuantización no están documentados.

## Enlaces

- Repositorio Hugging Face de esta compilación: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de la receta LayerFit: https://github.com/internet-projects/layerfit
- Compilación 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Compilación 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Compilación 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Compilación 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Compilación 2-bit LayerFit TCQ solo-texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Índice de compilaciones del autor ("which build fits my Mac?"): https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
