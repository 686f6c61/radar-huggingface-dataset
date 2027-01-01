# Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-6bit

## Resumen

`Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-6bit` es una cuantización de 6 bits en formato MLX del modelo de embeddings `NeuML/pubmedbert-base-embeddings-matryoshka`, orientada a búsqueda semántica en Apple Silicon (Macs con chip Apple). Se distribuye como un repositorio de 0,1 GB (89 MB de pesos) y se carga mediante la librería `mlx-embeddings`, lo que permite ejecutar inferencia local sin GPU dedicada.

El modelo hereda la arquitectura BERT de tipo encoder del modelo base y está especializado en el dominio biomédico y científico en inglés. La cuantización reduce el tamaño de 438 MB (versión original en precisión completa) a 89 MB, con una pérdida mínima de calidad según las mediciones del autor de la conversión (nDCG@10 de 73,8 en XQuAD en frente a 74,4 del original, y 76,6 en SciFact, idéntico al original).

Es relevante ahora porque el ecosistema MLX permite ejecutar modelos de embeddings en hardware de Apple con memoria unificada, y las cuantizaciones de 6 y 8 bits ofrecen un compromiso entre huella de memoria y fidelidad semántica para aplicaciones de recuperación de información en dispositivos locales. Se trata de una conversión de la comunidad, no afiliada a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) heredada del modelo base |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no procede (no es MoE) |
| Longitud de contexto | 512 tokens (truncación indicada en la model card) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 6 bits, mediante la librería MLX, del checkpoint `NeuML/pubmedbert-base-embeddings-matryoshka`, que a su vez es un BERT base adaptado a embeddings de oraciones en el dominio biomédico. La model card de esta versión no documenta detalles de entrenamiento: no hay número de tokens, composición del dataset ni indicación de RLHF o DPO. Toda la información de entrenamiento, limitaciones y citación remite a la model card del modelo original.

La innovación técnica de esta versión concreta es la cuantización 6-bit en MLX, que reduce el tamaño del repositorio a 89 MB (frente a 438 MB del original y 116 MB de la variante de 8 bits). El autor reporta una similitud coseno media de 0,9947 entre los embeddings de esta versión y los del original, y una de 0,9992 para la versión de 8 bits. El modelo emplea mean pooling sobre los tokens y normalización L2 de los vectores resultantes, tal como muestra el código de uso de la model card.

## Capacidades

- Generación de embeddings de oraciones para búsqueda semántica y similitud de texto en inglés.
- Recuperación de información en el dominio biomédico y científico (el modelo base está adaptado a PubMed).
- Soporte de truncación a 512 tokens y pooling de tipo mean pooling.
- Similitud coseno mediante normalización L2 de los embeddings.
- Ejecución local en Apple Silicon mediante MLX y `mlx-embeddings`.
- Capacidad multilingüe: no disponible; solo se ha medido inglés.
- Tool calling, agentes, visión, audio y modo de razonamiento: no disponibles (el modelo es un encoder de embeddings, no un modelo generativo).

## Casos de uso

- Búsqueda semántica de literatura biomédica en local: indexar resúmenes de PubMed y recuperar documentos relevantes mediante similitud coseno, aprovechando la especialización del modelo base en el dominio médico y la ejecución sin GPU en un Mac.
- Sistema de preguntas y respuestas sobre documentación clínica (RAG): generar embeddings de fragmentos de guías o papers y recuperar los pasajes más cercanos a la consulta antes de pasarlos a un modelo generativo.
- Clasificación de textos por similitud a prototipos: asignar categorías a informes o artículos comparando el embedding del texto con embeddings de referencia de cada categoría.
- Deduplicación y agrupación de documentos: detectar artículos o registros casi idénticos mediante umbrales de similitud coseno entre embeddings.
- Búsqueda de evidencia en aplicaciones de escritorio para macOS: integrar el modelo en una app local de revisión sistemática que funcione sin conexión y con un consumo de memoria reducido (89 MB de pesos).
- Motor de recomendación de contenidos similares: calcular vecinos más cercanos entre artículos o notas para sugerir lecturas relacionadas, con latencia baja gracias al tamaño reducido del checkpoint.

## Benchmarks y rendimiento

La model card proporciona mediciones de recuperación (nDCG@10) del autor de la conversión sobre dos conjuntos en inglés:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 438 MB | 74.4 | 76.6 | – |
| 8-bit MLX | 116 MB | 73.9 | 76.5 | 0.9992 |
| 6-bit MLX (este) | 89 MB | 73.8 | 76.6 | 0.9947 |

Notas del autor: XQuAD en consta de 600 consultas sobre 240 documentos; SciFact, de 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Al usar corpus muestreados, las puntuaciones son superiores a las del corpus completo y no son comparables con las tablas de ranking públicas. Los textos se truncaron a 512 tokens y solo se midió inglés.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB y la model card indica 89 MB de pesos.
- GPU recomendadas: Apple Silicon (Macs con chip Apple), entorno objetivo de MLX.
- Cabe en GPU de consumo: sí; el modelo está pensado para memoria unificada de Apple Silicon. No se indica compatibilidad con CUDA.
- Opciones de despliegue: MLX con `mlx-embeddings` (instalación mediante `pip install mlx-embeddings`). Otras opciones (vLLM, llama.cpp, Ollama, TGI) no están indicadas para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | XQuAD en nDCG@10 | SciFact nDCG@10 | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| Original (NeuML) | 438 MB | 512 tokens | 74.4 | 76.6 | Apache 2.0 | Transformers |
| 8-bit MLX (Tiendat88) | 116 MB | 512 tokens | 73.9 | 76.5 | Apache 2.0 | MLX (Apple) |
| 6-bit MLX (este) | 89 MB | 512 tokens | 73.8 | 76.6 | Apache 2.0 | MLX (Apple) |

No se dispone en la informacion proporcionada de comparativas con otros modelos de embeddings biomédicos de terceros.

## Limitaciones y advertencias

- Es una conversión de la comunidad y no está afiliada a los autores originales del modelo.
- La cuantización a 6 bits introduce una pérdida de fidelidad frente al original (coseno 0,9947), con una caída pequeña de nDCG@10 en XQuAD en (73,8 frente a 74,4).
- Solo se ha medido el rendimiento en inglés; no hay datos de otros idiomas.
- Los textos se truncan a 512 tokens; documentos más largos requieren fragmentación previa.
- Las puntuaciones de SciFact se obtuvieron sobre un corpus muestreado y no son comparables con tablas de ranking públicas.
- No hay información sobre sesgos ni riesgos de alucinación específicos de esta versión; debe consultarse la model card del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe revisar las limitaciones y detalles de entrenamiento del modelo base.
- Depende de Apple Silicon y de `mlx-embeddings`; no es directamente desplegable en pilas CUDA sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-6bit
- Modelo base original: https://huggingface.co/NeuML/pubmedbert-base-embeddings-matryoshka
- Variante 8-bit: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
