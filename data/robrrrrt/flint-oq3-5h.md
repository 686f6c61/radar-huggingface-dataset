# robrrrrt/flint-oQ3.5h

## Resumen

flint-oQ3.5h es un checkpoint cuantizado del modelo de lenguaje RecursiveSI/flint, publicado por el usuario robrrrrt. No se trata de un modelo entrenado desde cero, sino de una conversión de precisión mixta realizada con la herramienta oQ (oMLX v0.8.6rc1), que produce pesos en formato MLX con codificación trellis en los expertos enrutados. El resultado es un checkpoint de aproximadamente 4,005 bits efectivos por peso, con un tamaño de repositorio de 19,9 GB, orientado a inferencia en Apple Silicon mediante la librería MLX.

El modelo hereda la arquitectura del modelo base RecursiveSI/flint, del que la model card no detalla número de parámetros totales ni composición del dataset de entrenamiento. La información disponible se centra en el proceso de cuantización: calibración con 128 muestras de 512 tokens, ejecución en una NVIDIA H200 con CUDA y factorizaciones en CPU con NumPy, y verificación de carga y generación en un Apple M5 Max de 48 GB.

Su relevancia es acotada y experimental: se trata de un checkpoint en estado beta, sin benchmarks de calidad publicados, que requiere una compilación específica de oMLX (rama `feat/standalone-cuda-oqh`) para cargarse, ya que ni mlx-lm ni mlx-vlm estándar leen el formato oQh v2. Está pensado para quienes quieran evaluar el pipeline de cuantización oQ sobre el modelo Flint en hardware Apple, no para producción estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base RecursiveSI/flint; los expertos enrutados indican arquitectura MoE) |
| Parametros totales | no disponible (el recuento del Hub no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (límite propio del modelo; en la práctica limitado por la memoria del equipo) |
| Tipos de cuantizacion | cuantización mixta oQ con codificación trellis v2 en expertos enrutados; media efectiva de 4,005 bits/peso; etiquetado como 3-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (oQh v2 trellis), requiere build específica de oMLX |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base RecursiveSI/flint más allá de la presencia de expertos enrutados, lo que implica una arquitectura de mezcla de expertos (MoE). Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Este checkpoint no aporta entrenamiento nuevo: es una conversión de precisión del modelo base en bfloat16, tomado en la revisión `2a247be0c0aec895ccb0ac7ca92229ec6df37288`.

El proceso de cuantización sí está documentado con detalle. Se usó el escritor oQh v2 de oMLX sobre Linux con CUDA: el backend CUDA de MLX calculó las matrices de Gram y el feedback de error, un helper en CUDA ejecutó la búsqueda trellis y las factorizaciones corrieron en CPU con NumPy a precisión float32 completa (`MLX_ENABLE_TF32=0`). La calibración empleó 128 muestras de 512 tokens. Los expertos enrutados se almacenan como códigos trellis v2 (`tq_words`, signos de rotación y escalas de fila por experto), un formato que no es compatible con la versión 1 de oQh. El checkpoint es solo de texto: no incluye la cabeza MTP ni torres de visión o audio.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Generación de código: en la prueba de carga en Apple Silicon produjo un parser funcional de duraciones ISO-8601 cuyas cinco pruebas pasaron con el muestreo recomendado.
- Razonamiento de varios pasos y uso de contexto largo: el modelo base admite hasta 256K tokens, aunque el límite práctico depende de la memoria del equipo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no disponible.
- Modo thinking: no disponible.
- Visión y audio: no soportados en este checkpoint (solo texto).

## Casos de uso

- Evaluación del pipeline de cuantización oQ: sirve para validar que el escritor oQh v2 produce checkpoints cargables y funcionales sobre el modelo Flint, comparando la salida con el modelo base en bfloat16.
- Desarrollo y pruebas en Apple Silicon: con 18,75 GB cargados y unos 150-155 tokens/s de decodificación en un M5 Max de 48 GB, es adecuado para prototipar aplicaciones locales en Mac sin GPU dedicada.
- Generación de código en local: la prueba documentada con un parser ISO-8601 indica utilidad para tareas de programación acotadas, siempre con tests automáticos que validen la salida.
- Procesamiento de documentos largos en Mac: con 48 GB de memoria puede sostener la ventana completa de 256K tokens, útil para resumir o consultar corpus extensos en local.
- Servicio de inferencia local con oMLX server: la model card confirma que el streaming coincide con la generación no streaming y que la caché de prefijo se reutiliza, lo que permite montar un endpoint local para pruebas de integración.
- Investigación sobre cuantización mixta: el checkpoint permite estudiar el impacto de 4,005 bits/peso efectivos en la calidad frente al modelo original, aunque el autor no haya publicado benchmarks.
- Despliegue con offload de expertos: la prueba con offload a 0,5 produjo la misma salida que con el modelo totalmente residente, lo que abre la puerta a ejecutarlo en equipos con menos memoria a costa de velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no hay benchmarks de calidad y que la prueba en Apple silicon es solo de carga y generación.

Los únicos datos de rendimiento medidos son de inferencia en un Apple M5 Max (48 GB, macOS 27.2.1), con oMLX en la rama `feat/standalone-cuda-oqh`, batch 1 y guardia de memoria equilibrada:

| Metrica | Valor |
|---|---|
| Tamano cargado | 18,75 GB |
| Velocidad de decodificacion | ~150-155 tokens/s |
| KV cache | ~3,5 GiB por 128K tokens (fp16) |
| Memoria para contexto completo (256K) | Mac de 48 GB o superior |

## Requisitos de hardware

- VRAM/espacio de pesos: el repositorio ocupa 19,9 GB y el checkpoint cargado en MLX mide 18,75 GB; el presupuesto de memoria de oMLX cuenta los pesos a 1,05 veces el tamaño de fichero.
- Memoria para contexto: con la guardia equilibrada por defecto, un Mac de 24 GB no puede cargarlo; 36 GB permite 75K tokens (límite de 2/3) o 176K (límite del 75%); 48 GB o más permite los 256K completos.
- GPU recomendadas: Apple Silicon de la familia M con Metal; la verificación se hizo en un M5 Max de 48 GB. La conversión original se ejecutó en una NVIDIA H200 de 140 GiB, pero eso fue para cuantizar, no para inferir.
- GPU de consumo: cabe en Mac de 48 GB o más; en equipos de 36 GB funciona con contexto reducido o con offload de expertos.
- Opciones de despliegue: exclusivamente oMLX con soporte de lectura de oQh v2 (rama `feat/standalone-cuda-oqh`, commit `f7239fd0`). mlx-lm y mlx-vlm estándar no pueden cargarlo, y upstream oMLX tampoco.
- Latencia y throughput: unos 150-155 tokens/s de decodificación en M5 Max de 48 GB, batch 1. No hay datos de throughput agregado ni de latencia en otros equipos.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base RecursiveSI/flint más allá de su existencia, ni de otros checkpoints cuantizados comparables. Los datos medidos (18,75 GB cargados, ~150-155 tokens/s en M5 Max, contexto de 256K) no pueden contrastarse con alternativas sin cifras publicadas.

## Limitaciones y advertencias

- Estado beta: el autor lo marca como beta y avisa de que no hay benchmarks de calidad; los problemas deben reportarse en la pestaña Community del repositorio.
- Compatibilidad frágil: requiere una compilación específica de oMLX (rama `feat/standalone-cuda-oqh`); ni mlx-lm, ni mlx-vlm, ni el oMLX upstream cargan el formato oQh v2.
- Sin cabeza MTP ni torres de visión o audio: es un checkpoint solo de texto y no puede usarse para tareas multimodales.
- Riesgo de alucinación: no cuantificado; sin benchmarks no hay evidencia sobre la degradación introducida por la cuantización frente al modelo base.
- Calidad dependiente del muestreo: con decodificación greedy el modelo terminó sin bucles, pero el código generado contenía un error de parseo (rechazaba `P1DT1H`) y falló su propia prueba; se recomienda usar el muestreo de `generation_config.json` y validar la salida con tests.
- Sesgos e idiomas: no disponibles en la información proporcionada.
- Licencia: Apache 2.0, que permite uso comercial, pero al derivar de RecursiveSI/flint conviene verificar las condiciones del modelo base antes de explotarlo en producción.
- Contexto práctico condicionado por la memoria: aunque el límite teórico es 256K, en Macs de 36 GB se reduce a 75K-176K según el límite de memoria GPU configurado.
- Madurez del ecosistema: el formato trellis v2 y el flujo de cuantización por CUDA son trabajo en curso, no una versión estable de oMLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/flint-oQ3.5h
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Rama de cuantización CUDA: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Contenedor del helper CUDA: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
