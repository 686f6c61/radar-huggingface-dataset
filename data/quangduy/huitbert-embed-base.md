# QuangDuy/huitbert-embed-base

## Resumen

HuitBERT-embed-base es un modelo de embeddings de frases en vietnamita desarrollado por el usuario QuangDuy y publicado en Hugging Face. Está diseñado para tareas de similitud semántica y recuperación de información (retrieval), y se distribuye como modelo de sentence-transformers con pesos en formato safetensors. Su arquitectura se basa en ModernBERT, según las etiquetas del repositorio, y parte del modelo QuangDuy/bert-base-stage2-hf.

El modelo incorpora embeddings de tipo Matryoshka, lo que permite truncar las dimensiones del vector de salida para ajustar el coste de almacenamiento y búsqueda en sistemas de recuperación. Cuenta con aproximadamente 135 millones de parámetros y está orientado exclusivamente al idioma vietnamita. Su relevancia radica en que ofrece una alternativa especializada para pipelines de búsqueda semántica y reranking en vietnamita, aunque su adopción todavía es muy limitada (189 descargas y 0 likes en el momento de la consulta) y el acceso está restringido mediante gated access.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según etiquetas del Hub) |
| Parametros totales | 134.956.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatibilidad con cuantización no documentada) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible (soporta truncamiento Matryoshka) |
| Modelo base | QuangDuy/bert-base-stage2-hf |
| Tamano del repositorio | 1.1 GB |
| Acceso | restringido (gated), requiere aceptar condiciones en Hugging Face |

## Arquitectura y entrenamiento

El modelo se presenta como un encoder basado en ModernBERT, una arquitectura de transformer optimizada para eficiencia en secuencias largas mediante atención con rotación posicional y capas de atención local/global alternadas. Sin embargo, la información disponible no detalla la configuración exacta de capas, cabezas de atención ni la longitud máxima de secuencia soportada.

En cuanto al entrenamiento, las etiquetas del repositorio indican el uso de varios datasets propios del autor: QuangDuy/unsupervised_data, QuangDuy/multitask_data_v2, QuangDuy/supervised_data-hn-rerank-denoise, QuangDuy/supervised_data-hn-percpos y QuangDuy/supervised_data-hn-rankwindow. Estos nombres sugieren un pipeline en dos fases: preentrenamiento no supervisado seguido de ajuste fino multitarea y supervisado con datos de pares positivos/negativos para reranking. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada de los datasets ni si se emplearon técnicas como DPO o RLHF. La característica técnica destacable es el soporte de embeddings Matryoshka, que permite reducir la dimensionalidad del vector sin reentrenar.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica (pipeline sentence-similarity).
- Recuperación de información (retrieval) y reranking de candidatos, según las etiquetas del modelo.
- Embeddings Matryoshka: permite truncar la dimensión del vector de salida para equilibrar precisión y coste.
- Procesamiento exclusivo en vietnamita; no se documenta soporte multilingüe.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo de razonamiento (etiquetas think) ni capacidades de visión o audio.
- Compatible con text-embeddings-inference y endpoints compatibles, según las etiquetas del Hub.

## Casos de uso

- Búsqueda semántica en vietnamita: indexar un corpus de documentos vietnamitas y recuperar los pasajes más relevantes para una consulta mediante similitud coseno entre embeddings.
- Reranking en pipelines RAG: usar el modelo como reranker de segunda etapa sobre los candidatos devueltos por un retriever inicial, aprovechando los datasets de entrenamiento orientados a pares positivos/negativos.
- Deduplicación y agrupación de documentos: calcular embeddings de artículos o registros y agrupar por similitud para detectar contenido duplicado o casi duplicado.
- Sistemas de recomendación basados en contenido: representar ítems y preferencias del usuario como vectores para recuperar elementos similares en catálogos en vietnamita.
- Clasificación zero-shot por similitud: comparar el embedding de un texto con descripciones de categorías para asignar etiquetas sin entrenamiento adicional.
- Búsqueda en bases de conocimiento internas: desplegar el modelo con text-embeddings-inference para servir embeddings en un servicio de búsqueda empresarial en vietnamita.
- Filtrado de candidatos en motores de búsqueda: integrar el modelo en la fase de recuperación densa de un motor híbrido (BM25 + embeddings) para consultas en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 135 millones de parámetros en fp32, aproximadamente 540 MB de pesos; en fp16/bf16, unos 270 MB; en int8, unos 135 MB. A esto hay que sumar el overhead de activaciones y del tokenizador, por lo que se recomienda al menos 1-2 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en fp16; para alto throughput en producción, se recomiendan GPUs como A100, H100 o L4.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida para lotes pequeños.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference (etiqueta del Hub), y potencialmente ONNX o cuantización mediante herramientas estándar, aunque no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| QuangDuy/huitbert-embed-base | 134,9 M | no disponible | vietnamita | no disponible | restringido (gated) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia general de la categoría, existirían otros modelos de embeddings multilingües o específicos para vietnamita, pero no se incluyen datos verificables en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta ningún análisis de sesgos.
- Riesgo de alucinación: al ser un modelo de embeddings y no generativo, el riesgo de alucinación se limita a recuperaciones erróneas por similitud mal calibrada.
- Limitaciones de contexto o idioma: el modelo solo soporta vietnamita; no se documenta la longitud máxima de secuencia, lo que impide conocer su comportamiento en documentos largos.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido. Además, el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: la adopción es muy baja (189 descargas, 0 likes), no hay benchmarks publicados y la documentación técnica es escasa; se recomienda evaluar el modelo en el dominio objetivo antes de desplegarlo.
- La dimensión de embedding y la configuración exacta de ModernBERT no están documentadas, lo que dificulta planificar el almacenamiento vectorial.

## Enlaces

- Hugging Face: https://huggingface.co/QuangDuy/huitbert-embed-base
- Modelo base: https://huggingface.co/QuangDuy/bert-base-stage2-hf
- Dataset no supervisado: https://huggingface.co/datasets/QuangDuy/unsupervised_data
- Dataset multitarea: https://huggingface.co/datasets/QuangDuy/multitask_data_v2
- Dataset supervisado (rerank denoise): https://huggingface.co/datasets/QuangDuy/supervised_data-hn-rerank-denoise
- Dataset supervisado (percpos): https://huggingface.co/datasets/QuangDuy/supervised_data-hn-percpos
- Dataset supervisado (rankwindow): https://huggingface.co/datasets/QuangDuy/supervised_data-hn-rankwindow
