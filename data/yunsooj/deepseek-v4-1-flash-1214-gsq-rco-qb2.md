# yunsooJ/DeepSeek-V4.1-Flash-1214-GSQ-RCO-QB2

## Resumen

Este repositorio no contiene un modelo entrenado nuevo, sino un paquete de despliegue (`tt-model` v5.1, `kind: http-server`) publicado por el usuario yunsooJ que sirve el checkpoint `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF` sobre hardware Tenstorrent QuietBox 2 (2x P300c, 4 ASICs Blackhole, 480 tiles Tensix, 2.400 nucleos RISC-V, 128 GiB de GDDR6). El modelo servido es DeepSeek-V4.1-Flash-1214, con 748,5B parametros en formato MoE cuantizado (`IQ1_M` en 5 shards, Engram `IQ4_NL` y DSpark-3 `MXFP4`).

La relevancia del paquete reside en la ingenieria de inferencia: expone los 4 chips como un acelerador simetrico TP=4 con los 15.744 expertos residentes en GDDR6 (0 carriles de expertos en CPU) y consigue 85,10 tok/s de media y 112,47 tok/s de pico con `--experts 6`. Se apoya en firmware bare-metal propio para Blackhole (bh-gsq-tp4 M7.2, Apache-2.0) y en el runtime Strata (MIT) con un motor CPU Zen 5 AVX-512 para atencion dispersa y prefill.

El repo ocupa 0,1 GB porque los pesos no se empaquetan en la imagen: se descargan de Hugging Face a la cache `HF_HOME` en el primer arranque y el pack TP=4 de ~123 GiB se construye una vez (~6 min) en el volumen persistente `/weight-cache`, recargando en caliente en ~26 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (checkpoint DeepSeek-V4.1-Flash-1214) con atencion dispersa y modulos Engram y DSpark-3; paquete de despliegue en Tenstorrent Blackhole |
| Parametros totales | 748,5B (15.744 expertos: 15.360 principales + 384 DSpark-3) |
| Parametros activos | no disponible (la model card no detalla el numero de expertos activos por token) |
| Longitud de contexto | no disponible (los perfiles mencionan 8k, p. ej. `tp4-8k-e6-fast-chat`, sin especificar el maximo) |
| Tipos de cuantizacion | GSQ-RCO `IQ1_M` (modelo principal, 5 shards, ~114,2 GiB), Engram `IQ4_NL` (103 GiB), DSpark-3 `MXFP4` (8,0 GiB); tiering interno `BFP2_b` + ternario `BH-TQ1_75` a 1,75 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (paquete); checkpoint base bajo MIT segun la model card |
| Formato de pesos | GGUF (checkpoint base) + contenedor OCI `tt-model` v5.1 con pack TP=4 en `/weight-cache` |

## Arquitectura y entrenamiento

El checkpoint subyacente es un transformer MoE de 748,5B parametros distribuido en 15.744 expertos, complementado con un modulo Engram (cuantizado a `IQ4_NL`) y un drafter DSpark-3 (`MXFP4`), que sugiere decodificacion especulativa. La model card no proporciona datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; el autor del paquete no es el entrenador del modelo, sino el integrador del despliegue.

La contribucion tecnica esta en el motor de inferencia: arquitectura TP=4 simetrica virtual sobre 4 chips Blackhole (5,73x en decode y 29,5x en TTFT de 1K frente a PP=4), tiering hibrido Decode-Zipf que coloca los 2.828 expertos mas calientes en `BFP2_b` (~60% de acierto en decode) y los 12.916 restantes en ternario `BH-TQ1_75` desempaquetado al vuelo por los nucleos RISC-V; multicast 2D NoC0, SwiGLU SFPU distribuido en 36 tiles, `BH_CMD_PREFILL_MOE` residente en GDDR6 (93,72 ms/capa en T=4096) y solapamiento ping-pong entre atencion dispersa en CPU (AVX-512, 91,6% del pico BF16 de Zen 5) y ejecucion MoE en los chips, que oculta 14,45 s de prefill. El firmware bare-metal no registra fallos de canary (0/480) y el tiempo de decode en CPU baja de 6.500 a 702 ms.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento configurable (`reasoning_effort=low`, `none`, o modo de razonamiento profundo).
- Modo chat instantaneo sin razonamiento con TTFT de ~553 ms (`--profile tp4-8k-e6-fast-chat`).
- Decodificacion especulativa mediante el drafter DSpark-3 en `MXFP4`.
- Servidor HTTP propio en el puerto 20000, integrado con `tt serve` y `tt-model serve`.
- Atencion dispersa con kernels AVX-512 en CPU y fases MoE densas fusionadas.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en hardware alternativo (Tenstorrent): reproducir y evaluar un MoE de 748,5B sobre 128 GiB de GDDR6 sin GPU NVIDIA, usando el firmware y la suite de evaluacion incluidos en `code/eval/`.
- Servicio de chat de baja latencia: el perfil `tp4-8k-e6-fast-chat` con `reasoning_effort=none` ofrece ~553 ms de TTFT, adecuado para interfaz conversacional interactiva.
- Razonamiento por lotes con `reasoning_effort=low`: el perfil por defecto rinde 85,10 tok/s de media y 112,47 tok/s de pico, util para generacion de informes o resumenes extensos.
- Benchmarking de cuantizacion extrema: comparar la calidad de `IQ1_M` + Engram `IQ4_NL` frente a cuantizaciones mayores en tareas de texto, aprovechando que los pesos se descargan del repo GGUF fijado por revision.
- Desarrollo de kernels y firmware: reutilizar `bh-gsq-tp4-m72.tar.gz` (Apache-2.0) como base para optimizar operadores Tensix, multicast NoC o desempaquetado ternario en aplicaciones propias.
- Despliegue en entornos air-gapped: tras el primer arranque, el pack de ~123 GiB en `/weight-cache` recarga en ~26 s sin depender de la red, lo que facilita reinicios rapidos en produccion interna.
- Evaluacion de pipelines de prefill largo: el solapamiento L2 (`BH_PF_L2_OVERLAP=1`, `SLAB=1024`) permite procesar prompts de 1K-4K tokens ocultando el prefill de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento son de inferencia sobre Tenstorrent QuietBox 2 (2x P300c):

| Metrica | Valor |
|---|---|
| Throughput decode (media / pico) | 85,10 / 112,47 tok/s (`--experts 6`, 100% residencia GDDR6) |
| TTFT modo chat instantaneo | ~553 ms (`reasoning_effort=none`) |
| Prefill MoE T=4096 | 93,72 ms/capa; 40 capas = 3,75 s (2,05x frente a `EXPERT_BATCH`) |
| Mejora frente a PP=4 | 5,73x en decode, 29,5x en TTFT de 1K |
| Tiempo de decode en CPU | 702 ms (9,3x menos que 6.500 ms) |
| Construccion del pack TP=4 | ~6 min (primera vez); recarga en caliente ~26 s |
| Prefill de CPU ocultado por solapamiento L2 | 14,45 s |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent QuietBox 2 con 2x P300c (4 ASICs Blackhole P300c, 480 tiles Tensix, 2.400 nucleos RISC-V, 128 GiB de GDDR6).
- Almacenamiento: ~114,2 GiB (GGUF principal) + 103 GiB (Engram) + 8,0 GiB (DSpark-3) en la cache `HF_HOME`, mas ~123 GiB de pack TP=4 en `/weight-cache`.
- CPU: Zen 5 con AVX-512; la configuracion afinada usa 16 hilos con particionado de afinidad (`OMP 0..7`, reductor en CPU 11, worker de pipeline en CPU 12, hilos de chips 1..3 en CPUs 13..15).
- VRAM de GPU: no aplica; el paquete no esta pensado para GPU NVIDIA y la model card no ofrece estimaciones de VRAM.
- GPU consumer: no soportado por este paquete.
- Despliegue: `tt serve yunsooJ/DeepSeek-V4.1-Flash-1214-GSQ-RCO-QB2` o `tt-model serve`, empaquetado con tt-model-manager 0.1.0 (manifest schema 5.1); requiere Docker, y `uv tool install tenstorrent` para el CLI.
- Latencia y throughput: los indicados en la seccion de benchmarks; el primer arranque compila kernels y tarda varios minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (checkpoint GGUF de ISTA-DASLab) | 748,5B MoE | no disponible | no disponible en benchmarks de calidad | MIT (segun la model card) | Hugging Face |
| Este paquete (yunsooJ, TP=4 en Blackhole) | 748,5B MoE | no disponible | 85,10 / 112,47 tok/s en QuietBox 2 | apache-2.0 | Hugging Face, OCI via tt-model |
| Alternativas de misma categoria (otros MoE de ~700B servidos en GPU o acelerador propio) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un paquete de despliegue, no un modelo nuevo: la calidad depende integramente del checkpoint `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF` fijado a la revision `02631ea947c2548e52b520d72a8fe63d43804bf5`.
- La cuantizacion `IQ1_M` y el ternario `BH-TQ1_75` (1,75 bpw) pueden degradar la calidad frente al modelo en precision completa; la model card no reporta evaluaciones que lo cuantifiquen.
- El rendimiento declarado (85,10 / 112,47 tok/s) corresponde a un hardware muy especifico y a una configuracion concreta (`--experts 6`, politicas de tiering y afinidad de CPU); no es extrapolable a otros equipos.
- Solo disponible para Tenstorrent p300x2/QuietBox 2; no hay soporte para GPU NVIDIA, AMD ni CPU convencional.
- El primer arranque exige descargar mas de 225 GiB de pesos y compilar kernels (varios minutos); el pack TP=4 ocupa ~123 GiB adicionales en disco.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.
- El autor no documenta sesgos, riesgo de alucinacion, idiomas soportados ni longitud maxima de contexto.
- Licencia apache-2.0 para el paquete y MIT para el checkpoint segun la model card; conviene verificar las condiciones del repo base antes de uso comercial.
- Los datos de rendimiento provienen de la propia model card del autor, sin verificacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yunsooJ/DeepSeek-V4.1-Flash-1214-GSQ-RCO-QB2
- Checkpoint base GGUF: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Prerrequisitos del CLI de Tenstorrent: https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
