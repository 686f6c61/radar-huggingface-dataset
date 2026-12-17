# schukka271/nomic-li-ft

## Resumen

`nomic-li-ft` es un modelo de embeddings de texto desarrollado por Saumil Harsha Chukka (usuario `schukka271`) como parte de un proyecto final del curso COMS 4705. Se trata de un ajuste fino de `nomic-ai/nomic-embed-text-v1.5` orientado a una tarea vertical muy concreta: recuperar dispositivos predicado (predicate devices) para solicitudes FDA 510(k), es decir, dado el resumen de un nuevo dispositivo médico, ordenar resúmenes 510(k) anteriores que podrían citarse como predicados regulatorios.

El modelo combina embeddings densos con una cabeza de interacción tardía (late-interaction) de 128 dimensiones por token, lo que permite puntuaciones MaxSim además de similitud coseno clásica. Con 136,7 millones de parámetros y una ventana de 1.024 tokens durante el entrenamiento, está pensado para pipelines de búsqueda regulatoria en inglés, no para generación de texto.

Su relevancia es acotada pero clara: demuestra cómo un embedder generalista de 137 M puede especializarse con datos de dominio (pares sujeto-predicado extraídos de resúmenes 510(k) públicos de 2010-2023) para una tarea de retrieval jurídico-regulatoria. No forma parte del ensemble final del informe asociado y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder `nomic_bert` (base: nomic-embed-text-v1.5), con cabeza densa y cabeza de late-interaction de 128 dimensiones por token |
| Parametros totales | 136.731.648 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (más `li_head.pt` para la cabeza de late-interaction) |

## Arquitectura y entrenamiento

El modelo parte de `nomic-ai/nomic-embed-text-v1.5`, un encoder tipo BERT de 137 M de parámetros con soporte de prefijos de tarea y ventana de 8.192 tokens en su versión original. Sobre esa base, el ajuste fino añade una cabeza de late-interaction de 128 dimensiones por token (`li_head.pt`) que produce representaciones multi-vector que se puntúan con MaxSim, además de la representación densa clásica.

El entrenamiento usa pérdida InfoNCE aplicada simultáneamente sobre las puntuaciones densa, MaxSim y promedio de ambas, con un hard negative TF-IDF por par, enmascaramiento de falsos negativos y secuencias de 1.024 tokens. Se entrenó durante 3 épocas, conservando la época 2. Los datos son pares (dispositivo sujeto, predicado citado) extraídos de resúmenes 510(k) públicos autorizados entre 2010 y 2023; la selección de modelo se hizo sobre 2024 (dev) y el test sobre 2025-26. La carga requiere `trust_remote_code=True` porque se incluyen los ficheros de modelado de Nomic.

## Capacidades

- Generación de embeddings de texto para recuperación de información (feature-extraction), no generación de texto.
- Recuperación densa (similitud coseno sobre vector de frase) y recuperación por late-interaction (MaxSim sobre vectores por token de 128 dimensiones).
- Ranking de dispositivos predicado FDA 510(k) a partir de resúmenes regulatorios en inglés.
- Soporte de prefijos de tarea heredados de nomic-embed-text-v1.5 (por ejemplo, prefijos de búsqueda y documento).
- Procesamiento de entradas de hasta 1.024 tokens según la configuración de entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda de predicados regulatorios: dado el resumen de un nuevo 510(k), el modelo genera embeddings densos y multi-vector y recupera los resúmenes anteriores más similares para que el equipo regulatorio evalúe posibles predicados. Es el caso de uso para el que fue entrenado explícitamente.
- Asistencia en la redacción de solicitudes 510(k): integrado en una herramienta interna que sugiere dispositivos comparables antes de que el solicitante redacte la sección de equivalencia sustancial.
- Análisis de mercado regulatorio: agrupar y ordenar miles de resúmenes 510(k) por similitud para detectar familias de dispositivos y evolución de indicaciones de uso.
- Priorización de revisión en bases de datos internas: ordenar documentos regulatorios por relevancia frente a una consulta en lenguaje natural antes de la revisión humana.
- Construcción de índices vectoriales para búsqueda semántica sobre corpus 510(k): desplegable con `text-embeddings-inference` (el repo incluye la etiqueta `text-embeddings-inference` y `endpoints_compatible`).
- Evaluación comparativa de embedders en dominio médico-regulatorio: sirve como baseline especializado frente a embedders generalistas en experimentos de retrieval.
- Filtrado previo en pipelines de compliance: descartar candidatos poco relevantes antes de un análisis más costoso con LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las Tablas 1-2 del informe del proyecto (`docs/paper/final/report.pdf` en el repositorio de GitHub), pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,3-0,6 GB en fp16 para los 137 M de parámetros, más el overhead de activaciones y del índice vectorial; el repositorio ocupa 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; A100, H100 o L4 quedan sobredimensionadas para un solo modelo, pero son adecuadas para servir lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `sentence-transformers` (librería declarada), `text-embeddings-inference` (etiqueta del repo), endpoints compatibles de Hugging Face; requiere `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `schukka271/nomic-li-ft` | 136,7 M | 1.024 tokens (entrenamiento) | Retrieval 510(k) con dense + late-interaction | Apache 2.0 | Hugging Face, 0 descargas |
| `nomic-ai/nomic-embed-text-v1.5` | ~137 M | 8.192 tokens | Embeddings generalistas en inglés | Apache 2.0 | Hugging Face, ampliamente usado |
| `BAAI/bge-base-en-v1.5` | ~109 M | 512 tokens | Embeddings generalistas en inglés | MIT | Hugging Face, ampliamente usado |

El modelo ajustado hereda el tamaño y la licencia de su base, pero reduce la ventana efectiva a 1.024 tokens y restringe su rendimiento al dominio 510(k). Frente a `nomic-embed-text-v1.5` original, la ventaja esperada está en la tarea regulatoria específica; no hay datos numéricos en la información disponible para cuantificar la mejora.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con resúmenes 510(k) públicos de 2010-2023, hereda la distribución de ese corpus (tipos de dispositivo, vocabulario regulatorio y sesgos de los solicitantes).
- Riesgo de alucinación: no aplica directamente porque el modelo no genera texto; el riesgo se traslada al ranking, que puede priorizar predicados incorrectos si el corpus de entrenamiento no cubre la categoría del dispositivo.
- Limitaciones de contexto e idioma: ventana de 1.024 tokens en entrenamiento (los resúmenes 510(k) largos pueden truncarse) y soporte exclusivo de inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el modelo se entrenó con datos regulatorios públicos y su uso en producción regulatoria debe validarse con criterio humano.
- Caveats para producción: el autor indica que el modelo no forma parte del ensemble final del informe; el repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad. Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio. No se documentan cuantizaciones ni pruebas de robustez fuera del dominio 510(k).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schukka271/nomic-li-ft
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- Repositorio del proyecto (código, splits, informe): https://github.com/schukka28/predicate-data-pipeline
- Informe del proyecto: `docs/paper/final/report.pdf` dentro del repositorio anterior
