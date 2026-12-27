# superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10 es un empaquetado precompilado para ejecucion de inferencia del modelo DeepSeek-V4.1-Flash-1214 en cuantizacion EXL3 (3,05 bits por peso en los expertos enrutados), publicado por superbolt-labs. No es un modelo entrenado desde cero: es un "runtime core" listo para servir que combina los pesos cuantizados del modelo base con los graficos CUDA precompilados, cabeceras de decodificacion especulativa DSpark y un almacen de Engrams en SSD NVMe, todo orientado a un hardware muy concreto: dos nodos NVIDIA GB10 (DGX Spark) con memoria unificada de 256 GB y interconexion ConnectX-7 RoCE en topologia tensor-parallel 2.

El objetivo del paquete es reducir la barrera de despliegue de un modelo de la familia DeepSeek V4.1 en un cluster de dos GB10 consumer/prosumer, con un contexto maximo de 1.048.576 tokens y una cache KV en FP4 nativo de 3,66 millones de tokens agrupados (3,1 GiB). El repositorio ocupa 432,1 GB y la licencia declarada es MIT, lo que facilita su uso comercial sujeto a la licencia del modelo base.

Es relevante ahora porque demuestra un patron de despliegue de modelos de razonamiento de gran escala sobre hardware Blackwell con memoria unificada, delegando los Engrams (embeddings posicionales y tablas auxiliares) a NVMe para liberar VRAM, e incorporando vision y decodificacion especulativa nativa en MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo DeepSeek V4.1 (MoE segun el modelo base; detalles de capas no disponibles) |
| Parametros totales | no disponible (el recuento del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion |
| Tipos de cuantizacion | EXL3 a 3,05 bpw en expertos enrutados; FP8 nativo en atencion, capas compartidas y vision; MXFP4 nativo en cabeceras draft `mtp.0..2`; Engrams FP8 sin cuantizar en SSD |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (payload Flare v2, 99 archivos, 402,41 GiB totales) |

## Arquitectura y entrenamiento

El paquete se construye a partir de `superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3`, que a su vez deriva de `deepseek-ai/DeepSeek-V4.1-Flash-1214`. La cuantizacion EXL3 se aplica solo a los expertos enrutados del bloque MoE (3,05 bpw), mientras que la atencion, las capas compartidas y la torre de vision mantienen precision FP8 nativa. Las cabeceras de borrador DSpark `mtp.0..2` se conservan en MXFP4 nativo para la decodificacion especulativa con `draft_tokens=7` y verificacion empaquetada adaptativa de ancho 1 a 8. Los Engrams (PLE) se almacenan sin cuantizar en formato FP8 sobre NVMe, con una cache de filas de 128 MiB y prefetch con lookahead, de modo que no consumen VRAM.

La verificacion de calidad reportada por el autor es una auditoria Dual-KLD sobre el repositorio de cuantizacion base: KLD medio de 0,0406 en seis dominios, 0,0487 en WikiText-2 y un suelo de ruido de 0,0061. El runtime es Flare v0.7.5 para el cluster `gb10-tp2` con kernels autotuneados para SM121 (103 grafos CUDA, 1.728 kernels). No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en el modelo base DeepSeek V4.1 (capacidades concretas del base no detalladas en la informacion disponible).
- Vision integrada (`text+image->text`), con concurrencia de imagen 1 y soporte de hasta 67M pixeles.
- Decodificacion especulativa nativa mediante DSpark (`draft_tokens=7`) con verificacion empaquetada adaptativa.
- Contexto largo de hasta 1.048.576 tokens por peticion, con `prefill_chunk` de 2048.
- Servicio concurrente de hasta C=8 peticiones simultaneas con cache KV FP4 agrupada de 3.655.424 tokens.
- Almacenamiento de Engrams fuera de VRAM en SSD NVMe, con cache de filas y prefetch.
- Soporte de tool calling / function calling y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos en un cluster DGX Spark: la ventana de 1.048.576 tokens permite procesar libros completos, expedientes o bases de codigo enteras en una sola peticion sin troceado, algo impracticable en modelos con contextos de 128k.
- Procesamiento por lotes de alta concurrencia: con C=8 y 3,66M tokens de cache KV agrupada, sirve hasta 8 conversaciones simultaneas con ~15,7-16,5 tok/s por usuario a contexto corto o 8k, util para backends de atencion al cliente internos.
- Revision de imagenes tecnicas: la torre de vision permite describir diagramas, capturas de pantalla o planos en flujos de documentacion tecnica, con `image_concurrency=1` como limite practico.
- Despliegue on-premise soberano: al ser un paquete autocontenido con runtime precompilado para 2x GB10 y licencia MIT, encaja en entornos con requisitos de residencia de datos donde no se puede depender de APIs externas.
- Prototipado de agentes con razonamiento multi-paso: el modelo base DeepSeek V4.1 y la decodificacion especulativa DSpark reducen la latencia en generaciones largas, adecuado para bucles de planificacion y ejecucion de herramientas (aunque el soporte de tool calling debe verificarse en el modelo base).
- Evaluacion de tecnicas de cuantizacion: el paquete incluye auditorias KLD por dominio que permiten comparar EXL3 3,05 bpw frente a otras cuantizaciones del mismo modelo base en un entorno reproducible.

## Benchmarks y rendimiento

Rendimiento de inferencia medido por el autor en 2x NVIDIA DGX Spark (GB10, TP=2, RoCE directo 200GbE), `C=8` con autotune SM121, DSpark `draft_tokens=7`, contexto maximo 1.048.576 y Engrams en NVMe:

| Contexto | Prompt (tokens) | TTFT | Prefill (tok/s) | vs. C=16 sin autotune |
|---|---:|---:|---:|---:|
| 8k | 8.191 | 2,29 s | 3.570 | +4,8 % |
| 32k | 32.254 | 8,40 s | 3.839 | +2,2 % |
| 64k | 64.355 | 16,72 s | 3.849 | +7,7 % |
| 128k | 128.520 | 32,38 s | 3.969 | +0,7 % |

Decode sostenido agregado (tok/s) segun concurrencia:

| Contexto | C=1 | C=2 | C=4 | C=8 |
|---|---:|---:|---:|---:|
| 0 (corto) | 42,1 | 66,3 (33,2/u) | 89,2 (22,3/u) | 125,8 (15,7/u) |
| 8k | 41,7 | 62,1 (31,1/u) | 85,1 (21,3/u) | 131,6 (16,5/u) |
| 32k | 39,6 | 63,8 (31,9/u) | 93,8 (23,5/u) | 118,3 (14,8/u) |

Carga de pesos desde NVMe: 106,8 GiB por rank en 22,1 s (4,83 GiB/s), mas 1,5 s para subir 103 grafos CUDA. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible; solo la auditoria KLD mencionada en arquitectura.

## Requisitos de hardware

- Hardware objetivo: 2x NVIDIA GB10 (DGX Spark, SM121) con 256 GB de memoria unificada y ConnectX-7 RoCE en modo TP=2, con dos railes directos por peer (`rocep1s0f0`, `roceP2p1s0f0`).
- VRAM efectiva: 213,6 GiB de pesos y grafos repartidos en TP2 (106,8 GiB por rank), mas 3,1 GiB para la cache KV FP4; los Engrams (188,8 GiB) residen en SSD NVMe con 128 MiB de cache de filas en GPU.
- No cabe en una GPU consumer convencional (RTX 4090, 24 GB): el paquete esta dimensionado para dos GB10; su uso en otras configuraciones no esta documentado.
- Opciones de despliegue: runtime Flare v0.7.5 (`gb10-tp2-cluster`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: TTFT de 2,29 s a 8k y 32,38 s a 128k; decode de 42,1 tok/s con C=1 y 125,8-131,6 tok/s agregados con C=8.
- Almacenamiento: se requieren aproximadamente 432,1 GB de disco para el repositorio, con lectura secuencial de ~4,8 GiB/s durante la carga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10 | no disponible | 1.048.576 | EXL3 3,05 bpw + FP8/MXFP4 nativo | MIT | Hugging Face (superbolt-labs) |
| DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | EXL3 3,05 bpw | MIT (segun repo derivado) | Hugging Face (superbolt-labs) |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | pesos originales | no disponible | Hugging Face (deepseek-ai) |

No se dispone de datos de parametros, benchmarks ni contexto de los modelos comparados mas alla de lo indicado; cualquier comparativa de rendimiento entre ellos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta especificamente optimizado para 2x GB10 (SM121) con el runtime Flare v0.7.5; no es portable a otras stacks de inferencia sin reconversion, y los graficos CUDA precompilados son especificos de esa arquitectura.
- Sesgos conocidos: no disponible (no se documentan evaluaciones de sesgo del modelo base ni de la cuantizacion).
- Riesgo de alucinacion: no disponible; la auditoria KLD (0,0406 de media, 0,0487 en WikiText-2) mide fidelidad distribuida frente al modelo no cuantizado, no correccion factual.
- La cuantizacion EXL3 a 3,05 bpw en expertos enrutados introduce degradacion acumulada que debe validarse en la tarea concreta antes de produccion.
- Idiomas soportados y comportamiento multilingue: no disponible.
- Restricciones de licencia: el paquete declara MIT, pero el uso comercial esta sujeto tambien a la licencia del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, que no se detalla en la informacion proporcionada; verificar antes de desplegar.
- Con concurrencia C=8 el throughput por usuario baja a 14,8-16,5 tok/s; para aplicaciones interactivas puede ser insuficiente.
- Los Engrams residen en NVMe, por lo que el rendimiento depende de la latencia del SSD y de la efectividad del prefetch.
- No hay resultados de benchmarks academicos publicados para este paquete; las cifras disponibles son exclusivamente de rendimiento y KLD.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10
- Repositorio de cuantizacion base: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Recursos graficos del repositorio (benchmarks de velocidad, ajuste KV, auditoria KLD y arquitectura): carpeta `assets/` del repositorio en Hugging Face.
