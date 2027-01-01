# Tiendat88/USER2-base-mlx-8bit

## Resumen

USER2-base-mlx-8bit es una cuantizacion de 8 bits en formato MLX del modelo de embeddings deepvk/USER2-base, orientada a busqueda semantica de texto en ruso sobre chips de Apple (Apple silicon) mediante la libreria mlx-embeddings. El modelo original esta desarrollado por deepvk y esta basado en la arquitectura ModernBERT; esta variante es una conversion de la comunidad (autor Tiendat88) y no esta afiliada a los autores originales. El repositorio ocupa 0,2 GB y la model card indica un tamano de 168 MB para el artefacto cuantizado.

El modelo resuelve el problema de generar representaciones vectoriales (embeddings) de frases y parrafos para tareas de recuperacion de informacion y similitud semantica, con pipeline `sentence-similarity`. Emplea mean pooling sobre la salida del encoder y una ventana de contexto de 512 tokens segun el ejemplo de uso de la model card. Su relevancia radica en ofrecer una alternativa ligera y ejecutable en Mac para buscadores semanticos en ruso, con metricas de recuperacion practicamente identicas al modelo original.

La cuantizacion de 8 bits mantiene calidad de recuperacion segun las mediciones del autor: mismo nDCG@10 que la version original en XQuAD ru (93,8) y RuBQ (93,6), con una similitud coseno de 1,0000 frente a los embeddings del modelo sin cuantizar. Existe tambien una variante de 6 bits (131 MB), que el autor reporta con metricas muy similares. La licencia es apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder, tag `modernbert`); cuantizacion MLX de 8 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (segun el ejemplo de truncacion de la model card) |
| Tipos de cuantizacion | 8-bit MLX (existe variante comunitaria de 6-bit) |
| Idiomas soportados | ruso (`ru`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, libreria `mlx` |
| Tamano del repositorio | 0,2 GB (artefacto de 168 MB segun la model card) |
| Modelo base | deepvk/USER2-base (relacion: quantized) |
| Pooling | mean pooling (aplicado por la libreria mlx-embeddings) |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada a 8 bits en formato MLX del encoder ModernBERT deepvk/USER2-base. La arquitectura corresponde a un transformer tipo encoder especializado en embeddings de texto (pipeline `sentence-similarity`), con pooling por media de tokens sobre la ultima capa oculta. El autor de la conversion indica que el modelo original se configuro con `local_attention` de 128 y advierte de que en transformers 5.27.1 la entrada `sliding_window: 128` del config duplica la ventana de atencion, lo que provoca diferencias leves en los vectores (coseno de aproximadamente 0,995 en RuBQ). No se dispone de informacion detallada sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada; esos detalles remiten a la model card del modelo base deepvk/USER2-base.

La innovacion practica de esta variante es la cuantizacion a 8 bits en MLX para ejecucion en Apple silicon: reduce el artefacto de 596 MB (original) a 168 MB (o 131 MB en 6-bit) manteniendo las metricas de recuperacion reportadas. La model card citada incluye un script de uso basado en `mlx.core`, `mlx_embeddings` y `transformers` con tokenizacion a `max_length=512` y normalizacion L2 de los vectores, con prefijos `search_document:` y `search_query:` para distinguir documentos y consultas.

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y busqueda por significado.
- Recuperacion de documentos en ruso: el modelo fue medido unicamente en ruso (XQuAD ru y RuBQ).
- Soporte de prefijos de tarea (`search_query:` y `search_document:`) en el uso indicado por la model card.
- Pooling por media de tokens, ya aplicado por la libreria mlx-embeddings.
- Inferencia optimizada para Apple silicon mediante el framework MLX.
- No disponible: generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, function calling y agentes (es un modelo de embeddings, no un modelo generativo).
- Capacidad multilingue: no disponible; el idioma soportado declarado es solo ruso.

## Casos de uso

- Busqueda semantica local en ruso sobre Mac: indexar articulos, notas o documentacion en ruso y recuperar pasajes por significado en lugar de coincidencia exacta, usando consultas con prefijo `search_query:` y documentos con `search_document:` a 512 tokens.
- Asistente de preguntas y respuestas (RAG) en ruso: generar embeddings de fragmentos de un corpus y de la pregunta del usuario para recuperar los k pasajes mas relevantes antes de pasarlos a un modelo generativo.
- Clasificacion y deduplicacion de contenido en ruso: calcular similitud coseno entre textos para agrupar noticias, detectar duplicados o clasificar tickets por vecinos cercanos.
- Recomendacion de contenido en ruso: representar titulos o descripciones y recomendar elementos similares a partir de la similitud de sus embeddings.
- Deduplicacion y agrupacion de inventarios documentales: comparar vectores de documentos para identificar versiones casi identicas sin invertir en GPU, ejecutando en CPUs de Apple silicon.
- Filtrado y moderacion de contenidos en ruso: comparar mensajes entrantes con listas de referencia o prototipos para priorizar revisiones por similitud semantica.
- Prototipado de buscadores sobre corpus pequenos: la ventana de 512 tokens y el tamano de 168 MB permiten cargar el modelo en portatiles con chip Apple para experimentar con metricas de recuperacion (nDCG@10) antes de desplegar en servidor.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD ru nDCG@10 | RuBQ nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (deepvk/USER2-base) | 596 MB | 93,8 | 93,6 | – |
| 8-bit (esta ficha) | 168 MB | 93,8 | 93,6 | 1,0000 |
| 6-bit (Tiendat88/USER2-base-mlx-6bit) | 131 MB | 93,9 | 93,5 | 0,9993 |

Notas del autor: XQuAD ru usa 600 consultas sobre 240 documentos; RuBQ usa 400 consultas sobre 2.000 documentos muestreados de un corpus de 56.826. Los corpora marcados como muestreados dan puntuaciones superiores a las del corpus completo, por lo que los resultados no son comparables con leaderboards. Los textos se cortaron a 512 tokens y solo se midio ruso.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto pesa 168 MB en 8-bit (131 MB en 6-bit); la memoria total de ejecucion no se especifica en la informacion disponible.
- GPU recomendadas: Apple silicon (Mac con chip Apple), unico backend admitido por la libreria MLX citada; no se indica compatibilidad con GPUs NVIDIA/AMD.
- Cabe en consumer GPU: si, en sentido amplio, cabe en equipos Mac con Apple silicon por su tamano reducido; no hay datos de ejecucion en GPUs de consumo convencionales.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core` (unico flujo documentado en la model card); no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (XQuAD ru / RuBQ nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/USER2-base-mlx-8bit | no disponible | 512 tokens | 93,8 / 93,6 | apache-2.0 | Hugging Face, MLX, 8-bit |
| deepvk/USER2-base (original) | no disponible | 512 tokens | 93,8 / 93,6 | apache-2.0 | Hugging Face, 596 MB |
| Tiendat88/USER2-base-mlx-6bit | no disponible | 512 tokens | 93,9 / 93,5 | apache-2.0 | Hugging Face, MLX, 6-bit, 131 MB |

No se dispone de datos de otros modelos de embeddings en ruso en la informacion proporcionada para una comparativa adicional.

## Limitaciones y advertencias

- Solo se ha medido el rendimiento en ruso; no hay datos de otros idiomas.
- La longitud de contexto practica es de 512 tokens segun el ejemplo de la model card; los textos mas largos se truncan.
- Posible deriva de embeddings frente al original segun la version de transformers: la model card advierte de que `sliding_window: 128` en transformers 5.27.1 duplica la ventana de atencion, con coseno de aproximadamente 0,995 en RuBQ. Conviene fijar la version y la configuracion al indexar y al consultar para evitar mezclar espacios vectoriales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se remite a la model card de deepvk/USER2-base.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero los resultados de recuperacion dependen de la calidad y cobertura del corpus indexado.
- Restricciones de licencia: apache-2.0 permite uso comercial con las obligaciones de la licencia; el modelo base y esta conversion comparten licencia.
- Es una conversion de la comunidad (Tiendat88) no afiliada a los autores originales; el soporte y las garantias dependen del autor de la conversion.
- Los resultados de RuBQ se obtuvieron sobre un corpus muestreado, por lo que no son comparables con leaderboards.
- Despliegue limitado al ecosistema MLX/Apple silicon; no hay artefactos documentados para otros runtimes.
- El modelo genera embeddings, no texto; no debe usarse para generacion, razonamiento o agentes.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/Tiendat88/USER2-base-mlx-8bit
- Modelo base: https://huggingface.co/deepvk/USER2-base
- Variante 6-bit: https://huggingface.co/Tiendat88/USER2-base-mlx-6bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
