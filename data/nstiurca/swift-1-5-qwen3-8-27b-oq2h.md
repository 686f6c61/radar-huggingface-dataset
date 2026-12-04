# nstiurca/Swift-1.5-Qwen3.8-27b-oQ2h

## Resumen

Swift-1.5-Qwen3.8-27b-oQ2h es una cuantizacion mixta del modelo Qwen3.8-27b realizada por el usuario nstiurca mediante la herramienta oQ (oMLX v0.8.4). El checkpoint resultante esta pensado para ejecutarse con la libreria MLX de Apple sobre hardware Apple Silicon, y combina distintas precisiones por tensor (afin 3-bit, afin 5-bit, BF16 y U32) para lograr un equilibrio entre tamano en disco y fidelidad numerica. El nombre comercial del checkpoint sugiere un modelo base de 27b, pero los pesos reales almacenados suman 5.300.231.408 parametros (5,3B), de los cuales 0,461B corresponden al modulo de vision.

El modelo resuelve el problema de desplegar un modelo multimodal con capacidades de lenguaje y vision en equipos con memoria unificada limitada, manteniendo una parte significativa de los pesos en precision alta (BF16 y U32) para preservar calidad. La cuantizacion efectiva promedio es de 17,386 bits por peso, un valor inusualmente alto para una etiqueta "2-bit", lo que indica que la mayor parte del almacenamiento corresponde a tensores sin comprimir o en formato de 32 bits.

Es relevante ahora porque ejemplifica la tendencia de cuantizacion mixta por capas en el ecosistema MLX, orientada a inferencia local en Mac. No obstante, el repositorio no incluye informacion sobre el modelo base original, licencia, idiomas ni resultados de evaluacion, por lo que su uso en produccion requiere verificacion adicional por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (lenguaje + vision), familia Qwen3.5 segun tags; detalles no disponibles |
| Parametros totales | 5.300.231.408 (5,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: afin 3-bit grupo 64, afin 5-bit grupo 64, BF16, U32; promedio efectivo 17,386 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 11,5 GB (10,728 GiB) |
| Componentes | Lenguaje: 4,840B (10,597 GB); Vision: 0,461B (0,921 GB) |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los tags indican la familia qwen3_5, lo que sugiere un transformer multimodal con torre de vision y modelo de lenguaje, pero no se especifica si emplea mezcla de expertos, atencion lineal u otras innovaciones. El checkpoint incluye explicitamente un componente de vision de 0,461B parametros, lo que confirma capacidad de procesamiento de imagenes.

El proceso de cuantizacion se realizo con oQ (oMLX v0.8.4) en modo mixto. La distribucion de precisiones es la siguiente: 1,271B pesos en afin 3-bit grupo 64 (23,988% del total, 0,518 GiB), 1,271B en afin 5-bit grupo 64 (23,988%, 0,814 GiB), 0,471B en BF16 (8,880%, 0,877 GiB) y 2,287B en U32 (43,145%, 8,519 GiB). Esta ultima categoria domina el almacenamiento y explica el elevado promedio de bits por peso. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: el componente de lenguaje de 4,840B parametros permite tareas generativas generales, aunque no hay evaluaciones publicadas que lo confirmen.
- Procesamiento de vision: incluye una torre de vision de 0,461B parametros, lo que habilita tareas de comprension de imagenes (descripcion, VQA, OCR) segun el modelo base.
- Soporte multilingue: no disponible; la model card no declara idiomas.
- Tool calling y function calling: no disponible; no se documenta en la model card.
- Razonamiento multi-paso y agentes: no disponible; no se documenta.
- Modo thinking: no disponible; no se menciona en la informacion proporcionada.
- Capacidades especiales (audio, decodificacion especulativa): no disponibles.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion mixta permiten ejecutar el modelo en equipos con memoria unificada, aprovechando la aceleracion Metal de la libreria MLX para generacion de texto y vision en local.
- Prototipado de asistentes multimodales: la presencia de torre de vision permite construir demos de descripcion de imagenes o respuesta a preguntas visuales sin depender de servicios en la nube, siempre que se valide la calidad del checkpoint cuantizado.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio para analizar el impacto de asignar 3-bit, 5-bit, BF16 y U32 por tensor en la calidad final, comparandolo con el modelo base sin cuantizar.
- Evaluacion de pipelines oQ/oMLX: util para desarrolladores que quieran reproducir el flujo de cuantizacion mixta con oMLX v0.8.4 y medir latencia y perplejidad en hardware Apple.
- Despliegue de bajo consumo en estaciones de trabajo Mac: con 10,728 GiB de pesos, cabe en equipos con 16 GB o 24 GB de memoria unificada, lo que facilita entornos de desarrollo sin GPU dedicada.
- Fines educativos y experimentacion: al no haber benchmarks publicados, es adecuado para exploracion y aprendizaje sobre formatos MLX y cuantizacion, no para decisiones de produccion sin validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 11,5 GB para cargar los pesos en disco; en ejecucion se recomienda 16 GB o mas de memoria unificada para acomodar pesos, cache KV y overhead de MLX.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal; no es compatible de forma nativa con CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en Mac con memoria unificada de 16 GB o superior; en GPUs NVIDIA consumer requeriria conversion de formato y no esta soportado por MLX.
- Opciones de despliegue: libreria MLX (mlx-lm / mlx-vlm) y oMLX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el repositorio.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-1.5-Qwen3.8-27b-oQ2h | 5,3B | no disponible | safetensors MLX | no disponible | Hugging Face (0 descargas) |
| Modelo base Qwen3.8-27b (sin cuantizar) | no disponible (nombre sugiere 27B) | no disponible | no disponible | no disponible | no verificado en la informacion |
| Otras cuantizaciones MLX de la familia Qwen | no disponible | no disponible | safetensors MLX | variable | no disponible |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria; la informacion proporcionada no incluye modelos comparables verificables.

## Limitaciones y advertencias

- La etiqueta "2-bit" del repositorio no refleja la precision real: el promedio efectivo es de 17,386 bits por peso, con un 43,145% de los pesos en U32. Conviene revisar la distribucion antes de asumir un ahorro de memoria agresivo.
- No se declara licencia: el uso comercial queda sin autorizacion explicita y requiere contactar con el autor o verificar la licencia del modelo base original.
- No se documentan los idiomas soportados ni el contexto maximo, lo que impide garantizar comportamiento multilingue o conversaciones de contexto largo.
- Riesgo de degradacion por cuantizacion: aunque parte de los pesos se mantiene en BF16 y U32, los tensores en 3-bit y 5-bit pueden introducir perdida de calidad en tareas sensibles (matematicas, codigo, vision de detalle).
- Riesgo de alucinacion: no hay evaluaciones publicadas que cuantifiquen la tasa de alucinacion del checkpoint cuantizado frente al modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-04), lo que indica ausencia de validacion comunitaria.
- La model card advierte de que se re-cuantizo con oMLX v0.8.4 y pide volver a descargar copias anteriores; versiones previas pueden tener distribucion de bits distinta.
- Dependencia del ecosistema Apple: el formato MLX limita su uso a hardware Apple Silicon o a conversiones manuales, lo que restringe portabilidad a entornos Linux/CUDA.
- No se especifica si el modelo base permite uso comercial; la responsabilidad de verificar la licencia original recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nstiurca/Swift-1.5-Qwen3.8-27b-oQ2h
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Libreria MLX: no disponible en la informacion proporcionada
- Paper o blog del modelo base: no disponible
- Demos: no disponible
