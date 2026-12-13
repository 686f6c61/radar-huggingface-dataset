# pdasilem/bekko-embedding-v1-a8m-GGUF

## Resumen

bekko-embedding-v1-a8m-GGUF es la conversión a formato GGUF del modelo de embeddings hotchpotch/bekko-embedding-v1-a8m, publicada por el usuario pdasilem. Se trata de un modelo de representación de frases (sentence-similarity / feature-extraction) de arquitectura ModernBERT con 105.975.168 parámetros y una dimensión de embedding de 384. Su propósito es generar vectores densos L2-normalizados que permitan calcular similitud semántica entre textos, alimentar índices vectoriales de búsqueda y construir sistemas de recuperación aumentada (RAG).

La relevancia de esta publicación concreta es práctica: al estar en formato GGUF, el modelo puede ejecutarse en llama.cpp y en herramientas compatibles, lo que facilita su despliegue en entornos sin GPU dedicada o con recursos limitados. El repositorio ocupa aproximadamente 0,1 GB e incluye un único fichero cuantizado en Q8_0 de unos 127 MB.

Conviene señalar que se trata de una cuantización de un modelo de terceros, no de un modelo original, y que el autor no aporta resultados de evaluación propios. La ficha describe, por tanto, las características declaradas en la model card y las implicaciones técnicas de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (etiqueta `modern-bert` en el GGUF) |
| Parametros totales | 105.975.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico fichero publicado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Dimension de embedding | 384 |
| Pooling | mean pooling sobre el ultimo estado oculto, con normalizacion L2 |
| Tokenizador | BPE, pre-tokenizador `mmbert`, esquema Metaspace `always`; ids identicos al tokenizador Hugging Face del modelo fuente |
| Revision del modelo fuente | `c721113d59a1d91b447450324f51c4b3332c924a` |
| Herramienta de conversion | `convert_hf_to_gguf.py` de llama.cpp b13235 (2026-12-13) |
| Requisito de runtime | llama.cpp de 2026-11-25 o posterior |
| Tamano del fichero | 127.474.240 bytes |
| SHA-256 | `2561fd9908647ce4bc1dd9084d9bc8e2a18499bd67a0892a35a2387d22a99d19` |

## Arquitectura y entrenamiento

El modelo subyacente emplea una arquitectura ModernBERT, una evolución del transformer encoder de BERT que incorpora mejoras de eficiencia como atención con rotaciones posicionales y capas optimizadas para secuencias largas. En este caso el modelo produce representaciones de 384 dimensiones, lo que lo sitúa en la gama compacta de modelos de embeddings, adecuada para indexar grandes volúmenes de documentos con un coste de almacenamiento reducido.

El procedimiento de inferencia declarado es determinista y sencillo: se calcula la media del último estado oculto sobre todos los tokens y se normaliza el vector resultante con L2. No se aplica ningún prefijo diferenciado para consultas ni para documentos, lo que simplifica la integración en pipelines de recuperación. La model card no detalla el corpus de entrenamiento, el número de tokens utilizados, ni si hubo fases de ajuste con datos de pares o triples; esa información corresponde al modelo fuente y no se reproduce en esta conversión.

La conversión a GGUF se realizó con la herramienta oficial de llama.cpp y una cuantización Q8_0, que mantiene los pesos en 8 bits. Al tratarse de un encoder de 106 millones de parámetros, el impacto de la cuantización en la calidad de los embeddings debería ser limitado, aunque no se aportan métricas que lo verifiquen.

## Capacidades

- Generación de embeddings de frase de 384 dimensiones, L2-normalizados, aptos para similitud coseno.
- Extracción de características (`feature-extraction`) para tareas de clasificación y clustering sobre representaciones.
- Búsqueda semántica y recuperación de documentos mediante índices vectoriales.
- Cálculo de similitud entre pares de textos (pipeline `sentence-similarity`).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no es una capacidad de este modelo; es un encoder, no un generador.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica en documentación interna: se indexan los fragmentos con vectores de 384 dimensiones y se recuperan los más próximos a la consulta mediante similitud coseno; el tamaño compacto del índice reduce costes de memoria frente a embeddings de 768 o 1024 dimensiones.
- RAG sobre bases de conocimiento: el modelo actúa como recuperador en un pipeline que alimenta a un LLM generador; la ausencia de prefijos distintos para consulta y documento simplifica la implementación.
- Deduplicación de contenidos: se calculan embeddings de artículos o registros y se agrupan los que superan un umbral de similitud, útil para limpiar corpus de entrenamiento o catálogos.
- Clustering y etiquetado temático: los vectores sirven de entrada a algoritmos como k-means para agrupar tickets de soporte, reseñas o noticias por temática.
- Filtrado de candidatos en sistemas de recomendación: se comparan perfiles o descripciones con ítems mediante similitud semántica como primera fase de un ranking.
- Despliegue en CPU o entornos edge: al estar en GGUF Q8_0 y ocupar unos 127 MB, puede ejecutarse con llama.cpp en máquinas sin GPU, lo que encaja en servicios de recuperación de bajo coste o en dispositivos con recursos restringidos.
- Detección de similitud en moderación o control de calidad: comparación de respuestas generadas contra respuestas de referencia para detectar duplicados o desviaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas de MTEB, recuperación ni similitud, ni comparaciones con el modelo fuente en precisión original.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,5 GB con Q8_0; el fichero pesa 127 MB y el estado de activación para secuencias cortas es reducido.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060 o GPUs integradas sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo con soporte CUDA o Metal.
- Ejecución en CPU: viable con llama.cpp; el modelo es lo bastante pequeño para obtener latencias bajas en CPU moderna.
- Opciones de despliegue: llama.cpp (versión de 2026-11-25 o posterior), y herramientas que embeben llama.cpp. El uso con vLLM, TGI u Ollama no está confirmado en la información disponible.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y de la longitud de las secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto | Formato | Licencia |
|---|---|---|---|---|---|
| bekko-embedding-v1-a8m-GGUF (esta ficha) | 105.975.168 | 384 | no disponible | GGUF Q8_0 | MIT |
| hotchpotch/bekko-embedding-v1-a8m (fuente) | 105.975.168 | 384 | no disponible | safetensors (presumible) | MIT |
| Alternativas de embeddings compactos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling.
- No se han publicado evaluaciones de calidad de los embeddings tras la cuantización Q8_0; la fidelidad respecto al modelo fuente no está verificada con métricas.
- La longitud máxima de contexto no se declara en la model card; secuencias largas pueden truncarse o degradar la representación.
- Los idiomas soportados no están documentados; no se debe asumir multilingüismo sin validación previa.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo fuente, que no se detalla.
- Riesgo de falsos positivos en similitud cuando los textos comparten vocabulario pero difieren en significado; conviene calibrar umbrales con datos propios.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo fuente y citar adecuadamente a hotchpotch y a pdasilem.
- Requiere una versión reciente de llama.cpp (2026-11-25 o posterior); versiones antiguas pueden no cargar el fichero correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pdasilem/bekko-embedding-v1-a8m-GGUF
- Modelo fuente: https://huggingface.co/hotchpotch/bekko-embedding-v1-a8m
- Herramienta de conversión (llama.cpp): https://github.com/ggml-org/llama.cpp
