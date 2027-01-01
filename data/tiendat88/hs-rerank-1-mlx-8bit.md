# Tiendat88/hs-rerank-1-mlx-8bit

## Resumen

`Tiendat88/hs-rerank-1-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo de reranking `hindsight-ai/hs-rerank-1`, realizada por un tercero de la comunidad (Tiendat88) y no por los autores originales. Su función es reordenar documentos recuperados por un buscador para alinearlos con la intención de una consulta, devolviendo una puntuación de relevancia por par consulta-documento. Está pensado para ejecutarse en Mac con chip Apple mediante la librería `mlx-embeddings`.

El modelo base emplea una arquitectura ModernBERT, según las etiquetas del repositorio, y esta versión cuantizada ocupa 128 MB en disco (frente a 228 MB del original). Soporta ocho idiomas declarados (inglés, español, francés, alemán, portugués, japonés, coreano y chino) y se distribuye bajo licencia MIT. La longitud de contexto declarada en los ejemplos de uso es de 512 tokens, con truncado.

Es relevante para desarrolladores que necesitan una etapa de reranking ligera y de baja latencia en entornos Apple Silicon, ya que permite ejecutar el modelo en local con un consumo de memoria reducido manteniendo, según el autor de la conversión, una correlación de puntuaciones de 1,0000 con la versión original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (modelo base), cuantización MLX de 8 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado en los ejemplos de la model card; no se declara un máximo oficial) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una variante de 6 bits del mismo autor |
| Idiomas soportados | en, es, fr, de, pt, ja, ko, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con cabecera de clasificación separada en `classifier.safetensors` |

## Arquitectura y entrenamiento

El modelo es un reranker basado en ModernBERT, según las etiquetas del repositorio, convertido a MLX con cuantización de 8 bits. La salida se obtiene aplicando una cabecera de clasificación personalizada: una capa densa con activación GELU approximate, una normalización de capa (`layer_norm`) y una capa clasificadora que produce un logit crudo por par consulta-documento. La cabecera se almacena por separado en `classifier.safetensors` y el código de ejemplo la aplica manualmente para reproducir la activación original y devolver puntuaciones sin normalizar.

No se proporcionan detalles sobre el corpus de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si se emplearon técnicas como RLHF o DPO. Toda esa información se remite a la model card del modelo original `hindsight-ai/hs-rerank-1`. La conversión comunitaria no añade entrenamiento adicional: es una cuantización post-entrenamiento del modelo original.

## Capacidades

- Reranking de texto: puntúa pares consulta-documento y devuelve un logit de relevancia (mayor valor, mayor relevancia).
- Ordenación de resultados de búsqueda: reordena listas de candidatos recuperados previamente por un motor de búsqueda o un modelo de embeddings.
- Multilingüe declarado en ocho idiomas: inglés, español, francés, alemán, portugués, japonés, coreano y chino.
- Ejecución local en Apple Silicon mediante MLX y `mlx-embeddings`.
- No se declaran capacidades de generación de texto, tool calling, agentes, visión ni audio: es un modelo exclusivamente de ranking.

## Casos de uso

- Reranking en un pipeline RAG: tras recuperar los 20-50 documentos candidatos con un modelo de embeddings, el reranker puntúa cada par consulta-documento y reordena los resultados antes de pasarlos al modelo generador, mejorando la precisión de las respuestas.
- Búsqueda empresarial en Mac: desplegar un buscador documental interno con reranking de calidad en un Mac con chip Apple, sin depender de GPUs dedicadas ni de servicios en la nube, gracias a sus 128 MB de pesos.
- Búsqueda multilingüe: al soportar ocho idiomas, puede reordenar resultados en corpus que mezclan inglés, español, francés, alemán, portugués, japonés, coreano y chino.
- Filtrado de candidatos en motores de búsqueda web: integrar el reranker como etapa final sobre los resultados de un motor léxico o vectorial para priorizar los documentos más relevantes para la consulta.
- Prototipado de sistemas de recuperación: al ser una cuantización ligera con API de Python basada en MLX, permite iterar rápidamente sobre el diseño de pipelines de búsqueda en portátiles Apple.
- Evaluación offline de relevantes: usar las puntuaciones crudas como señal para calibrar umbrales de relevancia en sistemas de recuperación de información.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card del autor de la conversión: 200 consultas por conjunto, cada una reordenando 20 fragmentos recuperados por `Vietnamese_Embedding_v2`, con el fragmento correcto siempre incluido, textos truncados a 512 tokens y solo medidos en inglés. Las puntuaciones no son comparables con leaderboards y son logits crudos sin normalizar.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original | 228 MB | 99.8 | 89.3 | – |
| MLX 8-bit (este modelo) | 128 MB | 99.8 | 89.4 | 1.0000 |
| MLX 6-bit | 100 MB | 99.8 | 89.1 | 0.9998 |

## Requisitos de hardware

- VRAM/memoria: los pesos ocupan 128 MB en disco; el consumo en memoria durante la inferencia es del orden de unos cientos de MB, aunque no se publica una medición exacta.
- GPU recomendadas: chips Apple Silicon mediante MLX; no se han publicado requisitos para GPU NVIDIA.
- Cabe en hardware consumer: sí, está diseñado para Mac con chip Apple.
- Opciones de despliegue: `mlx-embeddings` sobre MLX; no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI (el formato MLX no es directamente compatible con esos motores).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/hs-rerank-1-mlx-8bit` | 128 MB | 512 tokens en ejemplos | XQuAD en 99.8, SciFact 89.4 (medición propia, no comparable con líderes) | MIT | Hugging Face, MLX |
| `hindsight-ai/hs-rerank-1` (original) | 228 MB | no disponible oficialmente | XQuAD en 99.8, SciFact 89.3 | MIT | Hugging Face |
| `Tiendat88/hs-rerank-1-mlx-6bit` | 100 MB | 512 tokens en ejemplos | XQuAD en 99.8, SciFact 89.1 | MIT | Hugging Face, MLX |

No se dispone de datos de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no afiliada a los autores originales de `hindsight-ai/hs-rerank-1`; la fiabilidad del proceso de cuantización depende del mantenedor del repositorio.
- Los benchmarks publicados usan una metodología propia (200 consultas, 20 candidatos por consulta, fragmento correcto siempre presente) y solo en inglés; no son comparables con leaderboards estándar y no hay medición multilingüe.
- Las puntuaciones son logits crudos y no están normalizadas al rango 0-1, por lo que requieren calibración antes de usarse como probabilidades o umbrales.
- La longitud de contexto efctiva en los ejemplos es de 512 tokens con truncado; los documentos más largos se pierden parcialmente.
- El formato MLX excluye el despliegue directo en GPU NVIDIA o en motores como vLLM o TGI, limitando su uso a entornos Apple Silicon.
- Riesgo de alucinación no aplica en sentido generativo, pero las puntuaciones pueden ser poco fiables fuera de la distribución de entrenamiento del modelo base; no se detallan sesgos conocidos del original.
- Licencia MIT: permite uso comercial con atribución, pero el repositorio no incluye la información de entrenamiento, limitaciones y citación del modelo base, que debe consultarse en `hindsight-ai/hs-rerank-1`.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/hs-rerank-1-mlx-8bit
- Modelo base: https://huggingface.co/hindsight-ai/hs-rerank-1
- Variante 6-bit: https://huggingface.co/Tiendat88/hs-rerank-1-mlx-6bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
