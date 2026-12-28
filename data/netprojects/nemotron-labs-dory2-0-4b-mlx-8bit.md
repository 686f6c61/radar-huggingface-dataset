# netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit

## Resumen

Nemotron-Labs Dory 2.0 4B es un modelo de lenguaje de 4.000 millones de parámetros desarrollado por NVIDIA (en su línea Nemotron Labs) con una arquitectura poco habitual: un bloque compartido de 24 capas que se ejecuta entre una y cuatro veces por cada token. Esta naturaleza "looped" permite que un único checkpoint intercambie velocidad por precisión en tiempo de inferencia, sin necesidad de cargar un segundo modelo.

La versión aquí descrita es una cuantización a 8 bits en formato MLX, realizada por Paris Michalas (NetProjects, sin afiliación con NVIDIA), pensada para Macs con Apple Silicon. El modelo base es `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`. Soporta contextos validados de hasta 256.000 tokens, razonamiento explícito activado por defecto (etiquetas think) y llamadas a herramientas, y está orientado a tareas de razonamiento, matemáticas, agentes y programación.

Su relevancia ahora radica en que demuestra que una arquitectura recurrente con capas compartidas puede competir en benchmarks exigentes (AIME25, SWE-bench Verified, GPQA) con un presupuesto de parámetros de 4B, y en que la variante MLX 8-bit mantiene el 98,3 % de coincidencia del siguiente token respecto al BF16 original con una huella de memoria de 5,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con bloque recurrente compartido de 24 capas (mezcla de capas recurrentes Gated DeltaProduct y 6 capas de atención), con 1 a 4 bucles por token |
| Parametros totales | 4B (según el nombre del modelo; recuento de parámetros no verificado en el repo MLX) |
| Parametros activos | no disponible (no es un MoE, sino un modelo recurrente con capas compartidas) |
| Longitud de contexto | hasta 256.000 tokens (validado por NVIDIA) |
| Tipos de cuantizacion | 8 bits (esta build); el autor ofrece también 6 bits, BF16 y GGUF de llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (`openmdw-1.1`) |
| Formato de pesos | safetensors (formato MLX, librería `ml-`mlx`), requiere `--trust-remote-code` por incluir `dory2.py` |

## Arquitectura y entrenamiento

Dory 2.0 es un modelo de lenguaje recurrente ("looped") de 4B parámetros. En lugar de un apilamiento lineal de capas únicas, utiliza un bloque compartido de 24 capas que se ejecuta de 1 a 4 veces por token. Las capas combinan mecanismos recurrentes Gated DeltaProduct con seis capas de atención convencional, un diseño híbrido que busca equilibrar coste computacional y capacidad de modelado de secuencias largas. La longitud de contexto validada por NVIDIA llega a los 256K tokens.

El número de bucles no modifica los pesos: es un parámetro de ejecución configurable mediante la variable `DORY2_LOOPS`, el argumento `model_config={"n_recurrent_loops": N}` en Python o `model.set_loops(N)` entre peticiones. Según NVIDIA, más bucles mejoran la precisión del razonamiento y además reducen el número de tokens necesarios para completar una respuesta. El modelo piensa antes de responder por defecto (etiquetas think) y soporta tool calling. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se usó RLHF o DPO. La cuantización MLX 8-bit de esta build consigue un 98,3 % de coincidencia de siguiente token con el BF16 de referencia y un KL de 0,0015 sobre 8.192 posiciones de documentos y código no usados en la creación de las builds.

## Capacidades

- Generación de texto y razonamiento explícito (modo thinking activado por defecto; desactivable con `enable_thinking: false`).
- Razonamiento matemático de competición: AIME25, AIME26, IMO-AnswerBench.
- Programación y tareas de ingeniería: SciCode, SWE-bench Verified (65,5 a 4 bucles), Terminal-Bench 2.1.
- Llamadas a herramientas / function calling, con salida estructurada en el campo `tool_calls` del servidor compatible con OpenAI.
- Razonamiento multi-paso y comportamiento de agente (τ³-Banking, GDPval).
- Conocimiento experto y científico (GPQA, HLE).
- Control de coste/calidad mediante el número de bucles (1 a 4) sin cambiar de checkpoint.
- Caché de atención optimizada: modo `last_loop` que mantiene el uso de memoria de caché al tamaño de 1 bucle independientemente del número de bucles.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente de razonamiento matemático en Mac local: con 4 bucles, AIME25 alcanza 94,6 y AIME26 93,4, por lo que puede resolver problemas de competición en un portátil Apple Silicon sin depender de la nube, usando `DORY2_LOOPS=4`.
- Agente de programación y edición de código: SWE-bench Verified de 65,5 con 4 bucles y soporte de tool calling permiten integrarlo en flujos que editan repositorios y ejecutan comandos; el modo `last_loop` de caché mantiene el consumo de memoria contenido.
- Automatización de tareas de terminal: Terminal-Bench 2.1 de 30,8 a 3 bucles lo hace apto para agentes que interactúan con shells y utilidades de línea de comandos en un entorno controlado.
- Servidor OpenAI-compatible para prototipos de agentes: `mlx_lm.server` expone campo `reasoning` y `tool_calls`, de modo que se puede conectar un cliente estilo OpenAI y alternar bucles entre peticiones sin reiniciar el modelo.
- Procesamiento de documentos largos: con contextos validados de hasta 256K tokens, puede resumir o responder preguntas sobre contratos, informes o bases de código extensas en una sola pasada.
- Investigación científica asistida: GPQA de 75,6 y SciCode lo sitúan como apoyo para consultas técnicas de dominio científico con razonamiento verificable.
- Evaluación de precisión frente a rendimiento en un mismo modelo: útil en investigación para estudiar el efecto del número de bucles (1 a 4) sobre precisión y número de tokens generados, cambiando solo la configuración de ejecución.
- Despliegue en MacBook Pro con M5 Max o superior: rendimiento medido de 111/77/48 tokens por segundo a 1/2/4 bucles con 5,1 GB de memoria pico, lo que permite uso interactivo en local.

## Benchmarks y rendimiento

Resultados publicados por NVIDIA en su model card (según la model card de esta build):

| Benchmark | 1 bucle | 2 bucles | 3 bucles | 4 bucles |
|---|---|---|---|---|
| GDPval (Elo) | 651 | 878 | 941 | 943 |
| τ³-Banking | 10,7 | 18,4 | 20,0 | 19,7 |
| Terminal-Bench 2.1 | 14,5 | 25,8 | 30,8 | 30,1 |
| HLE | 8,5 | 13,7 | 15,7 | 15,8 |
| GPQA | 65,7 | 72,5 | 74,6 | 75,6 |
| AIME25 | 74,8 | 91,4 | 93,2 | 94,6 |
| AIME26 | 72,8 | 89,6 | 91,4 | 93,4 |
| IMO-AnswerBench | 59,2 | 76,6 | 81,4 | 82,8 |

Métricas de calidad de la cuantización MLX 8-bit frente al BF16 de referencia (2 bucles, 8.192 posiciones):

| Build | Descarga | Coincidencia siguiente token vs BF16 | KL vs BF16 | Velocidad 1/2/4 bucles | Memoria pico |
|---|---|---|---|---|---|
| 6-bit | 3,41 GB | 96,3 % | 0,0058 | 128 / 88 / 54 tok/s | 4,1 GB |
| 8-bit (esta) | 4,39 GB | 98,3 % | 0,0015 | 111 / 77 / 48 tok/s | 5,1 GB |
| BF16 | 8,25 GB | referencia | referencia | 64 / 46 / 29 tok/s | 8,9 GB |

Medido en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026, con una petición generando 128 tokens. La implementación MLX reproduce el comportamiento de llama.cpp con el GGUF BF16 de NVIDIA en float32 (informe de KL en torno a 0,000001).

## Requisitos de hardware

- VRAM/ memoria unificada estimada para esta build 8-bit: 5,1 GB de memoria pico en mlx-lm.
- Alternativas del propio autor: 6-bit con 4,1 GB, BF16 con 8,9 GB, GGUF de llama.cpp entre 1,83 y 4,39 GB.
- GPU recomendadas: Apple Silicon (mlx); rendimiento medido en MacBook Pro M5 Max de 128 GB. No se han publicado requisitos para GPUs NVIDIA en esta build MLX concreta.
- Cabe en consumer GPU: sí, en equipos con Apple Silicon y al menos ~6-9 GB de memoria unificada disponibles; el modo de caché `last_loop` mantiene la memoria de caché al tamaño de 1 bucle independientemente del número de bucles.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2, con `--trust-remote-code`), `mlx_lm.server` (API compatible con OpenAI), `mlx-serve` (soporte desde el PR #2053, disponible en main desde el 27 de diciembre de 2026) y GGUF para `llama.cpp` en una build separada del mismo autor.
- Latencia/throughput medidos: 111 / 77 / 48 tokens por segundo a 1 / 2 / 4 bucles en M5 Max, con 128 tokens generados por petición.
- Nota: la longitud de contexto validada por NVIDIA es de 256K tokens, pero el consumo de memoria crece con el contexto; con contextos muy largos y varios bucles se recomienda activar `DORY2_KV_CACHE=last_loop`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs Dory2.0 4B (esta build MLX 8-bit) | 4B | hasta 256K (validado por NVIDIA) | AIME25 94,6; GPQA 75,6; SWE-bench Verified 65,5 (4 bucles) | OpenMDW 1.1 | Apple Silicon (MLX); BF16 y GGUF del mismo autor |
| Nemotron-Labs Dory2.0 4B 6-bit (misma familia) | 4B | igual | Referencia aproximada: 96,3 % coincidencia vs BF16 | OpenMDW 1.1 | MLX; menos memoria (4,1 GB), mayor velocidad (128 tok/s a 1 bucle) |
| Nemotron-Labs Dory2.0 4B BF16 (referencia NVIDIA) | 4B | igual | referencia de cuantización | OpenMDW 1.1 | Nuevo; requiere `trust_remote_code` |
| Otros modelos 4B de razonamiento (p. ej. Gemma, Qwen de tamaño similar) | ~4B | no disponible | no disponible en la información proporcionada | diversas | no disponible |

No se dispone en la información proporcionada de comparativas externas frente a otros modelos 4B; la comparativa disponible es la de builds y cuantizaciones de la misma familia.

## Limitaciones y advertencias

- Modelo cuantizado a 8 bits: aunque retiene el 98,3 % de coincidencia con el BF16 y un KL de 0,0015, puede mostrar degradaciones puntuales en tareas muy sensibles frente al original.
- El modelo base requiere `trust_remote_code`; `dory2.py` (implementación MLX de la arquitectura) se ejecuta desde el propio repo, lo que implica confianza en el código del autor de la build.
- Idiomas soportados no disponibles en la información proporcionada: no conviene asumir calidad multilingüe.
- Alucinación: como cualquier LLM, puede generar contenido plausible pero incorrecto; los bucles adicionales reducen pero no eliminan el riesgo.
- Licencia OpenMDW 1.1: conviene revisar los términos concretos antes de usos comerciales; no se dispone aquí de un resumen del texto de la licencia.
- El usuario debe gestionar manualmente el número de bucles: más bucles mejoran precisión pero reducen velocidad (48 tok/s a 4 bucles frente a 111 a 1 bucle en M5 Max).
- El modo de caché `last_loop` es un ahorro de memoria con compromiso: mantiene la memoria al tamaño de 1 bucle, lo que puede afectar a la precisión de la atención en contextos muy largos si se compara con el cache completo.
- No hay datos publicados sobre sesgos del modelo ni sobre idiomas distintos del inglés (pipeline y benchmarks en inglés).
- Los benchmarks publicados provienen de la model card de NVIDIA y de la medición del autor de la build; no están verificados de forma independiente en esta ficha.
- No está afiliado a NVIDIA; el autor es un desarrollador independiente (NetProjects).
- No se ha publicado el recuento exacto de parámetros en el repo MLX; el tamaño de 4B proviene del nombre del modelo.

## Enlaces

- Repo Hugging Face (esta build): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Modelo base BF16 (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Build 6-bit del mismo autor: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build BF16 MLX del mismo autor: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-bf16
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- NetProjects: https://netprojects.com
- mlx-serve (repositorio): https://github.com/ddalcu/mlx-serve
- PR #2053 de mlx-serve (soporte de esta build): https://github.com/ddalcu/mlx-serve/pull/2053
