# tensorninja2/inkling-2-mini-embedding-1

## Resumen

inkling-2-mini-embedding-1 es un adaptador LoRA que convierte el modelo de lenguaje Inkling 2 Mini (desarrollado por Thinking Machines) en un modelo de embeddings de texto para recuperación de información. Lo publica el usuario tensorninja2 y esta disenado especificamente para ejecutarse sobre el runtime propietario NInfer-4090 en una unica GPU RTX 4090, reutilizando los pesos del modelo base ya residentes en memoria para chat y decisiones.

El adaptador anade un cabezal lineal de 2.304 x 2.304 sobre el estado oculto final y emplea truncamiento Matryoshka, de modo que un mismo vector puede recortarse a siete anchos predefinidos entre 64 y 2.304 dimensiones sin reentrenar. Segun la model card, alcanza una media de 0.654 en siete tareas MTEB a ancho completo, frente a 0.738 de Qwen3-Embedding-8B (su profesor de destilacion) y 0.678 de otro adaptador del mismo autor.

Su relevancia es practica: demuestra que un modelo de chat puede actuar tambien como embedder mediante un adaptador de 32 MB, con un coste de entrenamiento de 17,2 horas en una GPU de consumo. La contrapartida es una dependencia total del ecosistema NInfer: el fichero `.ninfer` no es compatible con PEFT, Transformers, Sentence Transformers ni cargadores GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rank 16, alpha 32) sobre modelo base Inkling 2 Mini, con cabezal lineal 2.304 x 2.304 |
| Parametros totales | No disponible (el adaptador pesa 32.025.570 bytes; los parametros del modelo base no se detallan) |
| Parametros activos | No disponible |
| Longitud de contexto | 8.192 tokens por item (items mas largos se rechazan, no se truncan); el servidor admite `--max-context` hasta 32.768 |
| Tipos de cuantizacion | Pesos del adaptador en formato `.ninfer`; los expertos del modelo base se sirven en NVFP4 y MXFP8; KV cache en `rk4v4` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (exclusivo de NInfer); no compatible con safetensors, GGUF ni PEFT |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rank 16 y alpha 32 sobre las proyecciones de query, relative-position query, output gate, attention sink, key, value y attention output del modelo base. Los expertos del modelo no llevan LoRA. Sobre el estado oculto tras la normalizacion final, en el token de fin de secuencia, se aplica un cabezal lineal con sesgo que produce un vector de 2.304 dimensiones. El truncamiento Matryoshka permite obtener anchos de 64, 128, 256, 512, 1.024, 2.048 y 2.304, aunque la API acepta cualquier valor entre 64 y 2.304.

El entrenamiento partio de un LoRA nuevo y un cabezal inicializado con las componentes principales de los estados ocultos agrupados. Se ejecuto una epoca sobre 50.000 registros de recuperacion: 391 pasos de 128 registros, tasa de aprendizaje 1e-4, semilla 0. Duro 17,2 horas y alcanzo un pico de 17,5 GiB en una RTX 4090 de 24 GB, con los expertos congelados en sus formatos NVFP4 y MXFP8 y gradientes de activacion straight-through. Los datos mezclan recuperacion general, NLI y QA de conjuntos publicos con consultas tecnicas sinteticas sobre codigo, preguntas tecnicas y documentacion. La funcion de perdida es la InfoNCE de Qwen3-Embedding con negativos duros, in-batch, query-query y document-document, sumada sobre los siete anchos, mas destilacion KL hacia las puntuaciones de Qwen3-Embedding-8B.

## Capacidades

- Generacion de embeddings de texto para recuperacion (pipeline `feature-extraction`), con un vector por item.
- Truncamiento Matryoshka a siete anchos (64 a 2.304 dimensiones) y anchos arbitrarios dentro de ese rango mediante el parametro `dimensions`.
- Vectores unitarios devueltos por el servidor, de modo que el producto escalar equivale a la similitud coseno.
- Instruccion configurable: la instruccion por defecto es `Represent this document for retrieval.` y puede sustituirse mediante el parametro `instruction` de la extension de NInfer.
- Compatibilidad con el endpoint `/v1/embeddings` mediante el SDK de OpenAI para Python.
- Reutilizacion de los pesos residentes del modelo base, compartiendo el mismo artefacto que chat y decisiones.
- Soporte de concurrencia en el servidor (`--max-concurrency 3` en el ejemplo de la model card) y multiples slots de LoRA (`--lora-slots 2`).

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: el adaptador se entreno con consultas sinteticas sobre documentacion y Q&A tecnico, por lo que indexar manuales y API docs y consultar con lenguaje natural aprovecha directamente su distribucion de entrenamiento.
- Recuperacion en pipelines RAG: al exponer una API compatible con OpenAI, puede sustituir al embedder de un sistema RAG existente sin reescribir el cliente; el truncamiento Matryoshka permite reducir el almacenamiento de vectores a 256 o 512 dimensiones con perdida moderada de calidad.
- Busqueda sobre codigo e issues: la model card menciona explicitamente code, API documentation, issues y Q&A como dominio de entrenamiento, lo que lo hace adecuado para asistentes de desarrollo que recuperan fragmentos de repositorio.
- Deduplicacion y agrupamiento de tickets de soporte: con vectores de 64 dimensiones y similitud coseno se pueden agrupar peticiones similares (por ejemplo, solicitudes de reembolso por cargos duplicados) con un coste de almacenamiento minimo.
- Clasificacion de texto por similitud: las tareas Banking77 y Emotion del panel MTEB indican uso viable para enrutado de intenciones y analisis de sentimiento mediante comparacion con prototipos.
- Despliegue en hardware de consumo: al ejecutarse en una unica RTX 4090 con 17,5 GiB de pico durante el entrenamiento y unos 5.500 tokens/s de throughput en inferencia, encaja en entornos de desarrollo o prototipado sin infraestructura de centro de datos.
- Sistemas que combinan chat y recuperacion en el mismo servidor: al compartir pesos con el modelo de chat, un unico proceso NInfer puede atender generacion y embeddings, simplificando el despliegue.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada celda es Inkling embedding-1 / Qwen embedding-1 / Qwen embedding-2. El ancho completo es 2.304 para Inkling y 4.096 para Qwen.

| Ancho | Development MRR@10 | Media MTEB | Panel de release nDCG@10 |
|---:|---:|---:|---:|
| 64 | 0.865 / 0.903 / 0.900 | 0.577 / 0.585 / 0.626 | 0.987 / 0.995 / 0.991 |
| 256 | 0.916 / 0.929 / 0.935 | 0.630 / 0.637 / 0.662 | 0.995 / 0.997 / 0.995 |
| 1024 | 0.924 / 0.930 / 0.942 | 0.649 / 0.658 / 0.674 | 0.996 / 0.998 / 0.998 |
| Completo | 0.924 / 0.930 / 0.941 | 0.654 / 0.661 / 0.678 | 0.996 / 0.998 / 0.997 |

Detalles adicionales:

- El split de desarrollo tiene 2.808 consultas contra un pool de 14.561 documentos; sus consultas provienen de las fuentes de entrenamiento, por lo que mide ajuste al entrenamiento y no es un benchmark.
- En consultas tecnicas sinteticas del split de desarrollo, Inkling obtiene 0.960 a ancho completo, frente a 0.944 de Qwen embedding-1 y 0.999 de Qwen embedding-2.
- La media MTEB cubre SciFact, NFCorpus, STSBenchmark, STS12, Banking77, Emotion y TwentyNewsgroups. Inkling supera a Qwen embedding-1 en Emotion (0.464 frente a 0.431) e iguala STSBenchmark; queda 0.025 por debajo en SciFact y 0.028 por debajo en STS12.
- El panel de release tiene 1.000 consultas tecnicas sinteticas sobre pasajes excluidos del entrenamiento, con unas 316 busquedas por consulta, lo que satura la metrica en todos los modelos.
- Throughput: con tres clientes enviando 64 items por peticion, el servidor proceso 52,0 items/s, unos 5.500 tokens/s, sobre los 17.369 items de desarrollo.

## Requisitos de hardware

- GPU: RTX 4090 (arquitectura sm89) es el objetivo declarado; el runtime se denomina NInfer-4090 y el build de ejemplo es `build-sm89`.
- VRAM: el entrenamiento alcanzo un pico de 17,5 GiB en 24 GB. La VRAM de inferencia no se detalla, pero debe alojar los pesos del modelo base en NVFP4/MXFP8 mas la KV cache `rk4v4` y el adaptador de 32 MB.
- Cabe en GPU de consumo: si, en RTX 4090; no hay datos sobre otras GPU de consumo ni sobre GPU de centro de datos (A100, H100).
- Despliegue: exclusivamente mediante NInfer-4090 con el artefacto `Inkling-2-Mini-NInfer`; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Contexto del servidor: `--max-context` por defecto 8.192 tokens; el estado mas el item mas largo debe caber en ese limite. El ejemplo de la model card lo eleva a 32.768 con `--max-concurrency 3` y `--lora-slots 2`.
- Throughput medido: 52,0 items/s y aproximadamente 5.500 tokens/s en el escenario descrito. La latencia por peticion no se publica.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Media MTEB (ancho completo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling-2-mini-embedding-1 | No disponible (adaptador LoRA sobre Inkling 2 Mini) | 2.304 (Matryoshka 64-2.304) | 0.654 | Apache 2.0 | Solo NInfer-4090 |
| qwen3.8-27b-embedding-2 (mismo autor) | No disponible | 4.096 | 0.678 | No disponible en la informacion | Solo NInfer-4090 |
| Qwen embedding-1 (adaptador no publicado, solo recuperacion) | No disponible | 4.096 | 0.661 | No disponible | No disponible |
| Qwen3-Embedding-8B (profesor de destilacion) | 8.000 millones (segun denominacion) | No disponible | 0.738 | No disponible en la informacion | Ecosistema estandar de embeddings |

Inkling queda por detras de los tres comparadores en la media MTEB, pero lidera en Emotion y empata en STSBenchmark con Qwen embedding-1. Su ventaja diferencial no es la calidad bruta sino el coste: un adaptador de 32 MB sobre pesos ya cargados, entrenado en 17,2 horas con una sola GPU de consumo.

## Limitaciones y advertencias

- Dependencia total de NInfer: el fichero `.ninfer` no se puede cargar con PEFT, Transformers, Sentence Transformers ni GGUF. Sin el runtime NInfer-4090 y el artefacto del modelo base, el adaptador es inutilizable.
- Solo se admiten adaptadores de Inkling en `lora/inkling-2-mini/`; el servidor rechaza adaptadores de otro modelo base.
- Los items de mas de 8.192 tokens se rechazan, no se truncan, lo que puede romper pipelines que esperen truncamiento silencioso.
- Las puntuaciones de similitud ordenan candidatos pero no son confianzas calibradas. En una carga de busqueda sobre codigo, documentacion de API, issues y Q&A, el primer resultado respondio correctamente entre el 34% y el 39% de las veces, segun la model card.
- Los vectores de distintos adaptadores no son comparables entre si; consultas y documentos deben embedderse con el mismo adaptador y el mismo ancho.
- El split de desarrollo procede de las fuentes de entrenamiento, por lo que sus cifras de MRR no deben interpretarse como rendimiento en datos nuevos.
- El panel de release satura la metrica (valores proximos a 0.99 en todos los modelos), por lo que tiene poco poder discriminativo.
- Idiomas soportados no disponibles: no hay informacion sobre cobertura multilingue, y el entrenamiento descrito se centra en conjuntos publicos de recuperacion, NLI y QA sin detallar composicion linguistica.
- Rendimiento por debajo de Qwen3-Embedding-8B en la media MTEB (0.654 frente a 0.738), con caidas notables en SciFact y STS12.
- No hay datos publicados sobre sesgos, riesgo de alucinacion en el modelo base ni restricciones adicionales de la licencia Apache 2.0 mas alla de las estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/inkling-2-mini-embedding-1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Artefacto NInfer del modelo base: https://huggingface.co/tensorninja2/Inkling-2-Mini-NInfer
- Runtime NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Contrato de embeddings (documentacion de serving): https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#openai-embeddings
- Adaptador comparable del mismo autor: https://huggingface.co/tensorninja2/qwen3.8-27b-embedding-2
