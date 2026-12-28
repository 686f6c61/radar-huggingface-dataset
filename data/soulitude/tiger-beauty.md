# Soulitude/TIGER-Beauty

## Resumen

TIGER-Beauty es una implementación no oficial en PyTorch del modelo TIGER (*Recommender Systems with Generative Retrieval*, arXiv:2305.05065) aplicado al conjunto de datos Amazon Beauty. Lo publica el usuario Soulitude y reproduce el pipeline completo de recomendación secuencial generativa: desde las reseñas y metadatos de producto hasta la generación de recomendaciones ordenadas, prediciendo el siguiente ítem mediante la generación token a token de su Semantic ID (identificador semántico en cuatro partes).

El modelo combina dos componentes: un RQ-VAE que cuantiza los embeddings de los ítems en Semantic IDs discretos y un modelo T5 que aprende a generar esos IDs a partir del historial del usuario. El repositorio contiene los pesos entrenados (`recommender.pt`, 58,2 MB; `rqvae.pt`, 4,6 MB) y el mapeo de ASIN a Semantic ID (`semantic_ids.json`), con un total aproximado de 0,1 GB.

Su relevancia es metodológica: demuestra cómo sustituir el ranking clásico por búsqueda generativa en un caso real de recomendación secuencial. Los resultados están por debajo del TIGER original (Recall@10 de 0,0547 frente a 0,0648), por lo que debe considerarse una referencia reproducible y un punto de partida para experimentación, no un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) para generación de Semantic IDs, con RQ-VAE para cuantización de ítems |
| Parametros totales | No disponible en la información proporcionada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no se documentan formatos GGUF ni cuantizaciones de peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`recommender.pt`, `rqvae.pt`) más `semantic_ids.json` |

## Arquitectura y entrenamiento

El modelo sigue el esquema de recuperación generativa de TIGER. Un RQ-VAE cuantiza residualmente los embeddings de los productos en Semantic IDs de cuatro partes, que actúan como un "vocabulario" jerárquico de ítems. Sobre esos IDs se entrena un T5 que, dado el historial de interacciones del usuario, genera secuencialmente los tokens del Semantic ID del siguiente producto candidato. La inferencia produce una lista ordenada mediante decodificación restringida a los IDs válidos.

El entrenamiento se realiza sobre el dataset Amazon Beauty con una división de test de un ítem retenido por usuario. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni el uso de técnicas de alineación como RLHF o DPO. El checkpoin `recommender.pt` incluye configuración T5, pesos, ajustes de entrenamiento, número de pasos y pérdida de validación, según la model card.

## Capacidades

- Recomendación secuencial: predice el siguiente ítem a partir del historial de interacciones del usuario.
- Recuperación generativa: genera Semantic IDs token a token en lugar de puntuar un catálogo con un ranking discriminativo.
- Representación discreta de ítems mediante RQ-VAE con IDs semánticos de cuatro partes.
- Ranking de candidatos: devuelve una lista ordenada de ASINs recomendados.
- Mapeo de ASIN a Semantic ID incluido en `semantic_ids.json`.
- No se documenta soporte de tool calling, agentes, visión, audio ni capacidades multilingües generales.

## Casos de uso

- Reproducción de investigación en recuperación generativa: el repositorio permite replicar el pipeline TIGER sobre Amazon Beauty y comparar resultados frente al TIGER original (Recall@10 de 0,0547 frente a 0,0648), útil para validar mejoras de Semantic IDs o de decodificación restringida.
- Recomendación de productos de belleza en e-commerce: dado el historial de compras o reseñas de un usuario, el modelo genera los Semantic IDs de los siguientes productos candidatos y devuelve un ranking de ASINs aplicable a una sección de "productos relacionados".
- Prototipado de motores de recomendación secuencial: sirve como referencia para equipos que quieran sustituir un sistema de ranking clásico por generación de IDs y medir el coste y la calidad en un dominio concreto.
- Generación de listas de reposición o recompra: el modelo aprende patrones de secuencia de compra en cuidado personal, por lo que puede sugerir productos consumibles recurrentes a partir de compras previas.
- Evaluación de cuantización de ítems: el componente RQ-VAE permite estudiar cómo distintos esquemas de Semantic IDs (longitud, jerarquía, tamaño de codebook) afectan a las métricas de recuperación.
- Base para ajuste fino en otros dominios: el pipeline es transferible a otros catálogos de Amazon o a datasets propios si se dispone de metadatos e interacciones, aunque aquí solo se publican pesos para Beauty.
- Benchmark interno de infraestructura de inferencia: por su tamaño moderado, permite medir latencia de decodificación restringida y throughput antes de escalar a catálogos mayores.

## Benchmarks y rendimiento

Conjunto de test de Amazon Beauty, un ítem retenido por usuario. Mayor es mejor.

| Modelo | Recall@5 | NDCG@5 | Recall@10 | NDCG@10 |
|---|---:|---:|---:|---:|
| TIGER (esta implementación) | 0,0332 | 0,0207 | 0,0547 | 0,0276 |
| TIGER (original) | 0,0454 | 0,0321 | 0,0648 | 0,0384 |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos suman aproximadamente 63 MB (58,2 MB de `recommender.pt` más 4,6 MB de `rqvae.pt`), por lo que la inferencia cabe holgadamente en GPUs de consumo con varios GB de VRAM.
- GPU recomendadas: no documentadas; por tamaño, cabe en cualquier GPU de consumo moderna (por ejemplo, RTX 3060 o superior) y, en caso necesario, en CPU con PyTorch.
- Despliegue: el repo es PyTorch puro; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. La librería indicada es `pytorch`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Enfoque | Dataset | Recall@10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TIGER-Beauty (esta implementación) | T5 + Semantic IDs (RQ-VAE) | Amazon Beauty | 0,0547 | Apache 2.0 | Pesos en Hugging Face |
| TIGER original | T5 + Semantic IDs | Amazon Beauty | 0,0648 | No disponible | No publicado como pesos en esta información |
| Otros modelos de recomendación secuencial (SASRec, etc.) | Transformer o embeddings secuenciales | Amazon Beauty | No disponible | No disponible | No disponible |

No se dispone de datos de comparación para otras alternativas en la información proporcionada, más allá del TIGER original.

## Limitaciones y advertencias

- Es una implementación no oficial: los resultados son inferiores a los del TIGER original en todas las métricas reportadas (por ejemplo, Recall@10 cae de 0,0648 a 0,0547).
- El modelo está entrenado únicamente sobre Amazon Beauty; su aplicación a otros catálogos requiere ajuste fino y nuevos Semantic IDs.
- Las métricas absolutas son bajas (Recall@10 por debajo del 6 %), lo que refleja la dificultad del benchmark, pero también limita su utilidad directa en producción sin post-procesado.
- No se documentan sesgos, riesgos de alucinación ni comportamientos multilingües; el modelo genera IDs de ítems, no texto libre, por lo que el riesgo de alucinación se manifiesta como recomendación de IDs inválidos, mitigable con decodificación restringida.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia y los términos de uso del dataset Amazon Beauty y de la implementación original de TIGER.
- No se especifican hiperparámetros de entrenamiento ni detalles reproducibles más allá de lo indicado en la model card; el repo tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.
- El modelo no es un modelo de lenguaje general: no debe evaluarse con métricas de generación de texto ni usarse para tareas fuera de la recomendación.

## Enlaces

- Hugging Face: https://huggingface.co/Soulitude/TIGER-Beauty
- Paper TIGER: https://arxiv.org/abs/2305.05065
- Repositorio del proyecto: https://github.com/Soulitude-ctrl/TIGER
- Model card original reference: no disponible
