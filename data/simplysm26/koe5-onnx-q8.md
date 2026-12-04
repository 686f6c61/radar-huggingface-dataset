# simplysm26/KoE5-onnx-q8

## Resumen

KoE5 ONNX q8 es una exportación a formato ONNX del modelo de embeddings `nlpai-lab/KoE5`, con cuantización dinámica de pesos a 8 bits (uint8, canal por canal). El modelo original lo desarrolla el NLP&AI Lab de la Universidad de Corea (Korea University) y deriva de `intfloat/multilingual-e5-large`, del que hereda la arquitectura transformer encoder y la dimensionalidad de salida de 1024. Este repositorio lo publica el usuario `simplysm26` como artefacto listo para inferencia con ONNX Runtime, sin necesidad de PyTorch.

El propósito es ofrecer una versión ligera y portable del modelo de embeddings para tareas de recuperación y similitud semántica en coreano e inglés. El repositorio ocupa 0,6 GB y contiene un único archivo `koe5-q8.onnx` (opset 17) junto con el tokenizador original y el script de exportación reproducible `export-koe5.py`.

Es relevante para equipos que despliegan búsqueda semántica o RAG en entornos con recursos limitados o sin stack de PyTorch: la cuantización reduce el peso del modelo y ONNX Runtime permite ejecución en CPU con dependencias mínimas. La fidelidad respecto al original es alta: según la model card, la similitud coseno mínima entre vectores generados por esta versión y por el modelo original con sentence-transformers fue de 0,9738 sobre 32 textos de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivada de intfloat/multilingual-e5-large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Dinámica uint8 canal por canal (pesos); activaciones en el grafo ONNX |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 17); entrada `input_ids` y `attention_mask` int64; salida `last_hidden_state` de 1024 dimensiones |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia E5, concretamente una adaptación al coreano de `intfloat/multilingual-e5-large` realizada por el NLP&AI Lab de Korea University. La arquitectura sigue el esquema estándar de embeddings de frases: se procesa el texto y se obtiene un vector de 1024 dimensiones mediante pooling de los estados ocultos, con normalización posterior. El repositorio no documenta el proceso de entrenamiento del modelo original (número de tokens, composición del corpus, uso de RLHF o DPO); esa información corresponde a la model card de `nlpai-lab/KoE5`, no incluida en la información disponible.

La innovación de este artefacto es puramente de despliegue: exportación con `optimum` 1.27.0 a ONNX fp32 y cuantización con `onnxruntime` 1.22.1 mediante `quantize_dynamic` a uint8. El script fija las versiones de Python y librerías en la cabecera PEP 723, y la model card verifica que la regeneración produce un archivo con el mismo sha256 (`ed16662e...`), lo que garantiza reproducibilidad. El uso correcto replica el del original: prefijo `query: ` para consultas y `passage: ` para documentos, con promedio de tokens y normalización del vector resultante.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Búsqueda semántica bilingüe coreano-inglés.
- Recuperación densa (dense retrieval) para pipelines RAG.
- Clustering y deduplicación de textos por similitud vectorial.
- Clasificación de textos mediante embeddings como features de entrada.
- Extracción de características (pipeline `feature-extraction`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Búsqueda semántica en coreano: indexar un corpus de documentos con prefijo `passage: ` y consultar con `query: `; el modelo está ajustado específicamente para coreano y cabe en CPU con ONNX Runtime.
- RAG sobre documentación interna: generar embeddings de fragmentos de hasta 512 tokens y recuperar los más relevantes para alimentar un LLM generativo, reduciendo coste frente a un modelo mayor.
- Deduplicación de registros: calcular similitud coseno entre embeddings de entradas de una base de datos para detectar duplicados o near-duplicates en coreano e inglés.
- Clasificación y clustering de tickets de soporte: agrupar consultas de usuarios por temática usando los vectores de 1024 dimensiones como entrada a un clasificador ligero.
- Despliegue en entornos sin PyTorch: servir el modelo con ONNX Runtime en un microservicio con dependencias mínimas, útil en contenedores pequeños o dispositivos edge.
- Filtrado previo en motores de búsqueda híbridos: combinar la recuperación densa de este modelo con BM25 para mejorar el recall en corpus bilingües coreano-inglés.
- Evaluación de similitud entre pares de frases: comparar preguntas y respuestas o pares de traducción con la similitud coseno de sus embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de calidad reportado es la similitud coseno mínima de 0,9738 entre los vectores de esta versión cuantizada y los del modelo original, medida sobre 32 textos.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 0,6 GB; la inferencia en CPU es viable y no requiere GPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente; no se requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna (RTX 3060, RTX 4090, etc.), aunque el caso natural es CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con integración posible en servidores HTTP propios; no se documenta soporte para vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KoE5 ONNX q8 (este) | no disponible | 512 tokens | ko, en | MIT | ONNX uint8 |
| nlpai-lab/KoE5 (original) | no disponible | 512 tokens | ko, en | MIT | safetensors |
| intfloat/multilingual-e5-large | no disponible | 512 tokens | multilingüe | MIT | safetensors |

La comparación con alternativas como `BAAI/bge-m3` o `jina-embeddings-v3` no está disponible en la información proporcionada. La diferencia principal frente al KoE5 original es el formato y la cuantización: menor tamaño y portabilidad ONNX a cambio de una pérdida mínima de fidelidad (similitud coseno de 0,9738).

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto ni responde preguntas por sí mismo.
- Ventana de contexto limitada a 512 tokens; textos más largos deben fragmentarse.
- Solo cubre coreano e inglés; el rendimiento en otros idiomas no está garantizado.
- La cuantización introduce una pequeña degradación: la similitud coseno frente al original fue de 0,9738 como mínimo, no de 1,0.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo original; no se documentan análisis de sesgo en la información disponible.
- Licencia MIT, que permite uso comercial, pero el archivo `LICENSE` incluido proviene del repositorio `nlpai-lab/KURE`; conviene verificar la cadena de licencias del modelo base antes de un despliegue en producción.
- Repositorio con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria ni mantenimiento demostrado.
- No se documentan requisitos de normalización distintos de los del original (prefijos `query: `/`passage: ` y normalización del vector); omitirlos degrada la calidad de la recuperación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simplysm26/KoE5-onnx-q8
- Modelo base: https://huggingface.co/nlpai-lab/KoE5
- Modelo del que deriva el base: https://huggingface.co/intfloat/multilingual-e5-large
- Repositorio del que procede el archivo LICENSE: https://github.com/nlpai-lab/KURE
