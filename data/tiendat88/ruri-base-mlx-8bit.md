# Tiendat88/ruri-base-mlx-8bit

## Resumen

ruri-base-mlx-8bit es una cuantización en 8 bits del modelo de embeddings cl-nagoya/ruri-base, convertida al formato MLX para su uso en Apple Silicon. Lo publica el usuario Tiendat88 como conversión comunitaria (no está afiliada a los autores originales) y está orientado a búsqueda semántica y similitud de frases en japonés mediante la librería mlx-embeddings.

El modelo parte de una arquitectura BERT (cl-nagoya/ruri-base), por lo que se trata de un encoder de frases y no de un modelo generativo: produce vectores de embedding a partir de los estados ocultos del encoder con mean pooling y normalización L2. La cuantización reduce el peso de los pesos de 222 MB (versión original) a 118 MB, manteniendo el tamaño de contexto operativo limitado a 512 tokens.

Su relevancia radica en el despliegue local en Mac con chip Apple, donde ofrece un modelo de embeddings en japonés de tamaño pequeño y con calidad prácticamente idéntica a la versión original en las pruebas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT encoder (base_model: cl-nagoya/ruri-base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación indicada en la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una variante de 6 bits |
| Idiomas soportados | japonés (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada a 8 bits de cl-nagoya/ruri-base, un encoder BERT base entrenado para tareas de sentence-similarity. No se trata de un modelo entrenado desde cero: hereda los pesos y el entrenamiento del modelo original, y la cuantización se ha aplicado con el formato MLX. La model card indica que el método de pooling es la media de tokens (mean pooling) con normalización L2 de los vectores resultantes.

No se dispone en la información proporcionada de detalles sobre el tamaño del dataset de entrenamiento, la composición de los datos, el número de tokens ni si hubo etapas de RLHF o DPO, ya que el modelo es un encoder de embeddings y esos datos están en la model card del original (cl-nagoya/ruri-base) y no en la de esta conversión.

## Capacidades

- Generación de embeddings de frases y documentos en japonés para tareas de similitud semántica.
- Búsqueda de texto por significado (semantic search) mediante la comparación de vectores con producto escalar o similitud coseno.
- Funcionamiento con mean pooling de tokens y normalización L2 integrada en el flujo de uso recomendado.
- Ejecución en Apple Silicon mediante la librería mlx-embeddings y tokenización con fugashi + unidic-lite para japonés.
- Procesamiento de textos truncados a 512 tokens.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio, al ser un encoder de embeddings.

## Casos de uso

- Búsqueda semántica en japonés sobre un corpus local en un Mac: se generan embeddings de consultas y documentos con mlx-embeddings y se recuperan los más similares por producto escalar o coseno; el modelo cabe en memoria sin GPU dedicada.
- Indexación de documentación técnica en japonés para un asistente de Q&A: se vectorizan todos los fragmentos (hasta 512 tokens) y se realiza recuperación por similitud antes de pasar el contexto a un modelo generativo.
- Sistemas de recomendación de contenido textual japonés: comparación de artículos o descripciones mediante similitud coseno entre sus embeddings.
- Detección de duplicados y agrupación temática (clustering) de tickets o correos en japonés en un entorno de escritorio.
- Motor de búsqueda interna para una aplicación macOS: integración nativa con MLX para no depender de un servicio en la nube.
- Filtrado de entradas de FAQ o documentación gubernamental japonesa: el modelo hereda el rendimiento del original en conjuntos como JaGovFaqs y JaQuAD, adecuado para recuperar respuestas ante preguntas de los usuarios.

## Benchmarks y rendimiento

La model card publica datos del autor de la conversión sobre dos conjuntos japoneses, medidos con nDCG@10 y textos truncados a 512 tokens (corpus de evaluación muestreados, por lo que no son comparables con los rankings públicos):

| Modelo | Tamaño | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Coseno con original |
|---|---|---|---|---|
| Original (ruri-base) | 222 MB | 72.1 | 90.8 | – |
| 8-bit (este modelo) | 118 MB | 72.1 | 90.8 | 1.0000 |
| 6-bit | 91 MB | 71.8 | 90.8 | 0.9993 |

Nota: JaQuAD se evalúa con 400 preguntas sobre 2 000 documentos muestreados de un total de 3 014; JaGovFaqs, con 400 preguntas sobre 2 000 documentos muestreados de 22 794. Solo se midió japonés. No se han publicado resultados de benchmarks en la información disponible para tareas distintas de las anteriores.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,1 GB (118 MB de pesos), por lo que la inferencia cabe en unos pocos cientos de MB de memoria, sumando activaciones y tokenizador.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y superiores) por tracto de MLX; no se indica compatibilidad con GPU NVIDIA en la información disponible.
- Cabe en consumer GPU: sí, en cualquier Mac con chip Apple Silicon y, por tamaño, en GPUs de gama baja; sin embargo, el formato MLX está orientado a una ejecución en Apple Silicon.
- Opciones de despliegue: mlx-embeddings sobre mlx con tokenización mediante transformers y fugashi/unidic-lite. No se mencionan otros backends (vLLM, llama.cpp, Ollama, TGI) para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | nDCG@10 (JaQuAD / JaGovFaqs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruri-base-mlx-8bit (este) | 118 MB | 512 tokens | 72.1 / 90.8 | apache-2.0 | MLX, Apple Silicon |
| cl-nagoya/ruri-base (original) | 222 MB | 512 tokens | 72.1 / 90.8 | apache-2.0 | Hugging Face, PyTorch/transformers |
| ruri-base-mlx-6bit | 91 MB | 512 tokens | 71.8 / 90.8 | apache-2.0 | MLX, Apple Silicon |

No se dispone en la información proporcionada de otros modelos comparables (por ejemplo, otros encoders BERT en japonés) con datos verificados.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está mantenida por los autores de cl-nagoya/ruri-base y cualquier problema de cuantización debe atribuirse al conversor.
- Solo se ha evaluado y declarado el japonés; el comportamiento en otros idiomas no está garantizado.
- La longitud de contexto está limitada a 512 tokens y los textos que la superen se truncan, lo que puede degradar la recuperación de información en fragmentos largos.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero sus vectores pueden producir falsos positivos en recuperación si el corpus es muy homogéneo o si las consultas son ambiguas.
- Los benchmarks publicados usan corpus muestreados (2 000 documentos), de modo que los valores de nDCG@10 no son directamente comparables con los de rankings sobre corpus completos.
- Licencia apache-2.0 heredada del modelo original; no hay restricciones adicionales conocidas para uso comercial, pero conviene consultar la model card del original para condiciones de cita.
- Al estar cuantizado a 8 bits, puede haber pequeñas diferencias numéricas respecto al original en casos límite, aunque la similitud de coseno publicada con la versión original es de 1.0000 en esta variante.
- La librería MLX y mlx-embeddings están orientadas a Apple Silicon; para otros entornos sería preferible usar el modelo original.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/ruri-base-mlx-8bit
- Modelo original: https://huggingface.co/cl-nagoya/ruri-base
- Variante 6 bits: https://huggingface.co/Tiendat88/ruri-base-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
