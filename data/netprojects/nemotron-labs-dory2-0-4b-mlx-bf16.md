# netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16

## Resumen

Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA Labs, publicado en su version BF16 original y redistribuido aqui por NetProjects (Paris Michalas) como build MLX para Apple Silicon. Su rasgo distintivo es que se trata de un modelo "looped": un mismo bloque compartido de 24 capas se ejecuta entre 1 y 4 veces por cada token generado, de modo que un unico checkpoint permite intercambiar velocidad por precision sin cargar un segundo modelo.

La arquitectura combina capas recurrentes Gated DeltaProduct con seis capas de atencion, y NVIDIA ha validado ventanas de contexto de hasta 256K tokens. El modelo piensa antes de responder por defecto (etiquetas think) y soporta tool calling, lo que lo orienta a tareas de razonamiento, agentes y codigo. Con 4 loops NVIDIA reporta 94,6 en AIME25 y 65,5 en SWE-bench Verified, cifras notables para un modelo de 4B.

Este repositorio concreto contiene los pesos bf16 originales de NVIDIA convertidos a MLX (8,25 GB), siendo la referencia frente a los builds cuantizados a 6 y 8 bits del mismo autor. Es relevante ahora porque permite ejecutar un modelo de razonamiento con contexto de 256K en Macs con Apple Silicon mediante `mlx-lm`, con tool calls funcionales y control del numero de loops en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con bloque compartido de 24 capas (looped model): capas recurrentes Gated DeltaProduct mas 6 capas de atencion |
| Parametros totales | 4B (segun la denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256K tokens (validado por NVIDIA) |
| Tipos de cuantizacion | bf16 (este build); el autor publica tambien builds MLX 6-bit y 8-bit y GGUF para llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (licencia "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX, bf16), con codigo custom `dory2.py` incluido en el repo |
| Libreria | mlx-lm 0.32.2 |
| Tamano del repo | 8,2 GB (descarga 8,25 GB) |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |

## Arquitectura y entrenamiento

Dory 2.0 emplea un diseno de modelo recurrente o "looped": un bloque compartido de 24 capas se aplica de una a cuatro veces por token, configurable al cargar el modelo (`n_recurrent_loops`, variable `DORY2_LOOPS` o `model.set_loops()`). Dentro del bloque se mezclan capas recurrentes Gated DeltaProduct con seis capas de atencion clasica, una combinacion hibrida que reduce el coste de atencion en contextos largos. NVIDIA valido contextos de hasta 256K tokens.

El numero de loops no modifica los pesos, por lo que un mismo checkpoint sirve para distintos regimenes de precision y coste: 1 loop para maxima velocidad y 3 o 4 loops para tareas de agentes y codigo. NVIDIA reporta que con mas loops el modelo razona mejor y ademas genera menos tokens hasta terminar. Existe un modo de cache ahorro de memoria (`DORY2_KV_CACHE=last_loop`) que mantiene una unica cache de atencion por capa, de modo que el consumo de cache se mantiene en el tamano de 1 loop independientemente del numero de loops. El modelo piensa antes de responder por defecto (etiquetas think) y soporta tool calling. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (etiquetas think), desactivable mediante `enable_thinking: false`.
- Razonamiento matematico avanzado: NVIDIA reporta 94,6 en AIME25 y 93,4 en AIME26 con 4 loops.
- Generacion y resolucion de codigo: 77,4 en LiveCodeBench v6 y 65,5 en SWE-bench Verified con 4 loops.
- Tool calling / function calling, con las llamadas devueltas en el campo `tool_calls` del servidor compatible con OpenAI.
- Razonamiento multi-paso y uso en agentes: 30,1 en Terminal-Bench 2.1 y 20,0 en τ³-Banking con 3 loops.
- Seguimiento de instrucciones: 76,0 en IFBench con 4 loops.
- Manejo de contexto largo: 73,0 en AA-LCR con 4 loops, sobre ventanas de hasta 256K tokens.
- Conocimiento cientifico y de dominio: 75,6 en GPQA y 35,2 en SciCode con 4 loops.
- Conmutacion de coste/precision en tiempo de ejecucion mediante el numero de loops (1 a 4).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en local para Mac: con 4 loops y tool calling, el modelo puede resolver tareas tipo SWE-bench (65,5) integrandose en flujos de edicion de codigo sobre repositorios, sin depender de la nube.
- Agente de terminal automatizado: su puntuacion de 30,1 en Terminal-Bench 2.1 con 3 loops lo hace apto para tareas de automatizacion de shell y operaciones multi-paso en entornos controlados.
- Razonamiento matematico y cientifico asistido: con 4 loops alcanza 94,6 en AIME25 y 75,6 en GPQA, util para tutoria o verificacion de problemas en un portatil Apple Silicon.
- Atencion al cliente con contexto largo: la ventana de hasta 256K tokens permite mantener historiales extensos de conversacion multi-turno y documentacion de soporte en una sola sesion.
- Procesamiento de documentos largos: el modo `last_loop` de cache KV mantiene el consumo de memoria acotado al de 1 loop, lo que facilita analizar contratos, informes o bases de codigo extensas en equipos con memoria limitada.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone el modelo en el puerto 8080 con campos `reasoning` y `tool_calls`, permitiendo sustituir APIs remotas en prototipos y entornos de desarrollo sin conexion.
- Clasificacion y extraccion estructurada con function calling: el soporte de tool calls permite definir esquemas JSON y obtener salidas estructuradas en pipelines de datos locales.
- Evaluacion e investigacion de modelos looped: al ser el build bf16 de referencia, sirve para medir el efecto del numero de loops (1 a 4) sobre precision y velocidad sin cambiar de checkpoint.

## Benchmarks y rendimiento

Datos de NVIDIA para el modelo BF16 original, segun la model card citada:

| Benchmark | 1 loop | 2 loops | 3 loops | 4 loops |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | 15,7 | 15,8 |
| GPQA | 65,7 | 72,5 | 74,6 | 75,6 |
| AIME25 | 74,8 | 91,4 | 93,2 | 94,6 |
| AIME26 | 72,8 | 89,6 | 91,4 | 93,4 |
| IMO-AnswerBench | 59,2 | 76,6 | 81,4 | 82,8 |
| SciCode | 20,3 | 32,4 | 35,2 | 35,2 |
| LiveCodeBench v6 | 57,8 | 72,8 | 76,0 | 77,4 |
| SWE-bench Verified | 47,1 | 61,5 | 64,1 | 65,5 |
| IFBench | 67,0 | 72,7 | 75,3 | 76,0 |
| AA-LCR | 57,0 | 69,2 | 72,2 | 73,0 |

Rendimiento de este build bf16 medido por el autor en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026, una peticion generando 128 tokens: 64 tok/s con 1 loop, 46 tok/s con 2 loops y 29 tok/s con 4 loops; memoria pico de 8,9 GB. Los builds cuantizados del mismo autor alcanzan 128 / 88 / 54 tok/s (6-bit, 4,1 GB pico) y 111 / 77 / 48 tok/s (8-bit, 5,1 GB pico), con un 96,3 % y un 98,3 % de coincidencia en siguiente token frente a bf16 respectivamente.

## Requisitos de hardware

- VRAM/memoria unificada estimada para este build bf16: 8,9 GB de pico segun la medicion del autor; descarga de 8,25 GB.
- Alternativas cuantizadas del mismo autor: 6-bit con 4,1 GB de pico y 8-bit con 5,1 GB de pico.
- GPU recomendadas: disenado para Apple Silicon (Macs con chip M); el autor midio en un MacBook Pro M5 Max de 128 GB. No se proporcionan datos para GPUs NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con al menos unos 10 GB de memoria unificada para bf16, o unos 5 GB con los builds 6/8-bit. No hay datos de consumo en RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: `mlx-lm` 0.32.2 con `--trust-remote-code` (carga `dory2.py`), `mlx_lm.generate` para CLI y `mlx_lm.server` como servidor compatible con OpenAI. El autor publica tambien un build GGUF para llama.cpp (1,83 a 4,39 GB).
- Latencia y throughput: 64 / 46 / 29 tok/s con 1 / 2 / 4 loops en M5 Max para este build bf16; 128 / 88 / 54 tok/s (6-bit) y 111 / 77 / 48 tok/s (8-bit).
- Memoria de cache KV: el modo `DORY2_KV_CACHE=last_loop` mantiene el consumo de cache al nivel de 1 loop sea cual sea el numero de loops.

## Comparativa con modelos similares

La model card de NVIDIA incluye una tabla completa que compara Dory 2.0 4B con Qwen3.5, Gemma4 y Qw (nombre truncado en la informacion disponible); no se dispone de los valores concretos de esa comparativa.

| Modelo | Parametros | Contexto | Razonamiento configurable | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory 2.0 4B (este build, MLX bf16) | 4B | 256K | Si (1-4 loops) | OpenMDW 1.1 | Hugging Face, MLX y GGUF |
| Nemotron-Labs Dory 2.0 4B (BF16 original de NVIDIA) | 4B | 256K | Si (1-4 loops) | OpenMDW 1.1 | Hugging Face |
| Qwen3.5 | no disponible | no disponible | no disponible | no disponible | mencionado en la model card de NVIDIA |
| Gemma4 | no disponible | no disponible | no disponible | no disponible | mencionado en la model card de NVIDIA |

## Limitaciones y advertencias

- Build no oficial: NetProjects no esta afiliado a NVIDIA; es una conversion MLX de los pesos BF16 originales. La referencia canonica es el repositorio de NVIDIA.
- Requiere `--trust-remote-code` y la libreria `mlx-lm==0.32.2`: el codigo `dory2.py` se ejecuta desde el repositorio, con el riesgo de seguridad que implica confiar en codigo remoto.
- Exclusivo de Apple Silicon (MLX): no es desplegable directamente en GPUs NVIDIA o AMD; para ello existe el build GGUF del mismo autor o los pesos BF16 originales.
- El recuento de parametros de 4B no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.
- El coste por token crece con el numero de loops: 29 tok/s con 4 loops frente a 64 tok/s con 1 loop en el hardware medido, aunque NVIDIA reporta que el modelo suele necesitar menos tokens para terminar.
- El modo de razonamiento esta activado por defecto, lo que incrementa el numero de tokens generados; debe desactivarse explicitamente si no se desea.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de conocimiento abierto (HLE de 15,8 con 4 loops) y en contextos muy largos.
- Idiomas soportados no disponibles: no hay garantia documentada de calidad multilingue fuera del ingles.
- Licencia OpenMDW 1.1: deben revisarse sus terminos antes de uso comercial; la model card la etiqueta como "other".
- Sesgos conocidos: no disponible.
- Los benchmarks son cifras de NVIDIA para el modelo BF16 original; no se han verificado de forma independiente para este build MLX, aunque el autor reporta coincidencia de siguiente token del 96,3 % (6-bit) y 98,3 % (8-bit) frente a bf16 y equivalencia con llama.cpp en float32.

## Enlaces

- Repositorio Hugging Face de este build: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16
- Modelo base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build MLX 6-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del autor (NetProjects): https://netprojects.com
