# rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-10M

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-flare-10M es un núcleo de inferencia preempaquetado (denominado "Flare core") del checkpoint abliterated DeepSeek-V4.1-Flash-1214, publicado por el usuario rumplestilzken en Hugging Face. No es un modelo entrenado desde cero, sino una preparación firmada y cuantizada a 8 bits del checkpoint base, optimizada para ejecutarse con paralelismo tensorial 4 (TP4) sobre cuatro nodos NVIDIA DGX Spark con GPU GB10.

Su rasgo más destacable es la ventana de contexto: 10.485.760 tokens (10M) con un tamaño de fragmento de prefill de 2.048. El modelo está estrictamente limitado a concurrencia 1 (`max_active: 1`), es decir, una única petición activa a la vez, y su contrato firmado no acepta recetas que soliciten mayor concurrencia (como las variantes de 1M con c=8 o c=16).

La relevancia de esta publicación es logística y de evaluación más que algorítmica: ofrece un artefacto reproducible, con firma criptográfica y manifiesto SHA-256 de cada fichero, para desplegar un contexto multimillonario en un clúster concreto de hardware. A fecha de creación el repositorio tiene 0 descargas y 0 likes, y ocupa 517,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según el nombre del checkpoint base; detalles de la arquitectura no disponibles en la información proporcionada) |
| Parametros totales | No disponible (el recuento de parámetros del repositorio aparece sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | 10.485.760 tokens (10M) |
| Tipos de cuantizacion | 8 bits (etiqueta `8-bit` del repositorio); cuantizaciones adicionales no disponibles |
| Idiomas soportados | No disponible |
| Licencia | `other` (ver `LICENSE.model.md` y el enlace a la licencia del modelo base) |
| Formato de pesos | `safetensors` (descriptor firmado `model.safetensors` más 49 ficheros de carga por rango en `weights/tp4/rank-{0..3}/`) |

Otros parámetros del contrato firmado del núcleo Flare:

| Parametro | Valor |
|---|---|
| `max_active` (concurrencia) | 1 |
| `max_sequence_tokens` | 10.485.760 |
| `prefill_chunk_size` | 2.048 |
| `pages` / `page_tokens` | 18 / 128 |
| Hardware objetivo | GB10 (DGX Spark) |
| Paralelismo tensorial | 4 |
| Tamaño del repositorio | 517,5 GB |
| Id de pipeline | `text-generation` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint DeepSeek-V4.1-Flash-1214-abliterated más allá de su nombre, su código de pipeline `text-generation` y su formato de pesos. No se indican número de capas, dimensiones del modelo, tipo de atención, ni si emplea mezcla de expertos (MoE) o mecanismos híbridos; tampoco se publican datos de entrenamiento (tokens vistos, composición del dataset, fases de RLHF o DPO).

Lo que sí documenta la model card es el proceso de preparación: el checkpoint fuente `rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated` (revisión `ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0`) fue procesado con el motor Flare (revisión `80efef5bd25c67038b351a437c02d14e832abe97`) y las recetas `6037d9d00dfabd7bb5811fbde8917e6da6a6aca0` del fork de contexto de diez millones de tokens `rumplestilzken/hyperflare-recipes`, mediante la receta `rumplestilzken--deepseek-v4.1-flash-1214-tp4-flare-10m.yaml`. El resultado es una distribución de pesos por rango de TP4 (capas `layer-000..039` y `misc.safetensors`), grafos y kernels específicos para GB10, estado inicial y pesos `engram` en dos shards distribuidos entre los cuatro rangos. La publicación está firmada con la clave pública del espacio de nombres `rumplestilzken` y verifica la integridad de cada fichero mediante `sparkrun-manifest.json`. La etiqueta "abliterated" indica que el checkpoint de partida es una variante con la dirección de rechazo suprimida, aunque no se detalla el procedimiento aplicado.

## Capacidades

- Generación de texto de propósito general, con ventana de contexto de 10,48 millones de tokens.
- Procesamiento de documentos extensos en una sola pasada (el tamaño de prefill de 2.048 tokens y el particionado en paginación de 128 tokens definen la mecánica de ingestión).
- Ejecución en paralelo tensorial repartida en 4 rangos, con un fichero de pesas por rango y capa.
- Servido de una única petición simultánea: la concurrencia está fijada en 1 por contrato.
- Capacidad de razonamiento, código, matemáticas o visión: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Comportamiento multilingüe: no disponible.
- Modos especiales, como modo de pensamiento: no disponible.
- Suprimición de rechazo heredada del checkpoint base "abliterated", sin detalle del método.

## Casos de uso

- Análisis de corpus completos en una sola llamada: con 10,48 millones de tokens de ventana, se puede cargar un repositorio de código, una colección legislativa o un archivo documental entero y pedir resúmenes o consultas transversales sin fragmentación ni truncamiento.
- Auditoría de contratos y expedientes largos: el modelo puede comparar cláusulas entre centenares de documentos en una misma sesión, aprovechando la ventana completa y la ausencia de troceado.
- Evaluación cualitativa de modelos en modo investigación: al permitir una sola petición activa, encaja en pipelines de benchmarking offline donde la latencia por petición no es crítica y cada consulta necesita contexto muy extenso.
- Explicación del repositorio de código: carga de todo el árbol de un proyecto (ficheros fuente, tests, historial volcado a texto) para responder preguntas de arquitectura o rastrear dependencias.
- Reproducción de experimentos largos de "needle in a haystack": el artefacto está firmado y tiene manifiesto de integridad, lo que permite repetir pruebas de localización de información a 10M de tokens con trazabilidad del binario y de los pesos.
- Generación de resúmenes y extracción de datos de transcripciones o registros de eventos muy largos: al no requerir chunking, se elimina el paso de fusión de respuestas parciales y se reduce la deriva entre fragmentos.
- Uso en clúster DGX Spark con Sparkrun: la receta publicada permite desplegar el núcleo con `sparkrun flare run <recipe> --cluster switch --source published`, verificando la firma en lugar de recompilar la preparación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluaciones de contexto largo, ni comparativas con otros modelos. Tampoco se publican latencias, throughput ni tasa de prefill medidas sobre el clúster GB10 TP4.

## Requisitos de hardware

- Hardware objetivo declarado: 4 nodos NVIDIA DGX Spark con GB10, con paralelismo tensorial 4 (TP4).
- Tamaño total del repositorio: 517,5 GB, repartidos entre los 4 rangos (descriptor firmado más 49 ficheros de carga por rango), además de los ficheros de despliegue (grafos, kernels, estado inicial y shards `engram`).
- VRAM estimada: no disponible. La cuantización declarada es de 8 bits, pero el número de parámetros del checkpoint no se publica y el propio repositorio advierte que el recuento de parámetros está sin verificar.
- Ejecución en GPU de consumo: no disponible. El artefacto está preparado para GB10 en TP4 y no incluye, según la model card, una variante para consumidor; no se confirma compatibilidad con RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: Sparkrun con motor Flare (receta `rumplestilzken--deepseek-v4.1-flash-1214-tp4-flare-10m.yaml`, repositorio `rumplestilzken/hyperflare-recipes`, fork `tenm-context`). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Concurrencia: 1 petición activa simultánea (`max_active: 1`); no aceptar recetas preparadas para c=8 o c=16 (por ejemplo las variantes de 1M).
- Ventana y prefill: `max_sequence_tokens` de 10.485.760 y `prefill_chunk_size` de 2.048; las ventanas y tamaños de fragmento están fijados en la preparación y no se pueden cambiar en tiempo de ejecución.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. La model card únicamente menciona otras variantes del mismo linaje Flare: los núcleos de 1M de contexto en configuraciones c=8 y c=16, que son artefactos distintos con sus propias publicaciones. No se ofrecen tablas frente a modelos externos.

| Variante | Contexto | Concurrencia | Uso con este núcleo |
|---|---|---|---|
| Flare 10M (esta publicación) | 10.485.760 tokens | 1 | — |
| Flare 1M (c=8 o c=16) | 1.048.576 tokens | 8 o 16 | No aplicable: el contrato firmado rechaza este núcleo |
| Checkpoint base abliterated 1214 | no disponible | no disponible | Origen de los pesos, sin preparación Flare |

## Limitaciones y advertencias

- Concurrencia fija de 1: no sirve para servicios con tráfico concurrente por debajo de ese umbral sin diseñar una capa de encolado; las recetas c=8 y c=16 requieren núcleos distintos.
- Hardware cerrado: la preparación Flare, los grafos y los kernels están compilados para GB10 en TP4; ejecutar en otro hardware no está documentado y es improbable que funcione sin reconstruir el núcleo.
- Tamaño sin verificar: el recuento de parámetros del repositorio aparece como no verificado y la información disponible no permite estimar el tamaño real del modelo ni la VRAM necesaria.
- Sin idiomas declarados: no hay lista de idiomas soportados, por lo que el rendimiento multilingüe es desconocido.
- Licencia `other`: el uso comercial y los términos exactos dependen de `LICENSE.model.md` y de la licencia del checkpoint base, cuyo contenido no se reproduce en la ficha; hay que revisarla antes de producción.
- Riesgo de alucinación y sesgos: no hay documentación de evaluación de sesgos ni de robustez factual en el contexto de 10M de tokens; los modelos con contexto extremadamente largo suelen degradarse en la recuperación de posiciones intermedias, pero no se han publicado mediciones para este artefacto.
- Checkpoint "abliterated": el modelo de partida suprime el comportamiento de rechazo, lo que implica una previsible menor adherencia a políticas de contenido seguro y la necesidad de filtros adicionales en aplicaciones públicas.
- Contexto de 10M con prefill de 2.048 tokens: el coste de prefill será proporcional a 10M/2.048 fragmentos; no hay cifras de latencia publicadas, pero conviene medirlo antes de comprometer cargas de trabajo.
- Trazabilidad: el artefacto está firmado por `rumplestilzken` con huella `d9491050a6d8ca2125f530ca9568f6b8e0a9c6ac3b2e80e263ea513267d734c7`; la verificación es responsabilidad del consumidor.
- Estado del repositorio: 0 descargas y 0 likes en la fecha de creación, sin señales de adopción por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated-flare-10M
- Checkpoint base publicado por el mismo autor: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated
- Revisión exacta del checkpoint base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated/tree/ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0
- Licencia del modelo base: https://huggingface.co/rumplestilzken/DeepSeek-V4.1-Flash-1214-abliterated/blob/ef1fe2ca0f9934c1bb3518d932d01ea23c9255f0/LICENSE
- Recetas Flare, fork `tenm-context` (10M de techo de contexto): repositorio `rumplestilzken/hyperflare-recipes`, revisión `6037d9d00dfabd7bb5811fbde8917e6da6a6aca0` (URL no incluida en la información proporcionada)
