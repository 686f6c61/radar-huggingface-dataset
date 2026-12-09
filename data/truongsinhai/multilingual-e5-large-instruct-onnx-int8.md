# TruongSinhAI/multilingual-e5-large-instruct-onnx-int8

## Resumen

multilingual-e5-large-instruct-onnx-int8 es una exportación a ONNX con cuantización dinámica int8 del modelo de embeddings intfloat/multilingual-e5-large-instruct, publicada por el usuario TruongSinhAI. No se trata de un modelo generativo nuevo, sino de una conversión de pesos orientada a inferencia en CPU: mantiene la arquitectura, el tokenizador y la salida de 1024 dimensiones del original, y solo cambia el formato y la precisión de los pesos. El resultado es un artefacto de unos 561 MB que puede ejecutarse con onnxruntime sin necesidad de GPU.

El modelo base es un encoder de la familia E5 (Embeddings from bidirectional Encoder representations), diseñado para producir representaciones vectoriales densas de frases y pasajes, con variante "instruct" que acepta prefijos de instrucción para tareas de recuperación. Su relevancia práctica está en el despliegue de búsqueda semántica y RAG en entornos con recursos limitados, donde una GPU no está disponible o no es rentable.

La ficha se centra en el artefacto ONNX int8 y en las características heredadas del modelo base, indicando explícitamente cuando un dato no está disponible en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia E5, base intfloat/multilingual-e5-large-instruct) |
| Parámetros totales | no disponible (el modelo base E5-large se sitúa habitualmente en torno a 560 M, dato no confirmado en la información proporcionada) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 dinámica (QInt8, pesos); el repositorio solo publica esta variante |
| Idiomas soportados | no disponible en la model card; el modelo base es multilingüe |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx_data`), tokenizador en `tokenizer.json` |

## Arquitectura y entrenamiento

El artefacto es una exportación ONNX del modelo intfloat/multilingual-e5-large-instruct, tomada del repositorio original en la revisión `274baa43b0e13e37fafa6428dbc7938e62e5c439`. La conversión se realizó con `onnxruntime.quantization.quantize_dynamic(..., weight_type=QuantType.QInt8)` usando onnxruntime 1.32.0 y onnx 1.23.2. No se ha reentrenado ni ajustado el modelo: la arquitectura, el tokenizador y la dimensionalidad de salida (1024) son idénticos a los del original.

El pooling debe aplicarse manualmente: media sobre la máscara de atención y posterior normalización L2. El autor reporta una comparación contra el modelo fp32 sobre 19 pasajes y 14 consultas, con similitud coseno media de 0.992 y mínima de 0.990, lo que indica una degradación muy baja por la cuantización. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de intfloat, que no se incluye en la información proporcionada.

## Capacidades

- Generación de embeddings de frases y pasajes con salida de 1024 dimensiones.
- Recuperación semántica densa (dense retrieval) con prefijos de instrucción propios de la variante instruct.
- Similitud semántica y clustering de textos mediante vectores normalizados L2.
- Multilingüismo heredado del modelo base (idiomas concretos no disponibles en la información proporcionada).
- Extracción de características (`feature-extraction`) como pipeline declarado.
- Inferencia en CPU exclusivamente, sin requerir GPU.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un encoder, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en producción sin GPU: el artefacto ONNX int8 se ejecuta con onnxruntime en CPU, lo que permite desplegar un índice vectorial sobre servidores sin acelerador dedicado, con un coste de memoria reducido frente al fp32.
- RAG (retrieval-augmented generation) en entornos edge: al ocupar unos 561 MB y no necesitar GPU, puede integrarse en servicios de recuperación de documentos en contenedores pequeños o dispositivos con RAM limitada.
- Deduplicación y clustering de documentos: los embeddings normalizados permiten agrupar pasajes similares en pipelines de limpieza de corpus, con la ventaja de que la cuantización int8 mantiene una similitud coseno media de 0.992 respecto al fp32.
- Moderación y clasificación semántica por similitud: comparar textos contra un conjunto de referencia etiquetado usando distancia coseno, sin necesidad de un modelo generativo.
- Búsqueda multilingüe en catálogos o bases de conocimiento: al heredar el carácter multilingüe del modelo base, permite consultas en un idioma y recuperación de pasajes en otro (idiomas concretos no confirmados en la información disponible).
- Indexación por lotes en CPU: la inferencia solo-CPU facilita trabajos batch de embedding de grandes corpus en clústeres sin GPUs, usando onnxruntime como runtime.
- Sistemas de recomendación basados en contenido: representar ítems y consultas de usuario en el mismo espacio vectorial de 1024 dimensiones para recuperar candidatos por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de evaluación es la comparación de fidelidad frente al modelo fp32 reportada por el autor:

| Métrica | Valor |
|---|---|
| Similitud coseno media (int8 vs fp32) | 0.992 |
| Similitud coseno mínima (int8 vs fp32) | 0.990 |
| Corpus de evaluación | 19 pasajes y 14 consultas |
| Tamaño del artefacto | ~561 MB |
| SHA256 | a895786896d54d425e47daae5c4ebcf84a8c12152322386b41002f25592b7f4d |

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para CPU y RAM.
- RAM estimada: en torno a 0.6-1 GB para cargar los pesos int8 y el runtime, según el entorno de ejecución.
- GPU: no necesaria. No se han publicado datos de rendimiento en GPU para esta exportación.
- GPU de consumo: irrelevante para este artefacto, ya que la cuantización dinámica int8 está orientada a CPU.
- Despliegue: onnxruntime (versión de referencia 1.32.0), con soporte de `tokenizer.json` del repositorio original. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TruongSinhAI/multilingual-e5-large-instruct-onnx-int8 | no disponible | no disponible | ONNX int8 | MIT | Hugging Face |
| intfloat/multilingual-e5-large-instruct | no disponible | no disponible | safetensors/PyTorch | MIT | Hugging Face |
| Otros exportes ONNX int8 de E5 | no disponible | no disponible | ONNX int8 | MIT (heredada) | no disponible |

La comparación cuantitativa de rendimiento frente a alternativas no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato (ONNX int8 frente a PyTorch) y el objetivo de despliegue (CPU frente a GPU), no la calidad semántica, que el autor sitúa en una similitud coseno media de 0.992.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto ni responde preguntas por sí mismo.
- La evaluación de fidelidad se basa en una muestra pequeña (19 pasajes, 14 consultas); no constituye una validación exhaustiva de la cuantización.
- El pooling (media sobre la máscara de atención y normalización L2) debe implementarse manualmente; un pooling incorrecto degrada la calidad de los embeddings.
- El repositorio no incluye información sobre idiomas soportados ni longitud de contexto; deben consultarse en la model card del modelo base.
- Riesgo de sesgos heredados del corpus de entrenamiento original, no documentados en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de recuperaciones irrelevantes si los umbrales de similitud no se calibran.
- Licencia MIT, que permite uso comercial con atribución; conviene conservar el aviso de copyright original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni mantenimiento activo.
- No se especifican versiones mínimas de onnxruntime distintas de la usada para la conversión (1.32.0).

## Enlaces

- Hugging Face: https://huggingface.co/TruongSinhAI/multilingual-e5-large-instruct-onnx-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large-instruct
- Repositorio original (revisión usada): https://huggingface.co/intfloat/multilingual-e5-large-instruct/tree/274baa43b0e13e37fafa6428dbc7938e62e5c439
