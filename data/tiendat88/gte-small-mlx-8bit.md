# Tiendat88/gte-small-mlx-8bit

## Resumen

`Tiendat88/gte-small-mlx-8bit` es una cuantización de 8 bits del modelo de embeddings `thenlper/gte-small`, convertida al formato MLX para su ejecución en Apple Silicon. Lo publica el usuario Tiendat88 como conversión comunitaria y no está afiliado a los autores originales. El modelo resuelve la tarea de similitud semántica de frases y recuperación de información mediante vectores densos, y su interés principal reside en que reduce el peso de 67 MB a 36 MB manteniendo prácticamente intactas las métricas de recuperación del original.

La arquitectura subyacente es BERT (transformer encoder) y el formato nativo es MLX con pesos `safetensors` cuantizados a 8 bits. La model card declara un contexto de truncado de 512 tokens y solo se ha evaluado en inglés. Es relevante para desarrolladores que necesitan búsqueda semántica local en Mac sin depender de servicios en la nube ni de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | no disponible (recuento de parametros sin verificar) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado declarado en la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | ingles |
| Licencia | MIT |
| Formato de pesos | MLX con safetensors cuantizados (36 MB) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento a 8 bits de `thenlper/gte-small`, un encoder BERT orientado a la generación de embeddings de frases. Para obtener el vector de cada texto se aplica *mean pooling* sobre el último estado oculto, ponderado por la máscara de atención, y a continuación se normaliza con la norma L2. La model card indica que `gte-small` utiliza pooling por media de tokens.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens, ni sobre si hubo ajuste con RLHF o DPO; la model card remite a la del modelo original `thenlper/gte-small` para los detalles de entrenamiento. La innovación técnica de esta conversión es únicamente el proceso de cuantización a 8 bits para MLX: la tabla publicada por el autor muestra que la similitud coseno con los embeddings del original es de 1.0000 y que las métricas de recuperación en XQuAD en y SciFact apenas varían.

## Capacidades

- Generación de embeddings de frases para similitud semántica (pipeline `sentence-similarity`).
- Búsqueda semántica y recuperación de pasajes mediante similitud coseno entre vectores normalizados.
- Funcionamiento con textos de hasta 512 tokens; los textos más largos se truncan.
- Salida de vectores densos normalizados obtenidos por *mean pooling*.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni *thinking mode*.
- No dispone de capacidades de visión, audio ni modalidad múltiple.
- Capacidad multilingüe: no disponible (solo inglés evaluado y declarado).

## Casos de uso

- Búsqueda semántica en macOS: el modelo permite indexar documentos locales y buscar por significado en una aplicación nativa, ejecutándose en Apple Silicon mediante MLX sin servidor ni GPU dedicada.
- Motor de recuperación en RAG: puede generar embeddings para fragmentos de una base documental en inglés de hasta 512 tokens y alimentar un sistema de generación aumentada por recuperación.
- Deduplicación y agrupación de textos: la similitud coseno entre embeddings permite detectar noticias, correos o tickets duplicados en una base interna.
- Clasificación y enrutamiento por similitud: comparar un mensaje entrante con una lista de prototipos textuales para asignarle una categoría o un equipo.
- Recomendación de contenido: calcular la proximidad entre el perfil textual de un usuario y un catálogo de descripciones para ordenar resultados.
- Evaluación offline de modelos de embeddings: dado su tamaño reducido (36 MB) y su cercanía al original, puede servir para pruebas comparativas en portátiles Mac.

## Benchmarks y rendimiento

La model card publica resultados propios de recuperación, no comparables con los leaderboards porque SciFact se evaluó sobre una muestra de 2.000 resúmenes de un corpus de 5.183, y porque los textos se truncan a 512 tokens.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| `thenlper/gte-small` (original) | 67 MB | 95,8 | 80,5 | – |
| `Tiendat88/gte-small-mlx-8bit` | 36 MB | 95,7 | 80,5 | 1,0000 |
| `Tiendat88/gte-small-mlx-6bit` | 27 MB | 95,8 | 80,1 | 0,9995 |

Detalles experimentales: XQuAD en, 600 consultas sobre 240 pasajes; SciFact, 300 consultas sobre 2.000 resúmenes de un corpus de 5.183. Solo se midió inglés.

## Requisitos de hardware

- Inferencia en CPU y GPU de Apple Silicon (series M) usando MLX; el modelo no está pensado para GPU NVIDIA por el formato de pesos.
- Tamaño en disco de 36 MB; un consumo de VRAM/unificada significativamente menor que la versión original de 67 MB, aunque no se proporcionan cifras exactas de memoria.
- Compatible con cualquier Mac con Apple Silicon; los modelos de esta escala funcionan incluso en máquinas de 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-embeddings` (librería oficial indicada en la model card). Se puede usar el tokenizador de `transformers` para preprocesar el texto.
- Latencia y throughput: no disponibles.
- Para entornos con GPU CUDA y herramientas de servidor (vLLM, llama.cpp, Ollama, TGI) no hay conversión oficial en este repositorio; conviene acudir al modelo original `thenlper/gte-small`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/gte-small-mlx-8bit` | no disponible (sin verificar) | 512 tokens | XQuAD en 95,7 nDCG@10; SciFact 80,5 | MIT | Hugging Face, formato MLX |
| `thenlper/gte-small` | no disponible en los datos | 512 tokens | XQuAD en 95,8 nDCG@10; SciFact 80,5 | MIT | Hugging Face, safetensors originales |
| `Tiendat88/gte-small-mlx-6bit` | no disponible (sin verificar) | 512 tokens | XQuAD en 95,8 nDCG@10; SciFact 80,1 | MIT | Hugging Face, formato MLX |

La versión de 8 bits ocupa aproximadamente la mitad que el original con una pérdida de 0,1 puntos en XQuAD en y sin variación en SciFact. La de 6 bits reduce más el tamaño a costa de 0,4 puntos en SciFact y una coseno media menor (0,9995). No se proporcionan comparativas con otros modelos de la misma categoría como MiniLM o E5-small en la información disponible.

## Limitaciones y advertencias

- Se trata de una conversión comunitaria, no oficial, por lo que se debe validar su comportamiento antes de usarla en producción.
- Los embeddings están cuantizados a 8 bits y la similitud coseno con el original es de 1,0000 en la muestra, pero las métricas no cubren dominios fuera de inglés ni textos de más de 512 tokens.
- Solo está entrenado y evaluado en inglés; se desconoce su rendimiento en castellano u otros idiomas.
- No es un modelo de generación de texto, ni soporta razonamiento multi-paso, agentes o tool calling.
- Las evaluaciones del autor usan particularidades metodológicas (SciFact sobre subconjunto, truncado a 512 tokens) que invalidan la comparación directa con leaderboards.
- La licencia es MIT, la misma que el original, lo que permite uso comercial, pero conviene revisar la model card de `thenlper/gte-small` para conocer los datos de entrenamiento y las citas requeridas.
- El recuento de parámetros no está verificado y no debe deducirse de él el tamaño en memoria ni de pesos.
- No hay datos de los benchmarks originales del modelo base en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/gte-small-mlx-8bit
- Modelo base original: https://huggingface.co/thenlper/gte-small
- Variante de 6 bits del mismo autor: https://huggingface.co/Tiendat88/gte-small-mlx-6bit
- Librería de inferencia MLX para embeddings: https://github.com/Blaizzy/mlx-embeddings
