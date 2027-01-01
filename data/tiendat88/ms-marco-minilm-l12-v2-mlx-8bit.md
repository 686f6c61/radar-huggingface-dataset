# Tiendat88/ms-marco-MiniLM-L12-v2-mlx-8bit

## Resumen

`Tiendat88/ms-marco-MiniLM-L12-v2-mlx-8bit` es una conversión comunitaria a 8 bits en formato MLX del cross-encoder `cross-encoder/ms-marco-MiniLM-L12-v2`, un modelo de reranking de pasajes para búsqueda y recuperación de información. Lo publica el usuario Tiendat88 y no está afiliado a los autores originales. Su función es reordenar una lista de documentos candidatos según su relevancia respecto a una consulta, puntuando cada par (consulta, pasaje) de forma conjunta.

El modelo está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-embeddings`. La cuantización a 8 bits reduce el peso del repositorio a 36 MB frente a los 133 MB de la versión original, manteniendo, según la model card, una correlación de puntuaciones de 1.0000 con el original y métricas equivalentes en XQuAD en (99.3 nDCG@10) y SciFact (86.3 nDCG@10).

Es relevante para desarrolladores que despliegan pipelines RAG o motores de búsqueda en Mac con chip Apple y necesitan un reranker ligero, de baja latencia y con licencia permisiva (Apache 2.0). El contexto de entrada está limitado a 512 tokens y solo se ha evaluado en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder, MiniLM-L12) con cabeza de clasificación de regresión |
| Parametros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la tokenización de ejemplo) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una variante comunitaria de 6 bits |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con la cabeza de clasificación en `classifier.safetensors` |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en una red BERT de 12 capas (familia MiniLM-L12) que procesa conjuntamente la consulta y el pasaje como una única secuencia y produce una puntuación de relevancia mediante una cabeza de clasificación lineal. La conversión a MLX cuantiza los pesos a 8 bits, pero mantiene la cabeza de clasificación en un archivo separado (`classifier.safetensors`), ya que `mlx-embeddings` no incluye una clase de scoring nativa para esta arquitectura; el código de la model card aplica manualmente la multiplicación `h @ weight.T + bias`.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo original. La model card remite a la ficha de `cross-encoder/ms-marco-MiniLM-L12-v2` para los detalles de entrenamiento, limitaciones y citación. La evaluación de la versión cuantizada se realizó con 200 consultas por conjunto, reordenando 20 candidatos recuperados por Vietnamese_Embedding_v2 (siempre con el pasaje correcto incluido), textos truncados a 512 tokens y solo en inglés; las puntuaciones son logits brutos sin normalizar a 0–1.

## Capacidades

- Reranking de pasajes: puntúa pares (consulta, documento) y devuelve un logit de relevancia; cuanto mayor, más relevante.
- Búsqueda y recuperación de información: reordena listas de candidatos generadas por un recuperador previo (por ejemplo, un modelo de embeddings).
- Clasificación binaria de relevancia implícita en la puntuación (útil para umbrales de filtrado).
- Ejecución en Apple Silicon con MLX y `mlx-embeddings`.
- Procesamiento de secuencias de hasta 512 tokens.
- Capacidad multilingüe: no; solo inglés.
- Tool calling, agentes, visión o audio: no disponibles en esta arquitectura.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los k documentos más similares con un modelo de embeddings, el cross-encoder reordena esos candidatos para seleccionar los pasajes más relevantes antes de pasarlos al LLM generador; su tamaño de 36 MB y su latencia baja lo hacen adecuado para entornos locales en Mac.
- Búsqueda empresarial en documentación interna: reordenar resultados de búsqueda léxica o vectorial sobre manuales y bases de conocimiento en inglés para mejorar la precisión de los primeros resultados.
- Asistentes de atención al cliente con base de conocimiento: puntuar artículos candidatos frente a la consulta del usuario y presentar solo los más pertinentes, reduciendo respuestas basadas en contexto irrelevante.
- Filtrado de resultados en motores de búsqueda de sitios web: integrar el modelo como etapa de reordenación tras la búsqueda inicial para mejorar el orden de los resultados mostrados.
- Evaluación de datasets de recuperación: usar las puntuaciones para analizar la calidad de un sistema de búsqueda o comparar recuperadores en experimentos académicos en inglés.
- Prototipado en local en Mac: validar ideas de búsqueda semántica o RAG sin GPU dedicada, aprovechando la ejecución nativa en Apple Silicon mediante MLX.
- Clasificación de pares pregunta-respuesta: puntuar candidatos en tareas de question answering extractivo para seleccionar el pasaje que contiene la respuesta.

## Benchmarks y rendimiento

Según la model card, con 200 consultas por conjunto, 20 candidatos por consulta recuperados por Vietnamese_Embedding_v2 (con el pasaje correcto siempre incluido), textos truncados a 512 tokens y evaluación solo en inglés. Las puntuaciones son logits brutos y no son comparables con rankings públicos.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original | 133 MB | 99.3 | 86.2 | – |
| 8-bit (este modelo) | 36 MB | 99.3 | 86.3 | 1.0000 |
| 6-bit (variante comunitaria) | 27 MB | 99.3 | 86.2 | 0.9999 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BEIR completo) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio ocupa 36 MB en pesos de 8 bits y la ejecución completa con activaciones y tokenizador es muy reducida, apta para memoria unificada de cualquier Mac con Apple Silicon.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el uso de MLX; no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip Apple; no se ha validado en GPU consumer NVIDIA/AMD en la información disponible.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core`, más `transformers` para el tokenizador; no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/ms-marco-MiniLM-L12-v2-mlx-8bit | no disponible (cuantizado 8-bit, 36 MB) | 512 tokens | XQuAD en 99.3 nDCG@10; SciFact 86.3 nDCG@10 (evaluacion propia) | apache-2.0 | Hugging Face, MLX |
| cross-encoder/ms-marco-MiniLM-L12-v2 (original) | no disponible en la informacion | no disponible en la informacion | XQuAD en 99.3; SciFact 86.2 (evaluacion propia del conversor) | apache-2.0 | Hugging Face, transformers |
| Tiendat88/ms-marco-MiniLM-L12-v2-mlx-6bit | no disponible (cuantizado 6-bit, 27 MB) | 512 tokens | XQuAD en 99.3; SciFact 86.2; correlacion 0.9999 | apache-2.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- Solo inglés: el modelo no se ha evaluado ni está pensado para otros idiomas; las métricas de la model card se midieron únicamente en inglés.
- Límite de 512 tokens: los textos más largos se truncan, lo que puede perder información relevante en pasajes extensos.
- Puntuaciones como logits brutos: no están normalizadas a 0–1; hay que aplicar una función sigmoide o calibrar umbrales antes de usarlas en producción.
- Evaluación limitada: las métricas proceden de 200 consultas por conjunto con el pasaje correcto siempre incluido y candidatos de un recuperador concreto, por lo que no son comparables con rankings públicos como BEIR.
- Conversión comunitaria: no está afiliada a los autores originales; conviene validar el comportamiento en el dominio propio antes de producción.
- Integración manual de la cabeza de clasificación: `mlx-embeddings` no incluye una clase de scoring para esta arquitectura, por lo que hay que cargar `classifier.safetensors` y aplicar la operación lineal a mano.
- Riesgo de alucinación: no aplica en el sentido generativo (es un modelo de scoring), pero las puntuaciones pueden ser poco fiables fuera del dominio de entrenamiento (MS MARCO).
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Sin datos de rendimiento en GPU NVIDIA/AMD: el despliegue está orientado a Apple Silicon con MLX.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/ms-marco-MiniLM-L12-v2-mlx-8bit
- Modelo original: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2
- Variante 6-bit: https://huggingface.co/Tiendat88/ms-marco-MiniLM-L12-v2-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
