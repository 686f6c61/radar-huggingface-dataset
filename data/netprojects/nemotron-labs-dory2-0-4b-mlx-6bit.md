# netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit

## Resumen

Nemotron-Labs-Dory2.0-4B-MLX-6bit es una cuantizacion en 6 bits para Apple Silicon del modelo NVIDIA Nemotron-Labs Dory 2.0 4B, un modelo de lenguaje de 4.000 millones de parametros con arquitectura "looped": un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por token. Esta build, publicada por netprojects (Paris Michalas, NetProjects), ocupa 3,41 GB e incluye una implementacion propia de la arquitectura en MLX (`dory2.py`) que requiere `trust_remote_code`.

La relevancia de esta ficha radica en que permite ejecutar en un Mac con 8 GB de memoria un modelo de razonamiento y tool calling con contextos declarados de hasta 256K tokens, ajustando el numero de loops en tiempo de ejecucion (1 a 4) para intercambiar velocidad por precision sin cambiar de checkpoint. Segun NVIDIA, con cuatro loops el modelo alcanza 94,6 en AIME25 y 65,5 en SWE-bench Verified.

La build esta orientada al ecosistema MLX (`mlx-lm`), no es compatible con vLLM ni llama.cpp, y su licencia es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped": bloque compartido de 24 capas ejecutado de 1 a 4 veces por token; mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atencion |
| Parametros totales | 4B (segun el nombre del modelo base; el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 256K tokens validados por NVIDIA (segun la model card) |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien builds de 8 bits, bf16 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx (`mlx-lm==0.32.2`) |
| Tamano del repo | 3,4 GB |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Loops por defecto | 2 (recomendado por NVIDIA) |
| Memoria pico | 4,1 GB (medido por el autor en MacBook Pro M5 Max) |

## Arquitectura y entrenamiento

Dory 2.0 es un modelo de lenguaje de NVIDIA de 4.000 millones de parametros con una arquitectura "looped" en la que un unico bloque de 24 capas se reaplica entre una y cuatro veces por token. Dentro del bloque se combinan capas recurrentes Gated DeltaProduct con seis capas de atencion, lo que reduce el coste de atencion frente a un transformer denso equivalente. El numero de loops no modifica los pesos: se selecciona al cargar el modelo (`n_recurrent_loops`) o mediante la variable de entorno `DORY2_LOOPS`. Existe tambien un modo de cache ahorro de memoria (`DORY2_KV_CACHE=last_loop`) que mantiene una sola cache de atencion por capa, de modo que el consumo de cache se mantiene en el nivel de 1 loop independientemente del numero de loops.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. Si se indica que el modelo piensa antes de responder por defecto (etiquetas think) y que soporta tool calling. El autor de la build MLX declara haber verificado que su implementacion en MLX reproduce exactamente el siguiente token de la GGUF BF16 de NVIDIA ejecutada con llama.cpp en float32, en 1, 2 y 4 loops (KL aproximada de 0,000001).

## Capacidades

- Generacion de texto conversacional con modo de razonamiento activado por defecto (etiquetas think); se puede desactivar con `enable_thinking: false` en la configuracion del chat template.
- Razonamiento matematico de competicion: AIME25, AIME26, IMO-AnswerBench y GPQA evaluados por NVIDIA.
- Generacion y resolucion de codigo: LiveCodeBench v6, SciCode y SWE-bench Verified.
- Tool calling / function calling: las llamadas se devuelven en el campo `tool_calls` del servidor OpenAI-compatible de `mlx_lm`.
- Razonamiento multi-paso y uso de agentes: Terminal-Bench 2.1 y tau3-Banking evaluados en la model card.
- Seguimiento de instrucciones (IFBench) y comprension de contexto largo (AA-LCR, contextos declarados de hasta 256K tokens).
- Ajuste de precision frente a velocidad mediante el numero de loops (1 a 4).
- Capacidades multilingues: no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente de programacion local en Mac: con 4 loops y el servidor `mlx_lm.server` (OpenAI-compatible), el modelo puede integrarse en editores o CLIs de agentes en un portatil Apple Silicon, aprovechando su soporte de tool calling y su rendimiento en SWE-bench Verified (65,5 con 4 loops).
- Agente de terminal y automatizacion de tareas: Terminal-Bench 2.1 (30,1 con 4 loops) indica capacidad para tareas de shell multi-paso; se usaria con el modo de razonamiento activado y 3 o 4 loops.
- Resolucion de problemas matematicos y cuantitativos: con AIME25 en 94,6 y GPQA en 75,6 a 4 loops, es adecuado para tutoria o verificacion de ejercicios en local sin depender de la nube.
- Analisis de documentos largos: los 256K tokens de contexto validados permiten resumir o consultar repositorios de codigo o informes extensos, usando `DORY2_KV_CACHE=last_loop` para contener el consumo de cache.
- Prototipado de flujos de razonamiento con presupuesto variable: al elegir 1 loop para respuestas rapidas y 4 loops para tareas complejas sobre el mismo checkpoint, se puede ajustar el coste por consulta en entornos de desarrollo.
- Atencion al cliente o asistentes conversacionales en local: el modelo mantiene conversaciones multi-turno con etiquetas think y tool calling para consultar APIs internas, ejecutandose en un Mac con 8 GB de memoria (4,1 GB de pico en 6 bits).
- Evaluacion e investigacion de arquitecturas looped: el codigo MLX incluido (`dory2.py`) y el parametro de loops permiten estudiar el compromiso precision/velocidad sin reentrenar.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA para el modelo BF16 (reproducidos en la model card de esta build):

| Benchmark | 1 loop | 2 loops | 3 loops | 4 loops |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| tau3-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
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

Metricas de fidelidad de la cuantizacion respecto a bf16, medidas por el autor sobre 8.192 posiciones de documentos y codigo no usados en la creacion de las builds, a 2 loops:

| Build | Descarga | Mismo siguiente token vs bf16 | KL vs bf16 | Velocidad 1/2/4 loops (tok/s) | Memoria pico |
|---|---|---|---|---|---|
| 6-bit (esta build) | 3,41 GB | 96,3% | 0,0058 | 128 / 88 / 54 | 4,1 GB |
| 8-bit | 4,39 GB | 98,3% | 0,0015 | 111 / 77 / 48 | 5,1 GB |
| bf16 | 8,25 GB | referencia | referencia | 64 / 46 / 29 | 8,9 GB |

Velocidades medidas en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026, con una peticion generando 128 tokens.

## Requisitos de hardware

- Inferencia en Apple Silicon exclusivamente: el repo usa la libreria MLX, no hay soporte para CUDA, ROCm ni CPU x86 en esta build.
- Memoria pico medida: 4,1 GB en 6 bits, lo que permite ejecutarlo en Macs con 8 GB de memoria unificada.
- Velocidad medida en M5 Max: 128 tok/s a 1 loop, 88 tok/s a 2 loops y 54 tok/s a 4 loops (128 tokens generados).
- GPU recomendadas: no disponibles; el modelo esta pensado para chips de Apple (M1 en adelante, con memoria unificada suficiente). No se proporcionan requisitos para A100, H100 o RTX 4090.
- Despliegue: `mlx_lm.generate` y `mlx_lm.server` (API OpenAI-compatible) con `mlx-lm==0.32.2` y `--trust-remote-code`. Existe una build GGUF para llama.cpp publicada por el mismo autor, pero esta build concreta no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Ajuste de memoria: `DORY2_KV_CACHE=last_loop` limita la cache de atencion al tamano de 1 loop sea cual sea el numero de loops.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento/codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dory 2.0 4B MLX 6-bit (esta build) | 4B | hasta 256K (declarado) | AIME25 94,6 / SWE-bench Verified 65,5 a 4 loops | openmdw-1.1 | Hugging Face, solo Apple Silicon |
| Dory 2.0 4B MLX 8-bit (mismo autor) | 4B | hasta 256K (declarado) | mismos benchmarks; 98,3% de coincidencia con bf16 | openmdw-1.1 | Hugging Face; 4,39 GB, 5,1 GB de pico |
| Dory 2.0 4B bf16 (mismo autor) | 4B | hasta 256K (declarado) | referencia de fidelidad; 64/46/29 tok/s | openmdw-1.1 | Hugging Face; 8,25 GB, 8,9 GB de pico |
| Dory 2.0 4B BF16 (NVIDIA) | 4B | hasta 256K (declarado) | referencia de NVIDIA para los benchmarks | openmdw-1.1 | Hugging Face |
| Dory 2.0 4B GGUF (mismo autor) | 4B | hasta 256K (declarado) | no disponible en la informacion | openmdw-1.1 | Hugging Face; 1,83 a 4,39 GB, para llama.cpp |

No se dispone de datos de benchmarks ni especificaciones de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `--trust-remote-code` (o `trust_remote_code=True`): el repo incluye codigo de arquitectura propio (`dory2.py`) que se ejecuta al cargar el modelo; conviene revisarlo antes de usarlo en produccion.
- Solo Apple Silicon: no es desplegable en GPUs NVIDIA, AMD ni servidores x86 con esta build.
- La cuantizacion a 6 bits pierde un 3,7% de coincidencia en el siguiente token respecto a bf16 (KL 0,0058); para tareas sensibles a la precision puede ser preferible la build de 8 bits o bf16.
- El numero de loops debe ajustarse por caso de uso: a 1 loop el rendimiento cae de forma marcada (por ejemplo, AIME25 pasa de 94,6 a 74,8 y SWE-bench Verified de 65,5 a 47,1).
- El modelo piensa por defecto (etiquetas think), lo que incrementa el numero de tokens generados y la latencia si no se desactiva.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion en la informacion disponible; los resultados en HLE (15,8 a 4 loops) indican limitaciones en conocimiento avanzado.
- Idiomas soportados no disponibles: no se puede asumir un buen rendimiento multilingue sin evaluacion previa.
- Licencia OpenMDW 1.1: es una licencia "other" distinta de Apache 2.0 o MIT; deben revisarse sus terminos (enlazados en la model card) antes de un uso comercial.
- El autor de la build no esta afiliado a NVIDIA; los benchmarks son los publicados por NVIDIA para el modelo BF16, no mediciones independientes de esta cuantizacion.
- El recuento de parametros del repo no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- Fecha de creacion del repo: 23 de diciembre de 2026; el modelo cuenta con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Modelo base (NVIDIA, BF16): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build MLX 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build MLX bf16: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Sitio del autor: https://netprojects.com
