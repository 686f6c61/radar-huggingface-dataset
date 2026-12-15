# SeniorGrandMaster/bge-m3-turkish-legal

## Resumen

BGE-M3 Turkish Legal es un modelo de embeddings de frases especializado en recuperación densa de legislación turca a nivel de artículo. Lo desarrolla Selim Keskin (publicado en el Hub bajo la cuenta SeniorGrandMaster) y se obtiene mediante fine-tuning del modelo multilingüe BAAI/bge-m3. Su propósito es resolver un problema concreto: dada una consulta jurídica en turco, recuperar el artículo de ley correcto dentro de un corpus de 90.721 artículos, una tarea donde el modelo base falla a menudo al confundir artículos "cercanos pero incorrectos".

El modelo mantiene la arquitectura XLM-RoBERTa de 24 capas y 1.024 dimensiones ocultas del base, con 567,7 millones de parámetros, salida de 1.024 dimensiones, pooling CLS con normalización L2 y una longitud máxima de 8.192 tokens, lo que permite indexar artículos largos y textos multiscción sin truncar. Según la model card, mejora al base en R@1 en +10,1 puntos (0,294 → 0,395) y supera en +8,1 puntos al modelo jurídico turco competidor Whis29, colocando el artículo correcto en rango mediano 1.

Es relevante ahora porque la recuperación jurídica de precisión es la pieza crítica de cualquier sistema RAG legal: un fallo en la recuperación invalida el razonamiento posterior del LLM generador. El modelo se publica con licencia MIT, la misma del base, y es compatible con text-embeddings-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (24 capas, 1.024 dimensiones ocultas, 16 cabezas de atención) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (modelo de embeddings; admite cuantización estándar de sentence-transformers, pero no se documenta) |
| Idiomas soportados | turco (tr), especializado en turco jurídico |
| Licencia | MIT |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder multilingüe basado en XLM-RoBERTa con 24 capas, dimensión oculta de 1.024 y 16 cabezas de atención. La salida es un vector de 1.024 dimensiones obtenido con pooling CLS seguido de normalización L2, de modo que la similitud entre consulta y documento se calcula como producto escalar (coseno). La longitud máxima de entrada es de 8.192 tokens, lo que cubre artículos de ley extensos y textos con múltiples secciones.

El fine-tuning se realizó sobre legislación turca para recuperación a nivel de artículo. La evaluación se llevó a cabo con el protocolo FREEZE-400: un conjunto de 400 consultas retenidas frente a un pool de 90.721 artículos, con partición a nivel de ley (ningún paso de preprocesamiento toca el corpus de test) y métricas Recall@k y Hit@k. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación densa.
- Recuperación a nivel de artículo sobre corpus de legislación turca (90.721 artículos en la evaluación).
- Manejo de artículos largos y textos multiscción de hasta 8.192 tokens.
- Distinción entre artículos "cercanos pero incorrectos", que el modelo base suele confundir.
- Búsqueda semántica de consultas jurídicas en turco.
- Integración como recuperador en pipelines RAG legales.
- Compatible con text-embeddings-inference y endpoints del Hub.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- Sistemas RAG jurídicos en turco: el modelo actúa como recuperador de primera etapa; dada una pregunta legal, devuelve los artículos candidatos que el LLM generador usará como contexto. Su R@1 de 0,395 y su Hit@200 de 0,915 lo hacen adecuado para alimentar un reranker posterior.
- Asistentes legales de atención al ciudadano: permite responder "qué artículo regula X" recuperando el precepto exacto del corpus de legislación, con el artículo correcto en rango mediano 1.
- Búsqueda semántica sobre bases de mevzuat (legislación turca): indexar el corpus completo y ofrecer búsqueda por significado en lugar de por palabras clave, útil en portales jurídicos y herramientas internas de despachos.
- Recuperación de candidatos en productos de asistencia legal: el modelo está pensado explícitamente como etapa de candidate retrieval, dejando la verificación y el razonamiento a un modelo generativo o a revisión humana.
- Indexación de artículos largos sin truncado: gracias a los 8.192 tokens de contexto, se pueden vectorizar artículos extensos y textos con múltiples secciones sin dividirlos, reduciendo pérdida de contexto en la recuperación.
- Clasificación y agrupación de consultas jurídicas: los embeddings permiten agrupar preguntas similares o enrutarlas a la sección legal correspondiente en un sistema de triaje.
- Evaluación comparativa de recuperadores jurídicos: sirve como referencia en benchmarks internos de RAG legal en turco frente al base bge-m3 o a Whis29.

## Benchmarks y rendimiento

Protocolo: FREEZE-400, 400 consultas retenidas, pool de 90.721 artículos, partición a nivel de ley. Solo se reportan métricas del conjunto gold.

Recall@k (mayor es mejor; Δ = frente al base):

| Modelo | R@1 | R@5 | R@10 | R@50 | Δ R@1 |
|---|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 0,3948 | 0,5805 | 0,6524 | 0,7679 | +10,1 |
| Whis29 (TR legal) | 0,3140 | 0,5403 | 0,6194 | 0,7568 | +2,0 |
| BAAI/bge-m3 (base) | 0,2936 | 0,5085 | 0,6006 | 0,7371 | — |

Hit@k (probabilidad de que el artículo correcto aparezca en el top k):

| Modelo | Hit@1 | Hit@5 | Hit@10 | Hit@50 |
|---|---|---|---|---|
| Selim Keskin-Türkçe Hukuk | 0,4725 | 0,6675 | 0,7350 | 0,8525 |
| Whis29 (TR legal) | 0,3925 | 0,6175 | 0,6975 | 0,8300 |
| BAAI/bge-m3 (base) | 0,3725 | 0,5850 | 0,6800 | 0,8100 |

Techo de recuperación:

| Métrica | Valor |
|---|---|
| Recall@100 / @200 | 0,8083 / 0,8418 |
| Hit@100 / @200 | 0,8850 / 0,9150 |
| Rango del artículo correcto — mediana / media / p90 | 1 / 11,97 / 31 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 567,7 millones de parámetros en fp32 (unos 2,3 GB de pesos); en fp16/bf16 ronda 1,1-1,2 GB y en int8 aproximadamente 0,6 GB. El tamaño del repo en el Hub es de 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100, L4, T4 o RTX 3090/4090 funcionan sin problemas. Para indexar corpus grandes conviene una GPU con mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 (12 GB), RTX 4070, RTX 4090 y similares; incluso en GPUs de 4-8 GB en fp16 o cuantizado.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference (etiqueta endpoints_compatible en el Hub), y servidores de embeddings estándar compatibles con TEI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | R@1 (FREEZE-400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BGE-M3 Turkish Legal | 567,7 M | 8.192 tokens | 0,3948 | MIT | Hugging Face |
| Whis29 (TR legal) | no disponible | no disponible | 0,3140 | no disponible | Hugging Face |
| BAAI/bge-m3 (base) | ~568 M | 8.192 tokens | 0,2936 | MIT | Hugging Face |

El modelo supera al base bge-m3 en +10,1 puntos de R@1 y a Whis29 en +8,1 puntos, manteniendo la misma arquitectura y longitud de contexto del base. Frente al base, la mejora se concentra en la distinción de artículos jurídicos turcos; en turco general el rendimiento es equivalente al del base, según la model card.

## Limitaciones y advertencias

- Entrenado sobre legislación (artículos de ley); no cubre jurisprudencia ni precedentes (Yargıtay, Danıştay).
- Optimizado para recuperación, no para tareas de similitud semántica textual (STS); no debe usarse como modelo de scoring STS.
- Ajustado a jerga jurídica turca; en turco general rinde igual que el base, sin mejora.
- Riesgo de recuperar artículos "cercanos pero incorrectos": aunque el modelo mejora la distinción, el R@1 de 0,395 implica que en más de la mitad de las consultas el artículo correcto no está en primera posición; conviene usar top-k amplio y reranking.
- No es un modelo generativo: no produce respuestas ni asesoramiento legal; cualquier salida debe pasar por revisión humana.
- Licencia MIT, sin restricciones conocidas para uso comercial, igual que el modelo base.
- Datos de entrenamiento (tokens, composición del dataset, método de alineación) no documentados en la model card.
- No se han publicado datos de sesgo ni de robustez fuera del dominio jurídico turco.

## Enlaces

- Hugging Face: https://huggingface.co/SeniorGrandMaster/bge-m3-turkish-legal
- Modelo base: https://huggingface.co/BAAI/bge-m3
- GitHub del autor: https://github.com/selimkeskin
- LinkedIn del autor: https://www.linkedin.com/in/selim-keskin-9821833a0/
