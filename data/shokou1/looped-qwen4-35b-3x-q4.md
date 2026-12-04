# Shokou1/looped-qwen4-35b-3x-q4

## Resumen

Looped Qwen4-35B-A3B · 3× Q4_K_M es un parche de ejecución para llama.cpp desarrollado por el usuario Shokou1 que modifica el grafo de inferencia del modelo Qwen/Qwen4-35B-A3B. En lugar de reentrenar o fusionar pesos, el parche hace que el bloque de capas intermedias 20 a 23 (indexadas desde cero) se ejecute tres veces en total, compartiendo los pesos originales pero manteniendo cachés de atención y estados recurrentes independientes para cada pasada. El resultado es un grafo que ejecuta 48 pasos de capa sobre los 40 niveles de parámetros originales.

El modelo base es un transformer con mezcla de expertos (MoE) de Qwen, con 35B de parámetros totales y 3B activos, licencia Apache-2.0 y capacidades multilingües limitadas a inglés y chino. La variante aquí descrita usa cuantización Q4_K_M y está pensada para inferencia local en GPU de consumo con 24 GB de VRAM, en concreto una RTX 5090 Laptop.

Se trata de un experimento de investigación, no de un modelo listo para producción: el autor solo documenta pruebas de humo (smoke tests) que verifican la correcta ejecución y reutilización de caché, y advierte explícitamente que la calidad, el rendimiento y el comportamiento en contexto largo requieren evaluación independiente. Es relevante ahora porque explora una técnica barata de aumentar la profundidad efectiva de un MoE sin tocar los pesos, un área activa de interés para la comunidad de inferencia local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), parcheado como transformer con bucle (looped transformer) en capas 20-23 |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (la prueba de humo usa 1.024 tokens) |
| Tipos de cuantizacion | Q4_K_M (variante de este repositorio); existen variantes Q3 y Q4 con 2 y 3 pasadas |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT para el parche, scripts y documentacion; pesos Qwen4 bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos de 35B parametros totales y 3B activos, con licencia Apache-2.0. El parche de Shokou1 no modifica los pesos: opera en tiempo de ejecucion sobre el grafo de llama.cpp. Concretamente, el bloque de cuatro capas en los indices 20 a 23 (desde cero) se ejecuta tres veces en total, de modo que el grafo completo ejecuta 48 pasos de capa mientras que los parametros almacenados siguen siendo los 40 niveles originales. Cada pasada adicional dispone de su propia cache de clave/valor QSA y de su propio indexador, asi como de un estado recurrente y de convolucion Gated DeltaNet independiente.

No hay entrenamiento adicional ni ajuste fino: los pesos permanecen congelados y la inferencia es solo de texto, con decodificacion especulativa MTP desactivada. La innovacion tecnica consiste en reutilizar pesos existentes para aumentar la profundidad efectiva del grafo mediante pasadas repetidas, manteniendo separadas las caches de atencion y los estados recurrentes para evitar contaminacion entre pasadas. El paquete incluye el parche de runtime, lanzadores, scripts de descarga y verificacion, y trazas de prueba. La descarga obtiene y verifica el GGUF Q4_K_M original de ggml-org/Qwen4-35B-A3B-GGUF en una revision fijada.

## Capacidades

- Generacion de texto en ingles y chino, segun los idiomas declarados del modelo base.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no evaluados en este parche).
- Inferencia local en llama.cpp con soporte de cache de prompt reutilizable (verificado en las pruebas de humo).
- Ejecucion con pesos congelados y solo texto; no se documentan capacidades de vision ni audio.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso mas alla de lo que herede el modelo base.
- No se documenta modo de razonamiento explicito (thinking mode) ni etiquetas think en este parche.

## Casos de uso

- Investigacion sobre profundidad efectiva en MoE: el parche permite estudiar si repetir capas intermedias mejora el razonamiento sin reentrenar, comparando las variantes 1x, 2x y 3x con el mismo conjunto de pesos.
- Inferencia local en GPU de consumo: con 24 GB de VRAM (RTX 5090 Laptop) y cuantizacion Q4_K_M, sirve para desplegar un MoE de 35B en un equipo personal para experimentacion.
- Reproduccion de experimentos de runtime: los scripts verify.py y verify_matrix.py permiten replicar la comparativa 1x/2x/3x y validar la reutilizacion de cache.
- Pruebas de cache y estados recurrentes: util para desarrolladores que quieran entender como interactuan las caches QSA y los estados Gated DeltaNet cuando se repiten capas.
- Prototipado de pipelines de generacion de texto en ingles y chino sobre llama.cpp, siempre que se acepte la falta de evaluacion de calidad.
- Base para comparativas de coste/rendimiento: medir el sobrecoste en memoria de las pasadas adicionales (de 25,00 a 30,00 MiB en cache QSA y de 63,09 a 75,66 MiB en estado GDN) frente al posible beneficio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo documenta una prueba de humo con batch 1, contexto de 1.024 tokens, CUDA 12.8 y una RTX 5090 Laptop de 24 GB: las tres ejecuciones (1x, 2x, 3x) dieron las capitales esperadas (Tokio y Pekin) y las salidas en ingles codiciosas coincidieron token a token tras reutilizar cache y tras una peticion intermedia en chino. El autor indica explicitamente que la calidad, el throughput y el comportamiento en contexto largo requieren evaluacion separada.

| Pasadas | Pasos de capa | Cache QSA KV + indexer (MiB) | Estado GDN (MiB) | Tokens de prompt cacheados |
|---|---:|---:|---:|---:|
| 1x | 40 | 25,00 | 63,09 | 43 / 47 |
| 2x | 44 | 27,50 | 69,38 | 43 / 47 |
| 3x | 48 | 30,00 | 75,66 | 43 / 47 |

## Requisitos de hardware

- VRAM estimada: el autor apunta a 24 GB de VRAM para la variante Q4_K_M; los pesos ocupan 33,5 GiB en disco y el runtime usa lecturas bajo demanda para el embedding por capa, colocando los buffers principales del modelo en la GPU.
- GPU recomendadas: RTX 5090 Laptop (24 GB) es la unica probada en la documentacion; el recetario apunta por defecto a SM 120. No se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, al menos en una RTX 5090 Laptop de 24 GB con Q4_K_M.
- Opciones de despliegue: llama.cpp parcheado (revision fijada 59b7165), con Docker con acceso a GPU NVIDIA, Python 3.11+ y Git. Se incluyen serve.py y verify.py.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 3x Q4 (este) | 35B totales / 3B activos, 48 pasos de capa | No disponible | Solo prueba de humo | MIT (parche) / Apache-2.0 (pesos) | Hugging Face |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos, 40 pasos de capa | No disponible | No disponible en esta informacion | Apache-2.0 | Hugging Face |
| Variantes 2x Q4, 2x Q3 y 3x Q3 del mismo autor | 35B totales / 3B activos, 44 o 48 pasos | No disponible | No disponible | MIT / Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada para establecer una comparativa de rendimiento rigurosa.

## Limitaciones y advertencias

- Proyecto de investigacion: el autor solo aporta pruebas de humo; no hay evaluacion de calidad, throughput ni contexto largo.
- Sin benchmarks publicados: no se puede afirmar que las pasadas adicionales mejoren el razonamiento; podrian no aportar beneficio o degradar la coherencia.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Solo texto: no hay vision ni audio; la decodificacion especulativa MTP esta desactivada.
- Pesos congelados: el parche no entrena ni ajusta; cualquier mejora depende solo de la repeticion de capas.
- Restricciones de licencia: el parche es MIT, pero los pesos Qwen4 subyacentes son Apache-2.0 y deben respetarse por separado; es un proyecto comunitario independiente, no oficial de Qwen.
- Riesgo de alucinacion: inherente al modelo base; no se documenta mitigacion especifica.
- Dependencia de una revision concreta de llama.cpp y de un parche manual; la reproducibilidad exige fijar revisiones y hashes (variants.json).
- Requiere GPU NVIDIA con acceso desde Docker y rutas absolutas si el host lo exige; no se documenta soporte en CPU ni en otras aceleradoras.
- El contexto de prueba es de solo 1.024 tokens; el comportamiento en ventanas mayores no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q4
- Variante 2x Q4: https://huggingface.co/Shokou1/looped-qwen4-35b
- Variante 2x Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-2x-q3
- Variante 3x Q3: https://huggingface.co/Shokou1/looped-qwen4-35b-3x-q3
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
