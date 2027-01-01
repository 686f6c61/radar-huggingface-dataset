# Tiendat88/LaBSE-mlx-8bit

## Resumen
LaBSE-mlx-8bit es una conversión cuantizada a 8 bits del modelo de embeddings de frases sentence-transformers/LaBSE, publicada por el usuario Tiendat88 bajo el perfil mlx para su ejecución en Apple Silicon (Mac con chips Apple). Se trata de una compresión de 502 MB frente a los 1,88 GB del modelo original, orientada a búsqueda semántica y emparejamiento de frases en entorno local con la librería mlx-embeddings.

El modelo hereda la arquitectura BERT (bidireccional) del LaBSE original y su pipeline de sentence-similarity, con soporte para más de 100 idiomas. Resuelve el problema de comparar el significado de frases entre idiomas —por ejemplo, localizar pares de traducciones o consultas multilingües— sin necesidad de GPU dedicada en equipos Mac. Es relevante ahora por la popularización de inferencia local en Apple Silicon y por la reducción de tamaño (~73 %) con una equivalencia respecto al original documentada en cosine de 0,9999.

Advertencia del autor: LaBSE está pensado para frases cortas de significado equivalente entre idiomas y rinde mucho peor en búsqueda sobre documentos largos (la métrica Zalo Legal cae a ~55 frente a ~81 en XQuAD vi).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT bidireccional (sentence-transformers LaBSE) |
| Parámetros totales | no disponible (la model card no reporta el recuento; el repo ocupa 502 MB en 8-bit) |
| Parámetros activos | no procede (no es MoE) |
| Longitud de contexto | 512 tokens (corte en truncation max_length=512) |
| Tipos de cuantización | 8 bits (MLX); existe variante 6 bits en el mismo perfil |
| Idiomas soportados | Multilingüe, más de 100 idiomas según la lista de la model card (af, sq, am, ar, hy, eu, be, bn, bs, ca, cs, zh, da, nl, en, fi, fr, de, el, he, hi, hu, id, it, ja, ko, ms, pl, pt, ru, es, sv, th, tr, uk, vi, etc.) |
| Licencia | Apache-2.0 (herencia del modelo base) |
| Formato de pesos | safetensors (fuente MLX) |

## Arquitectura y entrenamiento
El modelo es una cuantización MLX a 8 bits del LaBSE original de Google/sentence-transformers, construido sobre una red BERT bidireccional entrenada para mapear frases de distintas lenguas al mismo espacio vectorial. La inferencia se realiza con la librería mlx-embeddings sobre Apple Silicon; la carga se compone del módulo del modelo y de una capa de proyección (`dense.safetensors`) heredada del original.

Un detalle crítico de implementación documentado en la model card: este modelo almacena embeddings mediante el token CLS (primer token) y NO mediante mean-pooling. Por eso el autor advierte de no usar `text_embeds` de la librería (que promedia) y aplicar manualmente: extracción del primer token del `last_hidden_state`, proyección lineal con la matriz `dense` (weight y bias), aplicación de tanh y normalización L2. Los detalles civilian de entrenamiento del original —composición del dataset, número de tokens, uso de objetivos contrastivos— deben consultarse en la model card de sentence-transformers/LaBSE.

No hay información sobre fine-tuning posterior al quantizado, RLHF o DPO: la conversión es una compresión de pesos del modelo original.

## Capacidades
- Generación de embeddings de frases (pipeline sentence-similarity) para similitud coseno y búsqueda semántica.
- Emparejamiento de frases con el mismo significado entre múltiples idiomas (más de 100 códigos incluidos en la model card).
- Recuperación de pares de traducción y detección de equivalencias semánticas cross-lingual.
- Cuantización 8-bit MLX que permite ejecución en Apple Silicon (Apple Silicon optimizada para Apple MLX).
- No soporta tool calling, function calling, agentes ni multi-step reasoning (no es un modelo generativo).
- No dispone de vision, audio ni modo de razonamiento extendido.
- Capacidad de contexto limitada a frases o fragmentos cortos (corte a 512 tokens).

## Casos de uso
- Búsqueda semántica local en Mac: indexar frases o párrafos cortos y recuperar los más próximos a una consulta mediante similitud coseno, aprovechando el bajo footprint (502 MB) y la inferencia MLX en Apple Silicon.
- Emparejamiento de traducciones: dado un conjunto de frases en varios idiomas, localizar los pares traducidos válidos por cercanía en el espacio de embeddings, que es el caso de uso nativo de LaBSE.
- Clasificación y deduplicación de frases: agrupar frases equivalentes o casi equivalentes en corpus multilingües (por ejemplo, títulos de artículos) y eliminar duplicados sin depender de un servidor externo.
- Moderación de contenido multilingüe: comparar mensajes de usuarios con un banco de frases nocivas para detectar coincidencias semánticas entre idiomas en un servicio on-device.
- Búsqueda de preguntas frecuentes: mapear la consulta del usuario a la FAQ más cercana en un chat de soporte, con la limitación de que conviene fragmentar las entradas en frases de < 512 tokens.
- Filtrado de corpus para entrenamiento: seleccionar pares de frases candidatas en pipelines de traducción automática antes de pasar a modelos más pesados.
- Prototipado en investigación: sustitución ligera del LaBSE original durante desarrollo en Mac cuando no se dispone de GPU NVIDIA, por la altísima equivalencia respecto al original (cosine 0,9999).

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD vi nDCG@10 ↑ | Zalo Legal nDCG@10 ↑ | Cosine con original ↑ |
|---|---|---|---|---|
| LaBSE original | 1,88 GB | 81,4 | 55,4 | – |
| LaBSE-mlx-8bit | 502 MB | 81,4 | 55,5 | 0,9999 |
| LaBSE-mlx-6bit | 384 MB | 81,7 | 55,3 | 0,9985 |

Notas de medición de la model card: XQuAD vi con 600 preguntas sobre 240 documentos; Zalo Legal con 400 preguntas sobre 2.000 documentos muestreados de un corpus de 61.425 (por lo que los resultados no son comparables con leaderboards públicos). Textos truncados a 512 tokens. Solo se midió vietnamita. La model card no publica resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generativos, que no aplican a un modelo de embeddings.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: el autor no da cifras; el repo ocupa 502 MB, por lo que aproximadamente 0,5 GB de peso en memoria es una referencia razonable para 8-bit (no confirmado en la model card).
- GPU recomendadas: Apple Silicon (chips Apple en Mac). El modelo utiliza la librería mlx-embeddings y no está pensado para CUDA/NVIDIA.
- Compatibilidad consumer: sí, en Mac con Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: mlx-embeddings (librería de referencia del autor), con carga manual de `dense.safetensors` y extracción del token CLS.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: no se ha inferido tamaño ni VRAM a partir del conteo de parámetros no verificado del repositorio.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | nDCG@10 (XQuAD vi) | Licencia | Plataforma |
|---|---|---|---|---|---|
| LaBSE original (sentence-transformers) | 1,88 GB | >100 | 81,4 | Apache-2.0 | CPU/GPU multi-framework |
| LaBSE-mlx-8bit (este) | 502 MB | >100 | 81,4 | Apache-2.0 | Apple Silicon (MLX) |
| LaBSE-mlx-6bit | 384 MB | >100 | 81,7 | Apache-2.0 | Apple Silicon (MLX) |
| Vietnamese_Embedding_v2-mlx-8bit (mismo autor) | no disponible | vi | no disponible (recomendado por el autor para documentos largos en vietnamita) | no disponible | Apple Silicon (MLX) |

La equivalencia del 8-bit frente al original es prácticamente perfecta (cosine 0,9999) y las métricas de recuperación no se degradan en las pruebas publicadas. Las demás alternativas comparables de familia LaBSE MLX (6bit y el modelo vietnamita) están documentadas por el mismo autor.

## Limitaciones y advertencias
- Uso específico: LaBSE está orientado a emparejar frases con el mismo significado entre idiomas; rinde peor en búsqueda sobre documentos largos (Zalo Legal ~55 frente a XQuAD vi ~81 en las pruebas del autor).
- Contexto corto: los textos se truncan a 512 tokens, por lo que fragmentos largos pierden información.
- Requisito de pooling: es obligatorio extraer el token CLS y aplicar la capa `dense` (tanh + normalización); usar `text_embeds` de la librería (mean-pooling) degrada la calidad de los embeddings.
- Plataforma: la cuantización MLX está atada a Apple Silicon; no es portable a CUDA sin reconversión.
- Evaluación parcial: los benchmarks publicados solo cubren vietnamita; no hay validación en castellano ni en el resto de los >100 idiomas declarados.
- Sesgos y alucinación: no se documentan sesgos específicos del 8-bit; al ser embeddings no hay alucinación en el sentido generativo, pero sí puede producir falsos positivos en similitud.
- Licencia Apache-2.0 heredada del modelo original: uso comercial permitido conforme a dicha licencia.
- Conversión comunitaria: el 8-bit no es una versión oficial del autor de LaBSE (sentence-transformers); en producción conviene validar en el dominio propio.
- Repo con 0 descargas y 0 likes en la fecha de consulta: madurez de mantenimiento no comprobada.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Tiendat88/LaBSE-mlx-8bit
- Modelo base en Hugging Face: https://huggingface.co/sentence-transformers/LaBSE
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Variante 6-bit del mismo autor: https://huggingface.co/Tiendat88/LaBSE-mlx-6bit
- Embedding vietnamita MLX del mismo autor: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-8bit
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
