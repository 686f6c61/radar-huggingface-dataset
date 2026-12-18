# tyche-space/tyche-1-mlx-4bit

## Resumen

tyche-1-mlx-4bit es la cuantizacion 4-bit en formato MLX de tyche-1, un modelo de lenguaje open-weight especializado en astronomia computacional y astrofisica desarrollado por tyche-space (autor: Chris Korhonen). El modelo base emplea la arquitectura propietaria `inkling2_loop` y esta disenado para tareas cientificas como el analisis de curvas de luz, la deteccion de exoplanetas y la generacion de codigo con Astropy.

Esta variante esta optimizada para Apple Silicon y permite ejecutar el modelo localmente en Macs con 32 GB o mas de memoria unificada (MacBook Pro, Mac Studio) a coste cero por token. El repositorio ocupa 17,33 GB repartidos en 4 shards de safetensors, y en pruebas del autor alcanza unos 5,8 tokens por segundo en un Apple M3 Max con 64 GB.

Su relevancia radica en que democratiza el acceso local a un modelo cientifico especializado: mantiene el 95,0% de acierto en el benchmark NASA ExoMiner TOI (identico al modelo padre en NVFP4) con una perdida de 8 puntos porcentuales en Astro2Method-50, a cambio de reducir el peso en disco de 20,19 GB a 17,33 GB y eliminar la dependencia de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (transformer con bucle iterativo; detalles internos no disponibles) |
| Parametros totales | no disponible (el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX), safetensors en 4 shards |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base tyche-1 utiliza una arquitectura denominada `inkling2_loop`, que segun la nomenclatura del autor sugiere un transformer con mecanismo de bucle o iteracion interna. No se dispone de informacion publica sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni sobre el corpus de entrenamiento (tokens totales, composicion del dataset o si se aplico RLHF/DPO).

La innovacion tecnica destacable de esta release es la cuantizacion 4-bit en MLX con fidelidad verificada frente al modelo padre: el autor reporta una comparacion directa a temperatura 0,0 y esfuerzo de razonamiento medio, manteniendo el rendimiento en el benchmark NASA ExoMiner TOI (19/20 en ambos) y perdiendo 8 puntos en Astro2Method-50 (43/50 en NVFP4 frente a 39/50 en MLX 4-bit). El modelo emplea una convencion de prompt de sistema `Thinking effort level: <val>` heredada de `Inkling-2-Mini`, con niveles 0.1 (minimo), 0.4 (bajo), 0.7 (medio) y 1.0 (alto), que controla el esfuerzo de razonamiento interno.

## Capacidades

- Generacion de texto en ingles con orientacion cientifica (astronomia, astrofisica, exoplanetas).
- Razonamiento con esfuerzo configurable mediante la etiqueta de prompt `Thinking effort level`, que ajusta la profundidad del razonamiento interno.
- Generacion de codigo cientifico, en particular scripts con Astropy (por ejemplo, plegado de curvas de luz de TESS y busqueda de eclipses secundarios).
- Capacidad conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Soporte de servidor local compatible con la API de OpenAI mediante `mlx_lm.server`.
- Capacidades de vetting y analisis de datos astronomicos, segun los benchmarks del autor (NASA ExoMiner TOI, Astro2Method-50).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles.
- Multilingue: limitado a ingles.

## Casos de uso

- Analisis de curvas de luz de TESS: el modelo puede generar scripts de Astropy para plegar curvas de luz y buscar eclipses secundarios en fase 0,5, tarea que el autor usa como ejemplo de prompt y que el modelo resuelve con codigo ejecutable.
- Deteccion y vetting de candidatos a exoplaneta: con un 95,0% de acierto en NASA ExoMiner TOI, el modelo es adecuado para clasificar senales TOI (Threshold Crossing Events) en flujos de trabajo de astronomia amateur o educativa.
- Asistencia a estudiantes de astrofisica: al ejecutarse localmente en un Mac de 32 GB o mas, permite practicar analisis de datos astronomicos sin coste de API ni envio de datos a terceros.
- Generacion de codigo cientifico en notebooks: integrable en entornos Jupyter con `mlx-lm` para autocompletar o generar scripts de reduccion de datos astronomicos.
- Servidor local de inferencia para laboratorios: mediante `mlx_lm.server` se expone una API compatible con OpenAI en el puerto 8080, util para integrar el modelo en pipelines internos de investigacion sin GPU NVIDIA.
- Clasificacion de metodos astronomicos: el benchmark Astro2Method-50 (78,0% en esta cuantizacion) indica capacidad para tareas de seleccion o identificacion de metodos de analisis astronomico.
- Despliegue en campo o en observatorios con hardware Apple: al no requerir GPU dedicada, puede ejecutarse en un MacBook Pro para asistencia en tiempo real durante campanas de observacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (temperatura 0,0, esfuerzo medio):

| Benchmark | tyche-1 (NVFP4, DGX Spark) | tyche-1-mlx-4bit (M3 Max 64 GB) | Diferencia |
|---|---:|---:|---:|
| NASA ExoMiner TOI (20) | 95,0% (19/20) | 95,0% (19/20) | 0 pp |
| Astro2Method-50 (50/50 parseados) | 86,0% (43/50) | 78,0% (39/50) | -8 pp |
| Tamano en disco | 20,19 GB | 17,33 GB | -2,86 GB |
| Velocidad | no disponible | ~5,8 tok/s (single-stream) | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 32 GB o mas en Apple Silicon (requisito explicito del autor); el repositorio pesa 17,33 GB, por lo que 32 GB deja margen para el sistema y el contexto.
- GPU recomendadas: Apple M-series (M3 Max con 64 GB es la referencia medida); no requiere GPU NVIDIA.
- Cabe en GPU consumer: si, en Macs con Apple Silicon de 32 GB o mas; no esta pensado para GPUs consumer NVIDIA en este formato (MLX es exclusivo de Apple Silicon).
- Opciones de despliegue: `mlx-lm` (CLI `mlx_lm.generate` y servidor `mlx_lm.server` compatible con OpenAI); requiere una version reciente de `mlx-lm` con soporte para `inkling2_loop` (PR #2086 o posterior).
- Latencia y throughput: ~5,8 tokens por segundo en single-stream sobre Apple M3 Max (64 GB) segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento astronomico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tyche-1-mlx-4bit | no disponible | no disponible | NASA ExoMiner TOI 95,0%; Astro2Method-50 78,0% | Apache 2.0 | Hugging Face (MLX, Apple Silicon) |
| tyche-1 (NVFP4) | no disponible | no disponible | NASA ExoMiner TOI 95,0%; Astro2Method-50 86,0% | Apache 2.0 | Hugging Face (NVFP4, NVIDIA) |
| Modelos generalistas de 7B-14B | 7B-14B tipico | 8K-128K tipico | no disponible (no especializados) | variable | Hugging Face |

No se dispone de datos de modelos especializados en astronomia comparables en la informacion proporcionada; la comparativa mas directa es con el propio modelo padre tyche-1 en NVFP4, que ofrece 8 puntos mas en Astro2Method-50 a cambio de requerir hardware NVIDIA y ocupar 2,86 GB mas.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo esta especializado en astronomia y astrofisica; su rendimiento en tareas generales de lenguaje no esta documentado y previsiblemente sera inferior al de modelos generalistas del mismo tamano.
- Riesgo de alucinacion en contenido cientifico: como todo LLM, puede generar codigo Astropy o afirmaciones astronomicas plausibles pero incorrectas; se recomienda validar la salida en entornos de produccion.
- La cuantizacion 4-bit introduce una perdida medible de 8 puntos porcentuales en Astro2Method-50 respecto al modelo padre NVFP4; para tareas sensibles a la precision conviene usar el modelo padre en hardware NVIDIA.
- Requiere una version reciente de `mlx-lm` con soporte para `inkling2_loop` (PR #2086+); versiones antiguas no cargaran el modelo.
- El recuento de parametros no esta verificado y no se debe inferir el tamano del modelo a partir de los 17,33 GB del repositorio.
- Licencia Apache 2.0: permite uso comercial con atribucion; revisar los archivos `LICENSE` y `NOTICE` del repositorio.
- El modelo fue creado en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas que requieran ventanas largas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tyche-space/tyche-1-mlx-4bit
- Modelo base: https://huggingface.co/tyche-space/tyche-1
- DOI del release base: https://doi.org/10.57967/hf/12508
- Web del proyecto y guia de prompting: https://tychelabs.space
- PR de soporte `inkling2_loop` en mlx-lm: PR #2086 de mlx-lm (referenciado en la model card)
