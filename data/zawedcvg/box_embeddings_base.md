# Zawedcvg/box_embeddings_base

## Resumen

`Zawedcvg/box_embeddings_base` es un modelo de embeddings de frases (sentence embeddings) derivado de `microsoft/mpnet-base` y entrenado con la librería `sentence-transformers`. Lo publica el usuario Zawedcvg en Hugging Face y su tarea principal es la similitud semántica y la extracción de características vectoriales a partir de texto. Frente a los modelos de embeddings convencionales, que representan cada frase como un único vector, este modelo se orienta a una representación por cajas (box embeddings), un espacio donde cada texto se modela como una región en lugar de un punto, lo que permite capturar relaciones de contención o solapamiento entre significados.

El modelo cuenta con 109.486.464 parámetros (aproximadamente 109,5 M), un tamaño de repositorio de 0,5 GB y pesos en formato safetensors. Se entrenó sobre un conjunto de 172.205 ejemplos con la función de pérdida `CachedMultipleNegativesRankingLoss` y declara soporte para inglés y chino. Su relevancia ahora es acotada: se trata de un modelo pequeño, con pocas descargas (25) y un único «like», pero útil como referencia para investigar representaciones box-based en tareas de recuperación y similitud semántica.

La model card no incluye información sobre licencia, longitud de contexto ni datos de entrenamiento más allá del tamaño del dataset y la pérdida empleada, por lo que varios apartados de esta ficha quedan marcados como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en MPNet (`microsoft/mpnet-base`), con representación de salida en cajas (box embeddings) |
| Parámetros totales | 109.486.464 |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se declaran cuantizaciones GGUF u otras) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mpnet-base`, un transformer preentrenado con la técnica MPNet (masked and permuted language modeling), que combina los objetivos de modelado de lenguaje enmascarado y permutado. Sobre esa base, el autor ha realizado un ajuste fino con la librería `sentence-transformers` para producir embeddings de frases orientados a similitud semántica. La particularidad del modelo es el uso de representaciones box-based: las métricas declaradas en el model-index (Pearson Box Intersection, Spearman Box Intersection y Box Entailment Accuracy) indican que la salida no es un vector puntual, sino una caja que se compara mediante intersección y relaciones de contención.

El entrenamiento se realizó sobre 172.205 ejemplos con la pérdida `CachedMultipleNegativesRankingLoss`, una variante de contrastive learning que utiliza múltiples negativos por muestra y cacheo de representaciones para reducir el coste de memoria. El dataset asociado en los metadatos es `BAAI/Infinity-Instruct`. No se especifica el número total de tokens, la composición detallada del dataset ni si hubo fases de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Representación en formato de cajas (box embeddings), con métricas de intersección y de contención (entailment) entre textos.
- Extracción de características (`feature-extraction`) y uso como backbone para tareas de sentence similarity.
- Soporte multilingüe limitado a inglés y chino según los metadatos.
- Compatible con `text-embeddings-inference` y con endpoints de Hugging Face (`endpoints_compatible`).
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (thinking).

## Casos de uso

- Búsqueda semántica y recuperación de documentos: el modelo genera embeddings de frases que pueden almacenarse en un índice vectorial y compararse por similitud para localizar pasajes relevantes en inglés o chino. Es adecuado por su tamaño reducido y su ligereza en despliegue.
- Detección de paráfrasis y duplicados: las métricas de box intersection permiten medir solapamiento entre frases, útil para deduplicar contenidos en pipelines de limpieza de datos.
- Clasificación de relaciones de contenido (entailment) entre pares de frases: la métrica `box_entailment_accuracy` indica que el modelo puede evaluar si una frase queda contenida en otra, aplicable a verificación de premisas y conclusiones.
- Clustering de temas: al agrupar embeddings por cajas se pueden agrupar documentos o consultas de usuario por similitud semántica en aplicaciones de análisis de feedback.
- Filtrado y enrutamiento en chatbots: usar los embeddings para decidir si una consulta entrante se parece a una pregunta frecuente ya resuelta, reduciendo el tráfico hacia modelos generativos más costosos.
- Sistemas de recomendación basados en contenido: comparar descripciones de productos o artículos mediante similitud semántica para sugerir elementos relacionados, aprovechando el soporte en inglés y chino.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en el model-index. No están verificados (`verified: false`) y evalúan la tarea con métricas propias de la representación box-based.

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Semantic Similarity | sts dev | Pearson Box Intersection | 0,6970 |
| Semantic Similarity | sts dev | Spearman Box Intersection | 0,6941 |
| Triplet | entailment val | Box Entailment Accuracy | 0,8914 |
| Triplet | entailment followbench | Box Entailment Accuracy | 0,7646 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~438 MB de parámetros): aproximadamente 0,5-1 GB, según el tamaño de lote y la longitud de las secuencias.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; modelos como A100, H100 o RTX 4090 quedan sobredimensionados para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1060 (6 GB), RTX 3050, RTX 2060 o superiores; incluso puede ejecutarse en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, endpoints de Hugging Face; no se declaran conversiones a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No hay datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia estructural, todos los modelos de la tabla comparten la categoría de embeddings de frases de tamaño pequeño (decenas de millones de parámetros) y orientación a similitud semántica; los datos de licencia y contexto no están disponibles para este modelo.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zawedcvg/box_embeddings_base | 109,5 M | No disponible | Pearson box intersection 0,697 (sts dev, no verificado) | No disponible | Hugging Face, 25 descargas |
| `sentence-transformers/all-mpnet-base-v2` | ~109 M | 384 tokens (estándar de la familia MPNet) | No disponible en esta ficha | MIT (estándar del proyecto) | Hugging Face, ampliamente usado |
| `microsoft/mpnet-base` (modelo base) | ~109 M | 512 tokens | No disponible en esta ficha | MIT | Hugging Face |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni las obligaciones de atribución; conviene consultar con el autor antes de usarlo en producción.
- Los resultados del model-index están marcados como no verificados y utilizan métricas específicas de box embeddings, difíciles de comparar con el resto de la literatura.
- Cobertura lingüística limitada a inglés y chino; no hay garantía de comportamiento en castellano u otros idiomas.
- La longitud máxima de contexto no está documentada; hay que validar experimentalmente los truncamientos en el pipeline.
- El dataset está asociado a `BAAI/Infinity-Instruct`, pero no se detalla su composición ni si puede introducir sesgos en las representaciones.
- Es un modelo con muy poca tracción (25 descargas), por lo que el mantenimiento y soporte comunitario son limitados.
- Al tratarse de embeddings, el riesgo de alucinación se traduce en falsos positivos de similitud en contextos muy distintos; conviene calibrar umbrales por caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zawedcvg/box_embeddings_base
- Modelo base: https://huggingface.co/microsoft/mpnet-base
- Dataset asociado: https://huggingface.co/datasets/BAAI/Infinity-Instruct
- Papel MPNet (referencia de arquitectura, arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Papel de sentence-transformers / sentence embeddings (referencia, arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Biblioteca sentence-transformers: https://www.sbert.net/
