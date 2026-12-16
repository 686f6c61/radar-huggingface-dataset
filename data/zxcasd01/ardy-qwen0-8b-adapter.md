# zxcAsD01/ARDY-Qwen0.8b-Adapter

## Resumen

ARDY-Qwen0.8b-Adapter es un adaptador de alineacion semantica publicado por el usuario zxcAsD01 que convierte las representaciones internas del modelo Qwen/Qwen3.5-0.8B (variante Chat/Instruct) en vectores de embedding de 4096 dimensiones compatibles con el espacio vectorial de Llama-3-8B LLM2Vec. No es un modelo generativo autonomo, sino un modulo de proyeccion que se monta sobre la columna vertebral del LLM base y transforma sus estados ocultos en representaciones densas para tareas de recuperacion y similitud semantica.

El adaptador extrae los estados ocultos de 8 capas internas del modelo base (cada una de 1024 dimensiones), los concatena en una secuencia de 8192 dimensiones y los procesa mediante una red de atencion bidireccional RoPE de 6 capas con 12 cabezas, seguida de un mecanismo de lectura por atencion cruzada con 4 consultas y una conexion residual lineal que produce el vector final de 4096 dimensiones. El repositorio contiene unicamente los pesos en safetensors (275,96 M de parametros, aproximadamente 526 MB en bfloat16), el config.json y la licencia Apache 2.0.

La relevancia de este adaptador radica en que permite reutilizar el espacio de embeddings de Llama-3-8B LLM2Vec con un modelo base mucho mas pequeno (Qwen3.5-0.8B), lo que reduce drasticamente los requisitos de computo para generar representaciones semanticas de alta dimensionalidad. Sin embargo, el proyecto presenta senales de madurez limitada: cero descargas, cero likes y una fecha de creacion futura (diciembre de 2026), lo que sugiere que se trata de un trabajo experimental o no verificado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre transformer Qwen3.5-0.8B: concatenacion de 8 capas ocultas (8192D) + 6 capas de atencion bidireccional RoPE + lectura por atencion cruzada multi-query |
| Parametros totales | 275,96 M (solo el adaptador; no incluye el modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El adaptador opera en dos etapas sobre las representaciones del modelo base. Primero, extrae los estados ocultos de las capas 4, 8, 12, 16, 18, 20, 22 y 24 (indices 1-based) de Qwen3.5-0.8B, aplica una RMSNorm sin parametros a cada uno y los concatena en una secuencia de 8192 dimensiones. Segundo, esta secuencia pasa por una red de alineacion compuesta por una proyeccion lineal de 8192 a 1536 dimensiones, seis bloques de atencion bidireccional con RoPE, QK-Norm y FFN con activacion SwiGLU, un mecanismo de pooling con compuerta y una capa de lectura por atencion cruzada con 4 consultas aprendidas que se fusiona mediante una proyeccion lineal y se combina con una conexion residual directa para producir el vector final de 4096 dimensiones.

El entrenamiento se realiza con la plantilla de chat de Qwen (`<|im_start|>user\n{text}<|im_end|>\n`) y una mascara de span que cubre unicamente los tokens del texto de entrada, de modo que la atencion bidireccional solo considera la region relevante. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La innovacion principal es la alineacion directa con el espacio de Llama-3-8B LLM2Vec, lo que permite intercambiar embeddings entre ambos modelos sin reentrenamiento.

## Capacidades

- Generacion de embeddings de texto de 4096 dimensiones compatibles con el espacio vectorial de Llama-3-8B LLM2Vec.
- Procesamiento de texto mediante la plantilla de chat de Qwen3.5-0.8B (solo variante Chat/Instruct, no Base).
- Extraccion de caracteristicas de 8 capas internas del modelo base con normalizacion RMSNorm sin parametros.
- Atencion bidireccional con RoPE y QK-Norm para capturar dependencias contextuales en ambas direcciones.
- Lectura por atencion cruzada multi-query con 4 consultas para agregar informacion de la secuencia en un vector unico.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento por si mismo; depende del modelo base para estas funciones.
- Capacidades multilingues: no disponibles en la documentacion.

## Casos de uso

- Busqueda semantica y recuperacion de informacion: el adaptador genera embeddings de 4096 dimensiones que pueden indexarse en bases vectoriales (FAISS, Milvus, Qdrant) para recuperar documentos similares a una consulta, aprovechando la compatibilidad con Llama-3-8B LLM2Vec para reutilizar indices existentes.
- Clasificacion de textos por similitud: calcular la similitud coseno entre el embedding de un texto y prototipos de clase precalculados permite clasificar documentos sin entrenar un clasificador especifico, con la ventaja de usar un modelo base de solo 0.8B parametros.
- Deduplicacion y agrupamiento de documentos: generar embeddings de grandes volumenes de texto y aplicar clustering (k-means, HDBSCAN) para detectar duplicados o agrupar documentos tematicamente, con un coste computacional menor que usar Llama-3-8B directamente.
- Sistemas de recomendacion basados en contenido: representar items (articulos, productos, noticias) como vectores de 4096 dimensiones y recomendar items similares al historial del usuario mediante busqueda por vecino mas cercano.
- Evaluacion de calidad de respuestas en pipelines de IA: comparar el embedding de una respuesta generada con el de una referencia para medir similitud semantica en tareas de evaluacion automatica, como alternativa a metricas basadas en solapamiento lexico.
- Filtrado de contenido y moderacion: proyectar textos en el espacio de embeddings y comparar con vectores de referencia de contenido permitido o prohibido para detectar desviaciones semanticas en flujos de moderacion a gran escala.
- Alineacion entre modelos: usar el adaptador para proyectar representaciones de Qwen3.5-0.8B al espacio de Llama-3-8B LLM2Vec y comparar o transferir conocimiento entre ambos modelos sin reentrenar los codificadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa aproximadamente 526 MB en bfloat16 (275,96 M de parametros). Sumado al modelo base Qwen3.5-0.8B (tamano de pesos no disponible en la informacion proporcionada), se estima que la inferencia completa requiere entre 2 y 4 GB de VRAM en funcion de la precision y la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el adaptador y el modelo base en bfloat16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones validas.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 4 GB o mas de VRAM (el adaptador solo ocupa 526 MB; el modelo base de 0.8B es ligero).
- Opciones de despliegue: el adaptador se carga con safetensors y PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El codigo de ejemplo de la model card usa transformers, torch y safetensors directamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ARDY-Qwen0.8b-Adapter | 275,96 M (adaptador) + Qwen3.5-0.8B | No disponible | 4096 | Apache 2.0 | Hugging Face (0 descargas) |
| Llama-3-8B LLM2Vec | 8B (modelo completo) | No disponible | 4096 | Llama 3 Community License | Hugging Face (ampliamente usado) |
| Qwen3.5-0.8B (base) | 0.8B | No disponible | No aplica (generativo) | Apache 2.0 | Hugging Face |
| Adaptadores LLM2Vec para modelos pequenos | Variable | Variable | Variable | Variable | Depende del autor |

La comparativa se limita a los modelos mencionados en la informacion disponible. El adaptador ofrece la ventaja de generar embeddings de 4096 dimensiones con un modelo base de 0.8B, frente a los 8B de Llama-3-8B LLM2Vec, lo que reduce el coste de inferencia aproximadamente un orden de magnitud. La desventaja principal es la ausencia de benchmarks publicados y la falta de adopcion comunitaria (0 descargas, 0 likes), lo que impide verificar su calidad frente a alternativas establecidas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar las representaciones de Qwen3.5-0.8B, el adaptador puede reflejar los sesgos del modelo base.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los vectores generados pueden no capturar correctamente relaciones semanticas si el adaptador no ha sido entrenado con datos suficientes.
- Limitaciones de contexto o idioma: la longitud de contexto depende del modelo base Qwen3.5-0.8B y no se documenta; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y la fecha de creacion es diciembre de 2026, lo que sugiere un trabajo experimental sin validacion comunitaria. No se incluyen scripts de inferencia en el repositorio (solo pesos y configuracion), por lo que el usuario debe implementar el codigo de carga y ejecucion a partir del ejemplo de la model card. El adaptador solo funciona con la variante Chat/Instruct de Qwen3.5-0.8B, no con la variante Base.
- La compatibilidad con Llama-3-8B LLM2Vec se declara en la model card, pero no se aportan pruebas empiricas de que los embeddings sean intercambiables en tareas reales.

## Enlaces

- Hugging Face: https://huggingface.co/zxcAsD01/ARDY-Qwen0.8b-Adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio LLM2Vec (referencia del espacio de embeddings): no disponible en la informacion proporcionada
- Paper o blog del adaptador: no disponible en la informacion proporcionada
