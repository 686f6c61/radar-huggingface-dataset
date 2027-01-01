# Tiendat88/bekko-embedding-v1-a25m-mlx-6bit

## Resumen

`Tiendat88/bekko-embedding-v1-a25m-mlx-6bit` es una conversión comunitaria a cuantización de 6 bits en formato MLX del modelo de embeddings `hotchpotch/bekko-embedding-v1-a25m`. Está pensada para ejecutar búsqueda semántica en Apple Silicon (chips M1, M2, M3, M4) mediante la librería `mlx-embeddings`, sin depender de CUDA ni de entornos GPU tradicionales.

El modelo base emplea una arquitectura ModernBERT orientada a generar representaciones vectoriales de frases (pipeline `sentence-similarity`), con soporte multilingüe según los metadatos declarados. La versión cuantizada ocupa 108 MB en disco (frente a los 493 MB del original), manteniendo una puntuación nDCG@10 en XQuAD en de 97,2 y en SciFact de 79,3, frente a 97,3 y 79,5 del modelo original respectivamente.

Su relevancia radica en que permite desplegar un sistema de recuperación semántica local en portátiles y equipos Mac sin conexión, con una pérdida de calidad mínima (coseno de 0,9937 respecto al original) y un tamaño de pesos muy reducido. No obstante, se trata de una conversión no oficial, con 0 descargas y 0 likes en el momento de la consulta, por lo que debe evaluarse con cautela antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, según los tags del repositorio) |
| Parametros totales | no disponible (el recuento sin verificar no permite inferir tamaño; la referencia "a25m" sugiere aproximadamente 25 millones, pero no se confirma en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible oficialmente; la model card trunca los textos a 512 tokens en sus evaluaciones |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica también una versión de 8 bits |
| Idiomas soportados | multilingüe (los metadatos indican "multilingual"; los benchmarks solo miden inglés) |
| Licencia | MIT (heredada del modelo original) |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

La versión cuantizada se apoya en `hotchpotch/bekko-embedding-v1-a25m`, un modelo de embeddings etiquetado con arquitectura ModernBERT. ModernBERT es un encoder de tipo transformer que combina atención optimizada con rotatory positional embeddings (RoPE) y alternancia entre capas de atención local y global, diseñada para mayor eficiencia computacional.

El autor de esta conversión solo documenta el proceso de cuantización a 6 bits para MLX; los detalles originales de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO, técnicas de pooling) remiten a la model card del modelo base `hotchpotch/bekko-embedding-v1-a25m`, no incluida en la información disponible. La librería `mlx-embeddings` ya aplica el pooling por media de tokens encima de `last_hidden_state` y normaliza los vectores L2, según el ejemplo de uso publicado.

## Capacidades

- Generación de embeddings de texto para tareas de similitud de frases y recuperación semántica.
- Búsqueda semántica local sobre Apple Silicon (macOS) mediante `mlx-embeddings`.
- Normalización L2 y pooling por media de tokens integrados en la librería de uso.
- Procesamiento multilingüe según los metadatos, aunque la validación publicada se restringe a inglés.
- Soporte de textos de hasta 512 tokens en los flujos de evaluación del autor.
- No se documentan capacidades de tool calling, razonamiento agente, visión, audio ni modo thinking.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y guías en vectores de 6 bits y consultar por lenguaje natural con baja latencia en un Mac portátil, aprovechando el tamaño reducido (108 MB).
- Recuperación RAG local para asistentes personales: asociar preguntas del usuario a fragmentos de una base documental privada sin enviar datos a la nube, gracias a la ejecución local en MLX.
- Deduplicación de contenidos: comparar embeddings de artículos o tickets para detectar duplicados y variantes semánticas mediante similitud coseno.
- Clasificación por similitud de cero disparos: asociar consultas a un conjunto de etiquetas predefinidas midiendo la distancia entre embeddings de la consulta y los de cada etiqueta.
- Sistemas de búsqueda en aplicaciones de escritorio: integrar en apps nativas de macOS mediante la librería `mlx-embeddings` sin empaquetar dependencias CUDA.
- Clustering de textos cortos: agrupar reseñas, correos o mensajes por similitud vectorial en pipelines de análisis exploratorio ejecutados íntegramente en local.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 493 MB | 97,3 | 79,5 | — |
| 8-bit (MLX) | 139 MB | 97,2 | 79,4 | 0,9996 |
| 6-bit (MLX) | 108 MB | 97,2 | 79,3 | 0,9937 |

Condiciones declaradas por el autor: XQuAD en consta de 600 consultas sobre 240 documentos; SciFact de 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. El corpus reducido eleva las puntuaciones respecto a evaluaciones sobre el conjunto completo, por lo que estos resultados no son comparables con rankings públicos. Los textos se truncan a 512 tokens y solo se midió inglés.

## Requisitos de hardware

- VRAM estimada: los pesos de 6 bits ocupan 108 MB en disco, por lo que el consumo de memoria unificada en Apple Silicon será del orden de unos cientos de MB incluyendo activaciones y tokenizador (no disponible un dato oficial medido).
- GPU recomendadas: cualquier Mac con chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible con CUDA/CPU estándar sin reconvertir.
- Cabida en GPU de consumo: sí en Apple Silicon; la naturaleza MLX excluye su uso directo en GPUs NVIDIA/AMD sin conversión de formato.
- Opciones de despliegue: `mlx-embeddings` (librería oficial recomendada en la model card) sobre MLX; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tiendat88/bekko-embedding-v1-a25m-mlx-6bit | 108 MB | no disponible (evaluado a 512 tokens) | MIT | MLX (Apple Silicon) | Conversión comunitaria, 0 descargas |
| Tiendat88/bekko-embedding-v1-a25m-mlx-8bit | 139 MB | no disponible | MIT | MLX | Mejor fidelidad (coseno 0,9996) |
| hotchpotch/bekko-embedding-v1-a25m | 493 MB | no disponible | MIT | Formato original | Modelo de referencia |
| No disponibles | — | — | — | — | No se citan otras alternativas en la información proporcionada |

## Limitaciones y advertencias

- Conversión no oficial: no está respaldada por los autores originales y no se han publicado métricas de robustez frente a dominios distintos a XQuAD y SciFact.
- Evaluación limitada: los benchmarks solo cubren inglés y corpus reducidos; no hay datos de rendimiento en idiomas distintos del inglés pese a la etiqueta multilingüe.
- Truncamiento a 512 tokens: los textos más largos se recortan en los flujos documentados, lo que puede degradar la recuperación sobre documentos extensos.
- Riesgo de alucinación: no aplica en sentido generativo (es un modelo de embeddings), pero la similitud coseno puede producir falsos positivos en dominios muy específicos.
- Sesgos conocidos: no documentados en la información disponible; deben consultarse en la model card del modelo original.
- Licencia MIT: permite uso comercial y modificación, siempre que se conserve el aviso de copyright.
- Poca señal de uso comunitario: 0 descargas y 0 likes en el momento de la consulta, por lo que la fiabilidad a largo plazo del repositorio es incierta.
- Dependencia del ecosistema MLX: solo es directamente ejecutable en Apple Silicon; usarlo en otros entornos exige reconvertir desde el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/bekko-embedding-v1-a25m-mlx-6bit
- Modelo base original: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Versión 8-bit: https://huggingface.co/Tiendat88/bekko-embedding-v1-a25m-mlx-8bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
