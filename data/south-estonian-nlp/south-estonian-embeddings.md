# south-estonian-nlp/south-estonian-embeddings

## Resumen

South Estonian embeddings es un modelo de embeddings textuales desarrollado por south-estonian-nlp, un proyecto centrado en el procesamiento del estonio meridional (Võro, Seto y Mulgi). Se trata de un ajuste fino de MongoDB/voyage-4-nano, un modelo de 340 millones de parámetros y 693 MB construido sobre Qwen 3, que transforma texto en vectores de 2.048 dimensiones para tareas de búsqueda semántica, traducción y agrupación por temas.

Su relevancia radica en que cubre idiomas con recursos muy limitados, como Võro, Seto y Mulgi, donde los modelos multilingües generalistas rinden mal. Según la model card, supera a Voyage 4 Nano y a Voyage 4 Large en tareas de búsqueda y emparejamiento de oraciones en estas variedades, manteniendo un buen rendimiento en estonio y en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (embeddings, derivado de voyage-4-nano sobre Qwen 3) |
| Parámetros totales | 346.451.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrenado y evaluado sobre los primeros 256 tokens) |
| Tipos de cuantización | no disponible (pesos safetensors; cuantización vía sentence-transformers/text-embeddings-inference) |
| Idiomas soportados | vro (Võro), et (estonio), en (inglés); incluye Seto y Mulgi |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

Dimensiones de los vectores: 2.048, reducibles a 1.024, 512 o 256 mediante `truncate_dim`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Voyage 4 Nano (MongoDB), que a su vez se construye sobre Qwen 3 (Alibaba Cloud). Los pesos finales publicados son la media de los checkpoints en los pasos 1.000, 1.250 y 1.500, tras 1.500 pasos de entrenamiento con 96 pares por paso sobre un total de 144.000 pares distribuidos en siete tareas: traducciones, preguntas, resúmenes, afirmaciones verdaderas y falsas, temas, significados de palabras y sinónimos.

Parte de los pares se mantuvo anclada al modelo original para conservar sus capacidades en estonio e inglés. Los datos proceden de periódicos, Wikipedia, ficción, folclore, páginas web y diccionarios; las preguntas, resúmenes, afirmaciones y etiquetas de tema fueron redactadas mayoritariamente por un modelo de lenguaje. Se excluyeron fuentes no comerciales, aunque muchos textos carecen de licencia declarada. El modelo usa `encode_query` para preguntas y términos de búsqueda, y `encode_document` para el resto.

## Capacidades

- Generación de embeddings de 2.048 dimensiones para búsqueda semántica y similitud entre oraciones.
- Emparejamiento de oraciones entre Võro/Seto/Mulgi y sus traducciones al estonio y al inglés.
- Búsqueda de respuestas: empareja una pregunta con el pasaje que la responde.
- Agrupación (clustering) de textos por tema.
- Búsqueda por tema en corpus en Võro y en estonio.
- Evaluación de afirmaciones verdaderas frente a falsas.
- Recorte de dimensionalidad a 1.024, 512 o 256.
- Integración con `sentence-transformers` (con `trust_remote_code=True`), con South Estonian NLTK (desde la versión 0.2.0) y con Text Embeddings Inference (endpoints compatibles).

## Casos de uso

- Búsqueda semántica en corpus de Võro, Seto y Mulgi: indexar textos y lanzar consultas en estonio para recuperar pasajes relevantes, aprovechando las tasas de primer acierto de la model card (81,8 % en pregunta-pasaje y 68,6 % en búsqueda temática en Võro).
- Recuperación de textos para investigación lingüística: localizar entradas de diccionario, fragmentos de folclore o artículos por significado en lugar de por coincidencia léxica.
- Búsqueda de traducciones: emparejar oraciones en Võro/Seto/Mulgi con sus traducciones al estonio o al inglés (97,9 % y 97,6 % de primer acierto).
- Agrupación temática de colecciones: clusterizar periódicos, páginas web o textos de ficción en Võro u otros idiomas para explorar temas (V-measure de 36,8).
- Sistemas de recuperación aumentada (RAG) para entornos de bajos recursos: usar el modelo como embebedor en pipelines de búsqueda de documentos por párrafos, dado su límite de 256 tokens.
- Verificación de afirmaciones: comparar una declaración con textos fuente y discriminar afirmaciones verdaderas de falsas (88,6 % de acierto).
- Búsqueda bilingüe Võro-estonio: consultar en estonio documentos en Võro (77,9 nDCG@10 en búsqueda temática en estonio).

## Benchmarks y rendimiento

Resultados de la model card (medias sobre Võro, Seto y Mulgi, en porcentaje):

| Test | Este modelo | Recortado a 512 | Voyage 4 Nano | Voyage 4 Large |
|---|---:|---:|---:|---:|
| Oración a su traducción al estonio, primer acierto | 97,9 | 97,6 | 85,8 | 94,3 |
| Oración a su traducción al inglés, primer acierto | 97,6 | 97,3 | 83,6 | 92,4 |
| Pregunta al pasaje que la responde, primer acierto | 81,8 | 77,4 | 52,1 | 63,8 |
| Resumen en estonio a su pasaje, primer acierto | 93,1 | 91,7 | 77,2 | 86,4 |
| Afirmación verdadera más cerca que una falsa | 88,6 | 88,1 | 73,9 | 72,7 |
| Agrupación por tema (V-measure) | 36,8 | 35,4 | 24,0 | 28,6 |
| Búsqueda por tema en textos en Võro (nDCG@10) | 68,6 | 65,4 | 54,2 | 64,1 |
| Búsqueda por tema en textos en estonio (nDCG@10) | 77,9 | 74,2 | 76,4 | 86,2 |

Advertencias de la model card: la mayoría de las preguntas, resúmenes y afirmaciones fueron generadas por un modelo de lenguaje (como en los datos de entrenamiento) y muchas traducciones al estonio meridional son automáticas; los checkpoints finales se eligieron con estas pruebas. La búsqueda temática tiene solo 32 consultas juzgadas por un modelo de lenguaje.

## Requisitos de hardware

- Tamaño del repo: 0,7 GB (pesos de 346 millones de parámetros en safetensors), ejecutable en CPU y en GPU de consumo.
- VRAM estimada: aproximadamente 1,4-1,8 GB en fp16/bf16; en torno a 0,7-1 GB en fp8 o cuantización de 8 bits (estimación orientativa; no publicada).
- GPUs recomendadas: cualquier GPU con al menos 2 GB de VRAM (RTX 3060, RTX 4090, A100, H100), así como ejecución en CPU para inferencia por lotes moderados.
- Despliegue: `sentence-transformers`, Text Embeddings Inference (endpoints compatibles), `south-estonian-nltk` 0.2.0 o superiores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto de embeddings | Rendimiento en Võro/Seto/Mulgi | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| South Estonian embeddings | 346 M | 256 tokens | Mejor en la mayoría de pruebas según la model card | Apache-2.0 | Hugging Face |
| Voyage 4 Nano (modelo base) | 340 M | 256 tokens | 52,1-85,8 % en primer acierto | Apache-2.0 (según la model card) | Hugging Face (MongoDB/voyage-4-nano) |
| Voyage 4 Large | no disponible | 256 tokens | Mejor en búsqueda temática en estonio (86,2 nDCG@10), peor en tareas de Võro/Seto/Mulgi | no disponible | no disponible |
| Qwen 3 (base) | no disponible (familia) | no disponible | no aplica como modelo de embeddings | Apache-2.0 (Qwen 3) | Hugging Face |

## Limitaciones y advertencias

- No mezclar los vectores con los de modelos Voyage 4; hay que reindexar los textos con este modelo.
- Las palabras sueltas funcionan mucho peor que las oraciones: solo el 11 % de las palabras que difieren de su traducción al estonio encuentran esa traducción entre las diez primeras.
- Límite de 256 tokens: es necesario dividir los textos largos en párrafos.
- No se probaron las variedades Tartu, Lutsi, Leivu ni Kraasna.
- Voyage 4 Large es claramente superior en búsqueda temática en estonio.
- Riesgo de sesgo por la composición de los datos (periódicos, Wikipedia, folclore, diccionarios); muchos textos carecen de licencia declarada, aunque se excluyeron fuentes no comerciales.
- La evaluación puede ser optimista: preguntas, resúmenes y afirmaciones generadas por un modelo de lenguaje y elección de checkpoints con las mismas pruebas.
- Riesgo de alucinación: no disponible explícitamente; el modelo produce representaciones, no texto, pero puede devolver emparejamientos erróneos en corpus ruidosos o en palabras sueltas.
- Licencia Apache-2.0 con obligaciones de NOTICE (hereda de Voyage 4 Nano y de Qwen 3).

## Enlaces

- Hugging Face: https://huggingface.co/south-estonian-nlp/south-estonian-embeddings
- Modelo base: https://huggingface.co/MongoDB/voyage-4-nano
- Repositorio South Estonian NLTK: https://github.com/south-estonian-nlp/south-estonian-nltk
- Cita (BibTeX): Pala, Leo-Martin (2026), South Estonian Embeddings, https://huggingface.co/south-estonian-nlp/south-estonian-embeddings
