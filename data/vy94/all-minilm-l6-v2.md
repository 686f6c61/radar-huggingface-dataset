# vy94/all-MiniLM-L6-v2

## Resumen

all-MiniLM-L6-v2 es un modelo de embeddings de frases desarrollado por el equipo de sentence-transformers de Hugging Face. Convierte oraciones y parrafos cortos en vectores densos de 384 dimensiones que capturan su significado semantico, lo que permite tareas de busqueda semantica, similitud entre frases y clustering. Su relevancia radica en su excelente relacion calidad/tamano: con solo 22,7 millones de parametros ofrece un rendimiento competitivo en benchmarks de recuperacion frente a modelos mucho mas grandes.

La arquitectura es un transformer BERT de 6 capas (MiniLM), derivado de `nreimers/MiniLM-L6-H384-uncased`, afinado con un objetivo de aprendizaje contrastivo sobre mas de 1000 millones de pares de frases. El resultado es un encoder ligero que se ejecuta en CPU con latencia baja, lo que lo convierte en una opcion muy extendida para produccion a gran escala.

Esta ficha corresponde a la copia publicada por el usuario `vy94` en Hugging Face, que reproduce el modelo original de `sentence-transformers/all-MiniLM-L6-v2`. Es un modelo de solo codificacion (no generativo), pensado exclusivamente para extraer representaciones vectoriales de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM-L6, 6 capas) |
| Parametros totales | 22.713.728 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por defecto); entrenamiento con secuencias de 128 tokens |
| Tipos de cuantizacion | no disponible de forma explicita; compatible con cuantizacion ONNX/OpenVINO y pesos en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch, tf, onnx, openvino, rust |

## Arquitectura y entrenamiento

El modelo parte del checkpoint preentrenado `nreimers/MiniLM-L6-H384-uncased`, un transformer BERT de 6 capas y 384 dimensiones ocultas con 22,7 millones de parametros. Sobre el se aplica un objetivo de aprendizaje contrastivo: dada una frase de un par, el modelo debe predecir cual de entre un conjunto de frases muestreadas aleatoriamente era su pareja real en el dataset. La similitud se calcula mediante coseno y la perdida es entropia cruzada sobre los pares verdaderos.

El afinamiento se realizo durante 100.000 pasos con un batch de 1024 (128 por nucleo de TPU v3-8), tasa de aprendizaje 2e-5 con calentamiento de 500 pasos, optimizador AdamW y longitud de secuencia limitada a 128 tokens. El corpus de entrenamiento concatena multiples datasets (SNLI, MultiNLI, MS MARCO, Natural Questions, Trivia QA, ELI5, WikiAnswers, PAQ, StackExchange, entre otros) con un total superior a 1000 millones de pares de frases, muestreados con probabilidades ponderadas segun `data_config.json`. El proyecto se desarrollo en el marco de la Community Week de Hugging Face con JAX/Flax.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en un espacio vectorial de 384 dimensiones.
- Similitud semantica entre frases mediante distancia coseno.
- Busqueda semantica y recuperacion de informacion (information retrieval).
- Clustering y agrupamiento de textos por similitud.
- Clasificacion de textos mediante embeddings como caracteristicas de entrada.
- Deduplicacion y deteccion de parafrasis.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso (no es un modelo generativo).
- Capacidades multilingues: no disponibles; solo ingles.
- Capacidad especial: pooling por media con mascara de atencion y normalizacion L2 opcional.

## Casos de uso

- Busqueda semantica en bases de conocimiento: indexar documentos como vectores de 384 dimensiones y recuperar los mas cercanos a una consulta; su bajo coste permite indexar millones de documentos en CPU.
- Sistemas de preguntas y respuestas (RAG): usar el modelo como encoder de recuperacion en pipelines de generacion aumentada por recuperacion, donde la latencia del encoder debe ser minima.
- Deduplicacion de registros: detectar entradas duplicadas o casi duplicadas en catalogos, foros o bases de datos mediante umbrales de similitud coseno.
- Clustering de tickets de soporte: agrupar incidencias por tematica sin etiquetas previas para priorizar y enrutar automaticamente.
- Moderacion y filtrado de contenido: comparar mensajes entrantes con una lista de patrones problematicos y marcar similitudes altas.
- Recomendacion de contenido: calcular similitud entre articulos, productos o publicaciones para sugerir elementos relacionados.
- Clasificacion ligera en produccion: alimentar un clasificador lineal con los embeddings para tareas de analisis de sentimiento o topicos con muy bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 90 MB; en FP16: aproximadamente 45 MB; en INT8: aproximadamente 25 MB.
- GPU recomendadas: cualquier GPU moderna; funciona tambien en CPU. Para lotes grandes, A100 o H100 no son necesarias, basta con una T4 o incluso CPU.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3060 o superiores, y en Raspberry Pi para inferencia en CPU con ONNX.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers, ONNX Runtime, OpenVINO, TensorFlow, Rust, Text Embeddings Inference (TEI) y endpoints compatibles.
- Latencia y throughput: no disponibles de forma oficial; por su tamano, la codificacion de una frase corta en CPU suele estar en el orden de milisegundos, pero no se aportan cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| all-MiniLM-L6-v2 | 22,7 M | 384 | 256 tokens | apache-2.0 | en |
| all-MiniLM-L12-v2 | ~33 M | 384 | 256 tokens | apache-2.0 | en |
| all-mpnet-base-v2 | ~109 M | 768 | 384 tokens | apache-2.0 | en |
| paraphrase-MiniLM-L6-v2 | 22,7 M | 384 | 256 tokens | apache-2.0 | en |

El modelo destaca por ser el mas ligero de la familia MiniLM, con un equilibrio favorable entre velocidad y calidad de embeddings. all-mpnet-base-v2 ofrece mayor calidad de representacion a costa de un tamano y latencia considerablemente mayores. No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- El contexto se trunca a 256 tokens por defecto, por lo que textos largos pierden informacion.
- No es un modelo generativo: no produce texto, solo embeddings.
- Riesgo de sesgos heredados de los datasets de entrenamiento (Reddit, StackExchange, SNLI, etc.), que pueden reflejar sesgos sociales o de dominio.
- No apto para tareas que requieran razonamiento simbolico o conocimiento factual actualizado.
- La licencia apache-2.0 permite uso comercial, pero el autor de esta copia (`vy94`) no es el desarrollador original; se recomienda usar el repositorio oficial de sentence-transformers para produccion.
- Esta copia no tiene descargas ni likes y fue creada en 2026, por lo que su procedencia y mantenimiento no estan verificados.
- No se han publicado evaluaciones de robustez ni de calibracion en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vy94/all-MiniLM-L6-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Documentacion de sentence-transformers: https://www.SBERT.net
- Hilo del proyecto en Hugging Face: https://discuss.huggingface.co/t/train-the-best-sentence-embedding-model-ever-with-1b-training-pairs/7354
- Community Week JAX/Flax: https://discuss.huggingface.co/t/open-to-the-community-community-week-using-jax-flax-for-nlp-cv/7104
- Paper MiniLM: https://arxiv.org/abs/2002.10957
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
