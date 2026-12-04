# Shokou1/looped-qwen4-35b-3x-q3

## Resumen

Looped Qwen4-35B-A3B · 3× UD-Q3_K_XL es un experimento de investigación publicado por el usuario Shokou1 que aplica un parche de runtime sobre llama.cpp para ejecutar un bloque intermedio del modelo Qwen4-35B-A3B (capas 20 a 23, indexadas desde cero) tres veces en total. No se trata de un modelo nuevo con pesos propios: los pesos permanecen congelados y son los del GGUF original UD-Q3_K_XL de Unsloth, mientras que el parche añade pasadas adicionales sobre el mismo bloque compartiendo los parámetros pero manteniendo cachés de atención y estados recurrentes independientes por pasada. El grafo resultante ejecuta 48 pasos de capa aunque solo almacena 40 capas de parámetros.

La propuesta se enmarca en la línea de investigación de los looped transformers, donde reutilizar un subconjunto de capas puede aumentar la profundidad efectiva del cómputo sin incrementar el número de parámetros. El modelo base Qwen4-35B-A3B es una arquitectura Mixture-of-Experts de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, e incorpora mecanismos QSA (atención con caché de clave/valor e indexador) y Gated DeltaNet con estado recurrente y convolucional.

La relevancia de esta ficha es doble: por un lado documenta un experimento de arquitectura poco común en el ecosistema abierto; por otro, advierte de que el autor solo ha validado el arranque y la reutilización de caché mediante un smoke test, sin evaluación de calidad, throughput ni comportamiento en contexto largo. Es, por tanto, material de investigación y no una opción lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bloque intermedio repetido (looped transformer) sobre Qwen4-35B-A3B; parche de runtime en llama.cpp |
| Parámetros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parámetros activos | ~3B (MoE, según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible (el smoke test usa 1.024 tokens; el límite real del base no se especifica en la información) |
| Tipos de cuantización | UD-Q3_K_XL (Unsloth Dynamic Q3_K_XL); variantes publicadas en Q3 y Q4 con 2× y 3× pasadas |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT para el parche, scripts y documentación; pesos Qwen4 bajo Apache-2.0; llama.cpp bajo MIT |
| Formato de pesos | GGUF (llama.cpp), con bloque MTP auxiliar que el runtime omite al cargar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture-of-Experts de 35B parámetros totales con unos 3B activos por token, que combina mecanismos de atención QSA (con caché de clave/valor e indexador propios) y capas Gated DeltaNet con estado recurrente y convolucional. Sobre esa base, el parche de Shokou1 modifica el grafo de ejecución para que el bloque de cuatro capas en los índices 20 a 23 se ejecute tres veces, dando lugar a 48 pasos de capa frente a los 40 del modelo original. Cada pasada adicional dispone de su propia caché QSA de clave/valor e indexador, así como de su propio estado recurrente y convolucional de Gated DeltaNet, de modo que las pasadas no comparten estado interno aunque sí pesos.

No hay entrenamiento adicional: los pesos están congelados y el experimento es puramente de inferencia. El autor desactiva la decodificación especulativa MTP durante las pruebas y omite el bloque MTP auxiliar incluido en el GGUF Q3 al cargar. El paquete incluye el parche `llama-qwen4-loop.patch`, scripts de descarga, lanzadores, `verify.py` y `verify_matrix.py` para reproducir la comparación 1×/2×/3×, además de `evidence.json` y `variants.json` con revisiones fijadas y hashes. El consumo de memoria de las cachés crece con el número de pasadas: la caché QSA pasa de 25,00 MiB (1×) a 30,00 MiB (3×) y el estado GDN de 63,09 MiB a 75,66 MiB.

## Capacidades

- Generación de texto en inglés y chino, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y conocimiento general: el smoke test confirma respuestas correctas a preguntas factuales sencillas (capitales de países) en ambos idiomas.
- Reutilización de caché de prompt: el autor verifica que tras una petición en chino intercalada, la salida inglesa con caché reutilizada coincide token a token con la original.
- Inferencia local en GPU de consumo: el experimento está dimensionado para 24 GB de VRAM.
- Capacidades del modelo base no verificadas en este paquete: tool calling, agentes, matemáticas, código y visión no se evalúan en la información disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre looped transformers: el paquete permite reproducir la comparación 1×/2×/3× con `verify_matrix.py` y medir el efecto de repetir un bloque intermedio sobre calidad y latencia, gracias a que los pesos son los del base y el único cambio es el grafo de ejecución.
- Experimentos de profundidad efectiva en hardware de consumo: con 28,8 GiB en disco y un objetivo de 24 GB de VRAM, sirve para estudiar si aumentar pasos de capa compensa frente a usar un modelo mayor en una RTX 5090 Laptop u otra GPU de 24 GB.
- Validación de parches de runtime en llama.cpp: el repositorio incluye el parche contra una revisión fija (`59b7165`), Dockerfile y scripts de verificación, lo que lo hace útil como banco de pruebas para desarrolladores que quieran modificar el grafo de inferencia.
- Estudio de gestión de caché multi-pasada: al mantener cachés QSA y estados GDN separados por pasada, permite analizar el coste en memoria y la reutilización de caché en arquitecturas con estado recurrente.
- Reproducibilidad de experimentos: los ficheros `evidence.json` y `variants.json` con hashes y revisiones fijadas facilitan la replicación exacta en entornos de investigación.
- Pruebas de humo bilingües: útil para comprobar el arranque y la corrección básica de un despliegue llama.cpp con prompts en inglés y chino antes de invertir en evaluaciones más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta un smoke test con batch 1, contexto 1.024, CUDA 12.8 y una RTX 5090 Laptop de 24 GB, en el que las tres ejecuciones devolvieron las capitales esperadas (Tokio y Pekín) y las salidas inglesas codiciosas coincidieron token a token con y sin reutilización de caché. El propio autor indica que la calidad, el throughput y el comportamiento en contexto largo requieren evaluación separada.

| Configuración | Pasos de capa | Caché QSA KV + indexer (MiB) | Estado GDN (MiB) | Tokens de prompt en caché |
|---|---:|---:|---:|---:|
| 1× | 40 | 25,00 | 63,09 | 43 / 47 |
| 2× | 44 | 27,50 | 69,38 | 43 / 47 |
| 3× | 48 | 30,00 | 75,66 | 43 / 47 |

## Requisitos de hardware

- VRAM estimada: el paquete está orientado a 24 GB de VRAM; los pesos ocupan 28,8 GiB en disco y el runtime usa lecturas bajo demanda para el embedding por capa, colocando los búferes principales del modelo en la GPU.
- GPU recomendadas: RTX 5090 Laptop (24 GB) es la plataforma validada por el autor; por capacidad, cualquier GPU de 24 GB o más (RTX 4090, RTX 3090, A100, H100) debería poder alojar el conjunto, aunque no se ha verificado en la información disponible.
- GPU de consumo: sí, cabe en GPUs de consumo de 24 GB según el diseño del paquete, con la salvedad de que solo se ha probado en una RTX 5090 Laptop.
- Despliegue: llama.cpp con el parche aplicado sobre la revisión `59b716523f1ba73be12a9f0f51eb4c072b7fa523`, compilado mediante el Dockerfile incluido; requiere Python 3.11+, Git y Docker con acceso a GPU NVIDIA. El objetivo por defecto es SM 120.
- Latencia y throughput: no disponibles; el autor no reporta métricas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3× Q3 (este) | 35B totales, ~3B activos | No disponible | MoE con bloque 20-23 repetido 3× sobre llama.cpp | MIT (parche) + Apache-2.0 (pesos) | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | MoE estándar | Apache-2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B GGUF UD-Q3_K_XL (Unsloth) | 35B totales, ~3B activos | No disponible | MoE cuantizado estándar | Apache-2.0 | Hugging Face (unsloth) |
| Variantes 2× y 3× en Q4 del mismo autor | 35B totales, ~3B activos | No disponible | Mismo parche con cuantización Q4 | MIT (parche) + Apache-2.0 (pesos) | Hugging Face (Shokou1) |

## Limitaciones y advertencias

- Proyecto de investigación sin evaluación de calidad: el único test publicado es un smoke test con dos preguntas factuales; no hay benchmarks de razonamiento, código, matemáticas ni contexto largo.
- Sin métricas de rendimiento: no se reportan latencia ni throughput, por lo que no puede dimensionarse para producción.
- Repetir capas sin reentrenamiento puede degradar la coherencia: el parche reutiliza pesos congelados pensados para una sola pasada por el bloque, de modo que el comportamiento cualitativo es incierto.
- Contexto limitado en las pruebas: el smoke test usa 1.024 tokens; no se ha validado el comportamiento con contextos largos ni con la ventana completa del modelo base.
- Idiomas restringidos a inglés y chino según la model card; no se declara soporte de castellano.
- Dependencia de una revisión concreta de llama.cpp y de un parche: actualizar el upstream puede romper la compilación; el autor fija el commit `59b7165` y ofrece hashes en `variants.json`.
- Decodificación especulativa MTP desactivada y bloque MTP del GGUF omitido al cargar, lo que renuncia a una posible aceleración.
- Riesgo de alucinación inherente al modelo base, no mitigado ni evaluado en este paquete.
- Sesgos del modelo base no documentados en la información disponible.
- Licencia: el parche y scripts son MIT, pero los pesos descargados por separado siguen Apache-2.0; el uso comercial debe respetar ambas. Es un proyecto comunitario independiente, no afiliado a Qwen ni a Unsloth.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- Variante 2× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 3× Q4: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2× Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF original UD-Q3_K_XL de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/3ef64303abd0e81681d257437fc35d1ab0d49519
- Repositorio llama.cpp (commit fijado): https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Ficheros de evidencia y variantes: `evidence.json` y `variants.json` en el repositorio del modelo
- Scripts de verificación: `verify.py` y `verify_matrix.py` en el repositorio del modelo
