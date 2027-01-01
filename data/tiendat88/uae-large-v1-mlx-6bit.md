# Tiendat88/UAE-Large-V1-mlx-6bit

## Resumen
UAE-Large-V1-mlx-6bit es una conversión cuantizada a 6 bits en formato MLX del modelo de embeddings WhereIsAI/UAE-Large-V1, realizada por el usuario Tiendat88. El modelo original es un encoder basado en BERT orientado a similitud de frases y recuperación semántica; esta versión ocupa 273 MB y está pensada para ejecutarse en chips de Apple mediante la librería mlx-embeddings. Publicado el 1 de enero de 2027, es una conversión comunitaria no afiliada a los autores originales. Su relevancia radica en reducir el peso del modelo original (1,34 GB) en un 80 % aproximadamente manteniendo una correlación de coseno de 0,9989 con dicha versión, lo que permite búsqueda semántica local en portátiles con Apple Silicon. El alcance de parámetros no está verificado, por lo que no se infiere tamaño de pesos ni VRAM a partir de él. Licencia MIT, idioma inglés, pipeline sentence-similarity.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder, modelo base WhereIsAI/UAE-Large-V1) |
| Parametros totales | No disponible (recuento sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluación) |
| Tipos de cuantizacion | 6-bit MLX |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors), librería mlx-embeddings |

## Arquitectura y entrenamiento
El modelo es una cuantización a 6 bits de WhereIsAI/UAE-Large-V1, un encoder BERT de arquitectura transformer. El modelo base se optimiza para sentence-similarity y búsqueda semántica, y la conversión conserva la representación mediante el token CLS (primera posición), no el mean-pooling que aplica la salida `text_embeds` de la librería. El repo pesa 0,3 GB (273 MB según la model card). Los detalles de entrenamiento del original (tokens, composición del dataset, RLHF/DPO) no están en la información proporcionada y se remiten a WhereIsAI/UAE-Large-V1. No se documenta ninguna innovación técnica adicional en la conversión más allá de la cuantización a 6 bits con MLX.

## Capacidades
- Generación de embeddings para similitud de frases y recuperación de pasajes semánticos.
- Búsqueda semántica y ranking de documentos mediante producto escalar de vectores normalizados.
- Extracción de representaciones a partir del token CLS, con normalización L2.
- Procesamiento de texto en inglés con truncado a 512 tokens.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Uso en Apple Silicon vía mlx-embeddings; el tokenizador se carga con transformers AutoTokenizer.

## Casos de uso
- Buscador semántico local en Mac: indexar pasajes y consultar por significado usando el vector CLS normalizado; la cuantización de 273 MB lo hace viable en portátiles con Apple Silicon.
- Búsqueda dentro de la aplicación (RAG) sin conexión: generar embeddings de fragmentos de documentación y recuperar los más relevantes para alimentar a un LLM local.
- Deduplicación de textos: comparar embeddings de artículos o registros para detectar contenido redundante mediante similitud de coseno.
- Clasificación de documentos por vecino más cercano: usar los embeddings como características para tareas de clasificación de correos o tickets sin entrenar un modelo adicional.
- Recomendación de contenido basada en texto: construir vectores de descripciones y recuperar elementos similares a partir de una consulta o un ítem dado.
- Filtrado de candidatos en pipelines de anotación o revisión: ordenar pasajes por relevancia semántica antes del procesamiento manual.
- Evaluación rápida de calidad de recuperación: usar la métrica de correlación con el modelo original (0,9989) para validar que la cuantización no degrada la búsqueda.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con original |
|---|---|---|---|---|
| Original | 1,34 GB | 96,4 | 82,0 | – |
| 8-bit | 356 MB | 96,4 | 82,2 | 0,9999 |
| 6-bit | 273 MB | 96,3 | 82,3 | 0,9989 |

Notas de evaluación: XQuAD en con 600 consultas sobre 240 pasajes; SciFact con 300 consultas sobre una muestra de 2000 resúmenes de un corpus de 5183, por lo que los puntajes no son comparables con leaderboards; textos truncados a 512 tokens; solo medido en inglés.

## Requisitos de hardware
- VRAM/RAM estimada: el repo de 6 bits ocupa 273 MB; la memoria de inferencia depende del tamaño de lote y de los embeddings generados, no se especifica un valor concreto.
- GPU recomendadas: Apple Silicon (chips M-series) mediante MLX; no se documentan requisitos para NVIDIA/AMD.
- Cabe en GPU de consumidor: sí, en Apple Silicon; no hay datos de ejecución en GPU NVIDIA o AMD.
- Despliegue: librería mlx-embeddings (pip install mlx-embeddings) con tokenizador de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UAE-Large-V1 original | 1,34 GB | 512 tokens | XQuAD en 96,4; SciFact 82,0 | MIT | Hugging Face |
| UAE-Large-V1 MLX 8-bit | 356 MB | 512 tokens | XQuAD en 96,4; SciFact 82,2 | MIT | Hugging Face |
| UAE-Large-V1 MLX 6-bit | 273 MB | 512 tokens | XQuAD en 96,3; SciFact 82,3 | MIT | Hugging Face |
No se dispone de comparativas con otras familias de embeddings (p. ej. E5) en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica como modelo generativo, aunque puede devolver recuperaciones irrelevantes si los embeddings se comparan mal.
- Limitaciones de idioma: solo inglés; la model card indica que solo se midió en inglés.
- Limitación de contexto: textos truncados a 512 tokens.
- Restricciones de licencia: MIT, misma que el modelo original; uso comercial permitido siempre que se respete la atribución.
- Uso del token CLS obligatorio: no usar `text_embeds` de la librería, porque aplica mean-pooling y degrada la representación.
- Conversión comunitaria no afiliada a los autores originales; el recuento de parámetros está sin verificar, no se infiere del tamaño de pesos.
- Las métricas de SciFact provienen de una muestra reducida y no son comparables con leaderboards.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/UAE-Large-V1-mlx-6bit
- Modelo base: https://huggingface.co/WhereIsAI/UAE-Large-V1
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Versión 8-bit: https://huggingface.co/Tiendat88/UAE-Large-V1-mlx-8bit
