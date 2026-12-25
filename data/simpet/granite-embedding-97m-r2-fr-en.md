# simpet/granite-embedding-97m-r2-fr-en

## Resumen
`simpet/granite-embedding-97m-r2-fr-en` es un modelo de embeddings de texto derivado de `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM (Apache 2.0), publicado por el usuario `simpet`. Se trata de un fine-tune/recorte con tres modificaciones concretas: la tabla de tokens se reduce de 180.000 a 100.319 piezas centradas en francés e inglés, los pesos se redondean a bytes con signo con una escala por fila, y la salida se orienta a extracción de características bilingüe fr/en.

El modelo conserva la arquitectura y el tamaño del original (67.003.871 parámetros en los tensores de pesos del Hub), pero su principal valor práctico es el ahorro de memoria y tamaño: el repositorio ocupa 0,1 GB gracias a la cuantización de 8 bits por fila. Resuelve el problema de desplegar embeddings multilingües ligeros en entornos con pocos recursos y corpus franco-ingleses.

Es relevante para desarrolladores que necesitan un encoder compacto para búsqueda semántica, clustering o RAG en francés e inglés, pero debe evaluarse con cautela: es un modelo de 0 descargas, de autor independiente y su formato de pesos no es compatible con librerías que esperan el diseño original de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (derivado de granite-embedding-97m-multilingual-r2); detalles internos no disponibles |
| Parametros totales | 67.003.871 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (bytes con signo, con una escala por fila, nombre `<name>.scale`) |
| Idiomas soportados | Francés (fr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom; no legible por librerías que esperan el layout original) |

## Arquitectura y entrenamiento
El modelo parte de `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM en el commit `d0638e6c9b1f30388df3fd3187951b547c422883`. El autor no ha reentrenado el modelo: ha aplicado dos transformaciones estructurales. Primero, recortó el vocabulario de 180.000 a 100.319 piezas, seleccionando tokens vistos al menos 3 veces en fragmentos de Wikipedia en francés e inglés, tokens de un carácter por debajo de U+2E80, emojis, signos ASCII, bytes y los tokens de inicio, fin y padding, y ajustando la tabla de embeddings a las mismas filas. Segundo, cuantizó todas las tablas de pesos a bytes con signo con una escala por fila.

El tokenizador deriva del tokenizador de GPT-OSS (OpenAI, Apache 2.0), igual que en el modelo original. No se dispone de información detallada sobre la arquitectura interna (número de capas, atención, dimensión de embeddings) ni sobre el entrenamiento concreto de este derivado; no hay datos que indiquen RLHF, DPO ni ajuste de instrucciones.

## Capacidades
- Extracción de características y generación de embeddings de texto (`feature-extraction`).
- Búsqueda semántica y recuperación de información en francés e inglés.
- Clustering, deduplicación y similitud de documentos bilingües.
- Base para sistemas RAG con corpus fr/en.
- Clasificación y ranking de pares texto-texto mediante similitud coseno.
- Modelo de tamaño reducido (0,1 GB en repositorio) apto para inferencia en CPU.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento.

## Casos de uso
- Búsqueda semántica bilingüe: indexar un corpus de documentación en francés e inglés y usar las representaciones vectoriales para recuperar documentos relevantes indiferentemente del idioma de la consulta.
- Deduplicación en catálogos en producción: comparar embeddings de fichas de producto o artículos para eliminar duplicados fr/en con un umbral de similitud coseno.
- Sistemas RAG ligeros: integrar el modelo como encoder de consulta y documento en pipelines de recuperación con presupuesto de memoria reducido, dado su tamaño de 0,1 GB.
- Clustering de tickets de soporte: agrupar incidencias en francés e inglés por tema sin necesidad de palabras clave, usando los vectores como entrada a KMeans o HDBSCAN.
- Clasificación de texto para moderación o etiquetado: entrenar un clasificador ligero sobre los embeddings congelados para categorías bilingües.
- Sistemas de recomendación de contenidos: calcular similitud entre usuarios y artículos (francés/inglés) a partir de embeddings para ranking inicial.
- Filtrado de corpus para entrenamiento: detectar documentos cercanos o redundantes antes de incorporarlos a un pipeline de preparación de datos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,1 GB de pesos en el repositorio (8 bits), más overhead de activaciones; apto para GPU con 1,5 GB o menos, incluso CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) o inferencia en CPU; para volúmenes altos de datos se recomienda A100, H100 o L40S con batches grandes.
- Cabe en GPU consumer: sí, con una memoria muy reducida (menos de 1 GB dedicada).
- Opciones de despliegue: inferencia en CPU o GPU, pero las librerías estándar que esperan el layout original de safetensors no leerán el fichero; se requiere cargar los tensores a mano y aplicar la escala por fila (`<name>.scale`).
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamaño de batch.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| simpet/granite-embedding-97m-r2-fr-en | 67,0 M (pesos) | no disponible | sin benchmarks | Apache-2.0 | Hub (0 descargas) |
| ibm-granite/granite-embedding-97m-multilingual-r2 | modelo base | no disponible | sin datos en la información | Apache-2.0 | Hub oficial IBM |
| E5-small / Multilingual-E5-small | no disponible | no disponible | no disponible | MIT / Apache-2.0 | Muy ampliamente desplegado |

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes: sin validación de la comunidad ni mantenimiento garantizado.
- Pérdida de vocabulario: la reducción de 180.000 a 100.319 tokens elimina cobertura multilingüe y de idiomas fuera de francés e inglés, y puede degradar la calidad en lenguajes con caracteres o scripts poco representados.
- Cuantización a 8 bits por fila: introduce error numérico en la inferencia; no se han publicado mediciones de impacto en similitud semántica.
- Incompatibilidad de carga: librerías que esperan el layout estándar (transformers, vLLM, TGI) no leen este checkpoint; requiere extracción manual de pesos y escalas.
- Riesgo de alucinación: no aplica como generador, pero los embeddings pueden producir similitudes erróneas en dominios fuera de su corpus de entrenamiento.
- Uso comercial: permitido por licencia Apache-2.0, sin restricciones adicionales conocidas; se recomienda revisar la licencia del modelo base IBM.
- Contexto máximo: no disponible; no se debe asumir una ventana larga para documentos extensos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/simpet/granite-embedding-97m-r2-fr-en
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Repositorio del autor: https://github.com/cephal-dev/cephal
- Commit de referencia: `d0638e6c9b1f30388df3fd3187951b547c422883`
