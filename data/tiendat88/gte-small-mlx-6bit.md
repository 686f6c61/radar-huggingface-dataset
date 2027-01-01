# Tiendat88/gte-small-mlx-6bit

## Resumen

`Tiendat88/gte-small-mlx-6bit` es una conversión comunitaria de cuantización a 6 bits del modelo de embeddings `thenlper/gte-small`, empaquetada en formato MLX para su ejecución sobre chips de Apple (Apple silicon). El modelo original es un transformer tipo BERT orientado a `sentence-similarity` que genera representaciones vectoriales de frases para búsqueda semántica, similitud de textos y tareas de recuperación. La cuantización reduce el peso del repositorio a 27 MB, lo que facilita su uso en portátiles Mac sin GPU dedicada. El modelo original lo desarrolla el equipo de Alibaba/MLOps (thenlper) y esta variante la publica el usuario comunitario Tiendat88, sin afiliación con los autores originales. Es relevante ahora porque permite búsqueda semántica local en hardware de consumo con una pérdida mínima de calidad: la propia model card reporta una similitud coseno de 0,9995 frente al original y diferencias mínimas en los benchmarks de recuperación. Se distribuye bajo licencia MIT, solo contempla inglés y utiliza librería MLX con pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (modelo base `thenlper/gte-small`, tarea `sentence-similarity`) |
| Parametros totales | No disponible (la model card no declara el número de parámetros; el tamaño del repo es 0,0 GB y la model card cita 27 MB de pesos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (la model card indica que los textos se cortan a 512 tokens) |
| Tipos de cuantizacion | 6 bits (MLX); existe una variante hermana del mismo autor en 8 bits |
| Idiomas soportados | Inglés (`en`), según la model card y los tags |
| Licencia | MIT |
| Formato de pesos | Safetensors (según tags), librería `mlx` |
| Pooling | Media de tokens (mean pooling) según la model card |
| Dimension del repositorio | 0,0 GB |
| Autor de la conversion | Tiendat88 (conversion comunitaria, no afiliada al autor original) |
| Modelo base | `thenlper/gte-small` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `thenlper/gte-small` original: un transformer tipo BERT (encoder bidireccional) entrenado para producir embeddings de frases mediante comparación de similitud a nivel de oración. Esta variante aplica únicamente cuantización a 6 bits sobre los pesos del modelo original para el runtime MLX de Apple; no se ha reentrenado. La model card especifica que el pooling es la media de los tokens (mean pooling), con atención enmascarada y normalización L2 explícita en el ejemplo de uso.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card remite al repositorio original (`thenlper/gte-small`) para información de entrenamiento, limitaciones y citación. La innovación técnica de esta variante se limita a la cuantización: como evidencia, la model card compara el original (67 MB) con las versiones 8 bits (36 MB) y 6 bits (27 MB), reportando similitud coseno de 1,0000 y 0,9995 respectivamente frente al original.

## Capacidades

- Generación de embeddings de frases y documentos para `sentence-similarity`.
- Búsqueda semántica sobre corpus en inglés mediante similitud coseno entre representaciones.
- Recuperación de documentos por consulta (retrieval) con textos truncados a 512 tokens.
- Clasificación de similitud entre pares de textos.
- Razonamiento semántico básico dentro del límite de 512 tokens por fragmento.
- Capacidad multilingüe: no disponible (solo inglés).
- Tool calling y function calling: no disponible; es un modelo de embeddings, no generativo.
- Agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (`thinking mode`) ni visión ni audio: no disponibles.
- Ejecución local en Apple silicon vía `mlx-embeddings`, con pooling de media y normalización L2.

## Casos de uso

- Búsqueda semántica local en un Mac con chip Apple silicon: se indexa un corpus documental generando embeddings con la API de `mlx-embeddings` y se consulta con similitud coseno; la cuantización de 6 bits permite mantener el índice en memoria con bajo consumo.
- Recuperación para RAG en aplicaciones en inglés: el modelo actúa como recuperador en pipelines de generación aumentada, codificando fragmentos de hasta 512 tokens; el tamaño reducido (27 MB) reduce el coste de despliegue en portátiles.
- Clasificación de duplicados o similitud de soporte técnico: comparar tickets o entradas de base de conocimiento en inglés mediante umbrales de coseno; el mean pooling es adecuado para textos cortos y documentos truncados.
- Autocompletado de búsqueda o recomendación de artículos: para una consulta se recuperan los vecinos más cercanos en el espacio de embeddings; la model card reporta XQuAD en nDCG@10 de 95,8 y SciFact de 80,1, datos relevantes para tareas de recuperación.
- Deduplicación de articulos y noticias: codificar los titulares y detectar pares con alta similitud por encima de un umbral.
- Ranking en motores de búsqueda internos: uso del modelo como fase de re-ranking semántico tras una búsqueda léxica (BM25), limitando las consultas y fragmentos a los 512 tokens efectivos.
- Prototipado rápido de aplicaciones de NLP en inglés en Mac sin infraestructura: instalación con `pip install mlx-embeddings` y ejemplo de uso directo en Python indicado en la model card.

## Benchmarks y rendimiento

La model card reporta los siguientes resultados comparando la variante 6 bits con el original y la 8 bits del mismo autor:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Similitud coseno con el original |
|---|---|---|---|---|
| Original (`thenlper/gte-small`) | 67 MB | 95,8 | 80,5 | – |
| Variante 8-bit | 36 MB | 95,7 | 80,5 | 1,0000 |
| Variante 6-bit | 27 MB | 95,8 | 80,1 | 0,9995 |

Notas de la model card: XQuAD en usa 600 consultas sobre 240 pasajes; SciFact usa 300 consultas sobre una muestra de 2.000 resúmenes de un corpus de 5.183, por lo que los valores son más altos que en el corpus completo y no son comparables con leaderboards. Los textos se cortan a 512 tokens y solo se midió inglés.

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks de razonamiento en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; la model card indica un tamaño de pesos de 27 MB, lo que permite inferencia en memoria unificada de Mac muy holgada.
- GPU recomendadas: chips Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante el runtime MLX, según la librería `mlx` y `mlx-embeddings` indicados en la model card.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple silicon; también hay versión 8-bit (36 MB) y original (67 MB). No está planteado para CUDA en la información disponible.
- Opciones de despliegue: `mlx-embeddings` con MLX (librería y ejemplo de uso en la model card). Otras opciones no disponibles (OpenVINO, ONNX, vLLM, TGI): no disponibles.
- Latencia y throughput estimados: no disponibles (no se han publicado medidas en la información disponible).
- Requisitos de contexto: truncar las entradas a 512 tokens tal como indica la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/gte-small-mlx-6bit` | No disponible (27 MB de pesos) | 512 tokens | XQuAD en nDCG@10 95,8; SciFact 80,1; coseno 0,9995 vs original | MIT | Hugging Face (comunitaria) |
| `Tiendat88/gte-small-mlx-8bit` | No disponible (36 MB de pesos) | 512 tokens | XQuAD en 95,7; SciFact 80,5; coseno 1,0000 vs original | MIT | Hugging Face |
| `thenlper/gte-small` (original) | No disponible (67 MB de pesos) | 512 tokens | XQuAD en 95,8; SciFact 80,5 | MIT | Hugging Face |

Otros modelos comparables no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo contempla inglés; no es utilizable para búsqueda semántica en castellano ni en otros idiomas.
- Límite de 512 tokens: los textos más largos se truncan, lo que puede degradar la recuperación en documentos extensos.
- No es un modelo generativo: no sirve para generación de texto, razonamiento conversacional, código ni tool calling.
- Riesgo de alucinación no aplicable en el sentido de generación libre, pero sí existe riesgo de recuperación espuria si se usan umbrales de similitud demasiado bajos.
- Es una conversión comunitaria de un tercero (`Tiendat88`) no afiliada a los autores originales; conviene validar la calidad y la procedencia de los pesos antes de usarlo en producción.
- La cuantización a 6 bits introduce una pérdida medible, aunque pequeña: la model card reporta coseno de 0,9995 frente al original y SciFact de 80,1 frente a 80,5.
- La model card no aporta datos sobre sesgos, composición del dataset de entrenamiento ni evaluación en idiomas distintos del inglés; se remite al repositorio original para esos detalles.
- Restricciones de licencia: MIT permite uso comercial, pero debe conservarse el aviso de copyright y la procedencia; no está completamente detallada en la información disponible.
- En la información disponible no se han encontrado pruebas de soporte de tool calling, agentes, visión ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/gte-small-mlx-6bit
- Modelo original: https://huggingface.co/thenlper/gte-small
- Variante 8-bit del mismo autor: https://huggingface.co/Tiendat88/gte-small-mlx-8bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
