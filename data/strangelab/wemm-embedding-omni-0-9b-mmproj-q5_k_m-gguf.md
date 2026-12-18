# strangelab/WeMM-Embedding-Omni-0.9B-mmproj-Q5_K_M-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-mmproj-Q5_K_M-GGUF es un proyector de visión cuantizado a Q5_K_M para llama.cpp, publicado por el usuario strangelab, que permite dotar de búsqueda de imágenes al modelo multimodal de embeddings WeMM-Embedding-Omni 0.9B de Tencent. El artefacto sustituye el proyector F16 original de 205,0 MB por uno de 82,2 MB, reduciendo el tamaño total de la pareja modelo+proyector a 1.286,7 MB con el fichero de lenguaje Q6_K de Tencent o a 660,0 MB con el Q5_K_M de Xylolabs.

El modelo base es un encoder multimodal de 0,9B parámetros orientado a feature-extraction y recuperación imagen-texto. Este repositorio no contiene pesos de lenguaje: es únicamente el fichero mmproj que se carga junto a un GGUF de lenguaje compatible en llama.cpp. Su relevancia radica en que hace viable la búsqueda semántica de imágenes en local sobre hardware de consumo, con una pérdida mínima de precisión respecto al proyector F16.

La ficha se centra en el artefacto publicado (proyector Q5_K_M), pero describe el sistema completo WeMM-Embedding-Omni 0.9B tal como lo documenta el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) para llama.cpp sobre el modelo base WeMM-Embedding-Omni 0.9B; arquitectura interna del base no disponible |
| Parametros totales | 0,9B en el modelo base; parámetros del proyector no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q5_K_M (este repo); el base dispone de Q6_K (Tencent) y Q5_K_M (Xylolabs) |
| Idiomas soportados | No disponibles; las evaluaciones publicadas usan captions en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (mmproj) |
| Tamano del repo | 0,1 GB (82,2 MB de proyector) |
| Libreria | gguf / llama.cpp |
| Pipeline | feature-extraction |
| Modelo base | tencent/WeMM-Embedding-Omni-0.9B-GGUF |

## Arquitectura y entrenamiento

El artefacto es un proyector de visión (mmproj) cuantizado a Q5_K_M que se acopla a un modelo de lenguaje GGUF para construir el encoder multimodal WeMM-Embedding-Omni 0.9B. En llama.cpp, el proyector transforma las características visuales del encoder de imagen al espacio de embeddings del modelo de lenguaje, de modo que imágenes y textos quedan en un espacio vectorial comparable y se puede hacer recuperación cruzada imagen-texto y texto-imagen. La cuantización Q5_K_M reduce el proyector de 205,0 MB (F16) a 82,2 MB, un 59,9 % menos.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) ni sobre innovaciones técnicas del encoder visual. El autor del repositorio documenta únicamente el procedimiento de evaluación: índice de 500 fotos del split de test de Flickr8k y 2.500 captions humanas en inglés como consultas, ejecutado en un Apple M4 con llama.cpp b13368 y requiriendo un fichero de lenguaje separado.

## Capacidades

- Generación de embeddings multimodales para recuperación imagen-texto y texto-imagen.
- Búsqueda de imágenes por descripción textual (photo search) y búsqueda de captions a partir de una imagen (reverse search).
- Feature-extraction: produce vectores comparables entre modalidades para indexación y similitud coseno.
- Integración con llama.cpp mediante el fichero mmproj y un GGUF de lenguaje compatible.
- Ejecución local en hardware de consumo (validado en Apple M4).
- No es un modelo generativo: no produce texto ni responde preguntas; su salida son representaciones vectoriales.
- Soporte multilingüe: no disponible (solo se han evaluado captions en inglés).
- Tool calling, agentes y razonamiento multi-paso: no aplica a este artefacto.

## Casos de uso

- Búsqueda de fotos en una biblioteca personal: indexar un archivo local de imágenes con los embeddings del modelo y consultar en lenguaje natural; el sistema devuelve las fotos más similares. Adecuado porque el proyector Q5_K_M mantiene 2.438 aciertos en top-5 de 2.500 consultas, prácticamente idéntico al F16 (2.441).
- Recuperación inversa de captions: dada una imagen, localizar las descripciones asociadas en un corpus; el modelo alcanza 477 aciertos en primera posición de 500 fotos con el fichero de Tencent.
- Catálogo de productos en comercio electrónico: generar embeddings de imágenes de producto y de fichas textuales para búsqueda visual en tienda, con despliegue en servidor modesto gracias a los 660 MB totales de la pareja Xylolabs Q5_K_M + este proyector.
- Moderación y deduplicación de imágenes: detectar imágenes duplicadas o casi duplicadas comparando embeddings en un pipeline batch, sin necesidad de GPU dedicada.
- Sistemas de accesibilidad: convertir descripciones textuales en búsqueda sobre archivos fotográficos para usuarios con discapacidad visual, ejecutándose en local sin enviar imágenes a la nube.
- Prototipado de RAG multimodal: usar los embeddings como recuperador de imágenes en un pipeline RAG que luego pasa los resultados a un LLM; el proyector actúa como etapa de recuperación.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas para decidir entre F16 y Q5_K_M según el presupuesto de memoria y la tolerancia a cambios en el primer resultado (76 consultas de 2.500 cambian de primer resultado con Tencent).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Flickr8k, split de test, 500 fotos y 2.500 captions en inglés, Apple M4, llama.cpp b13368. Cada caption es una consulta; un acierto significa que su foto original aparece en primera posición o entre las cinco primeras. Las dos últimas columnas invierten la búsqueda: cuentan fotos cuyo caption emparejado aparece primero o entre los cinco primeros de 2.500.

| Pareja | Vision (MB) | Total (MB) | Foto 1a | Foto top-5 | Caption 1a | Caption top-5 |
|---|---:|---:|---:|---:|---:|---:|
| Tencent Q6_K + F16 | 205,0 | 1.409,5 | 2.129 | 2.441 | 473 | 495 |
| Tencent Q6_K + este Q5 | 82,2 | 1.286,7 | 2.115 | 2.438 | 477 | 495 |
| Xylolabs Q5_K_M + F16 | 205,0 | 782,8 | 2.117 | 2.442 | 476 | 496 |
| Xylolabs Q5_K_M + este Q5 | 82,2 | 660,0 | 2.112 | 2.437 | 476 | 496 |

Diferencia de top-1 al pasar de F16 a Q5_K_M: -0,56 puntos porcentuales con Tencent (IC 95 % de -1,16 a +0,00) y -0,20 puntos con Xylolabs (IC 95 % de -0,80 a +0,40). Con Tencent, Q5_K_M subió 19 fotos a primera posición y bajó 33; con Xylolabs, subió 26 y bajó 31. Los intervalos se obtuvieron remuestreando las 500 fotos 2.000 veces, manteniendo juntas las cinco captions de cada foto. El autor recomienda el fichero F16 si importa cada primer resultado.

## Requisitos de hardware

- VRAM/RAM para inferencia: el proyector ocupa 82,2 MB; la pareja completa requiere 1.286,7 MB con Tencent Q6_K o 660,0 MB con Xylolabs Q5_K_M. Cabe en cualquier equipo con más de 1,5 GB libres.
- GPU recomendadas: no se especifican; el autor valida en Apple M4 (CPU/GPU integrada). Cualquier GPU con soporte llama.cpp es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de 1,5 GB de memoria, incluidas integradas.
- Opciones de despliegue: llama.cpp (versión b13368 o superior recomendada por el autor); no se documentan otras (vLLM, Ollama, TGI no disponibles para este artefacto).
- Latencia y throughput: no disponibles. El autor no publica tiempos por consulta, solo recuentos de aciertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni 0.9B + proyector Q5_K_M (este) | 0,9B | No disponible | 2.115/2.500 top-1 foto (Tencent Q6_K) | Apache 2.0 | GGUF en HF |
| WeMM-Embedding-Omni 0.9B + proyector F16 | 0,9B | No disponible | 2.129/2.500 top-1 foto (Tencent Q6_K) | Apache 2.0 | GGUF en HF |
| WeMM-Embedding-Omni 0.9B + proyector Q5_K_M (Xylolabs Q5_K_M) | 0,9B | No disponible | 2.112/2.500 top-1 foto | Apache 2.0 | GGUF en HF |
| Otros modelos de embedding multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a las variantes del mismo modelo base documentadas en el repositorio; no se dispone de datos de modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- El repositorio contiene solo el proyector mmproj; es imprescindible descargar un fichero de lenguaje GGUF compatible (Tencent Q6_K o Xylolabs Q5_K_M) para que funcione.
- Los benchmarks son declarados por el autor y no están verificados; proceden de un único dominio (Flickr8k) y no garantizan el rendimiento en otros dominios.
- La cuantización Q5_K_M degrada ligeramente el top-1: -0,56 puntos con Tencent y -0,20 con Xylolabs; el autor recomienda F16 si cada primer resultado es crítico.
- Los intervalos de confianza cubren solo la variabilidad de la muestra de 500 fotos, no otros dominios ni idiomas.
- Solo se han evaluado captions en inglés; el soporte multilingüe no está documentado.
- No es un modelo generativo: no produce texto, no responde preguntas y no admite tool calling ni razonamiento multi-paso.
- Riesgo de sesgo y alucinación: no evaluado en la información disponible; al ser un modelo de recuperación, el riesgo se manifiesta como falsos positivos en la búsqueda.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia del modelo base y del fichero de lenguaje emparejado antes de desplegar.
- El recuento de parámetros (0,9B) corresponde al modelo base y no está verificado para este artefacto; no debe inferirse VRAM a partir de él.

## Enlaces

- Repositorio HF: https://huggingface.co/strangelab/WeMM-Embedding-Omni-0.9B-mmproj-Q5_K_M-GGUF
- Resultados de búsqueda en 500 fotos (sección del repo): https://huggingface.co/strangelab/WeMM-Embedding-Omni-0.9B-mmproj-Q5_K_M-GGUF#search-results-on-500-photos
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Dataset de evaluación: https://huggingface.co/datasets/jxie/flickr8k
- llama.cpp: https://github.com/ggml-org/llama.cpp
