# superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10 es un paquete de pesos precompilado y cuantizado del modelo DeepSeek-V4.1-Flash-1214, publicado por superbolt-labs. No es un modelo entrenado desde cero, sino una distribucion optimizada para un runtime concreto (Flare v0.7.5) y un hardware concreto (dos nodos NVIDIA GB10 / DGX Spark con memoria unificada de 256 GB y interconexion ConnectX-7 RoCE). El objetivo es servir el modelo completo en un cluster de dos nodos con cuantizacion EXL3 de 3,05 bits por peso en los expertos enrutados.

La relevancia de esta publicacion reside en el empaquetado: incluye graficos CUDA precompilados, cabezas de borrador DSpark en MXFP4, torre de vision y una capa de "Engrams" (tabla de embeddings/PLE) almacenada en NVMe SSD en lugar de VRAM, lo que permite mantener un contexto maximo declarado de 1.048.576 tokens con concurrencia de 16 peticiones sobre hardware de escritorio de gama alta en lugar de centros de datos.

El repositorio tiene un tamano de 0.0 GB en Hugging Face y cero descargas en el momento de la consulta; la model card describe un payload de 99 ficheros y 402,41 GiB totales, de los cuales 213,6 GiB son pesos y graficos en TP2 y 188,8 GiB corresponden a los Engrams en SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) segun el modelo base DeepSeek-V4.1-Flash-1214; runtime propietario Flare v0.7.5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion (maximo declarado) |
| Tipos de cuantizacion | EXL3-SC a 3,05 bpw en expertos enrutados; FP8 nativo en atencion, modulos compartidos y vision; MXFP4 nativo en cabezas de borrador DSpark (mtp.0..2); Engrams FP8 sin cuantizar en NVMe |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Payload v2 del runtime Flare (99 ficheros, 402,41 GiB); no se indica safetensors ni GGUF |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 (y superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3) |
| Hardware objetivo | 2x NVIDIA GB10 (SM121), 256 GB de memoria unificada, ConnectX-7 RoCE, TP=2 |
| Concurrencia maxima | 16 peticiones simultaneas |
| Decodificacion especulativa | DSpark con draft_tokens = 7, verificacion empaquetada adaptativa de anchura 1..8 |
| Cache KV | 2.723.328 tokens FP4 nativos en pool |
| Torre de vision | Incluida (texto+imagen -> texto), image_concurrency = 1, hasta 67M pixeles |
| Almacenamiento de Engrams | NVMe SSD via io_uring, 0,0 GiB de VRAM, cache de filas de 512 MiB con prefetch |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, un transformer con mezcla de expertos de DeepSeek. Esta ficha no incluye detalles del entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) porque la model card del repositorio cuantizado no los documenta: se limita a describir el proceso de cuantizacion y el empaquetado para el runtime.

Las innovaciones tecnicas destacables de este paquete son tres. Primera, la cuantizacion EXL3-SC a 3,05 bpw aplicada solo a los expertos enrutados, manteniendo en FP8 nativo la atencion, los modulos compartidos y la torre de vision, con una perdida de calidad declarada de 0,0686 KLD medio en seis dominios y un 89,38 % de coincidencia Top-1 frente a BF16 (ruido de fondo de 0,0257). Segunda, los Engrams (tabla de embeddings/PLE) se mantienen sin cuantizar en FP8 y se sirven desde NVMe SSD mediante io_uring con una cache de 512 MiB y prefetch anticipado, de modo que no consumen VRAM. Tercera, la decodificacion especulativa DSpark usa cabezas de borrador nativas en MXFP4 (mtp.0..2) con 7 tokens de borrador y verificacion empaquetada adaptativa de anchura entre 1 y 8.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de hasta 1.048.576 tokens por peticion.
- Razonamiento y codigo heredados del modelo base DeepSeek-V4.1-Flash-1214 (no se detallan capacidades concretas en la model card).
- Vision: entrada de texto e imagen y salida de texto, con hasta 67M pixeles por imagen y concurrencia de imagen de 1.
- Decodificacion especulativa integrada (DSpark) para reducir latencia en generacion.
- Servicio concurrente de hasta 16 peticiones con cache de prefijos en memoria (`--kv-cache-limit memory`).
- Ejecucion distribuida en dos nodos con tensor parallelism (TP=2) sobre RoCE.
- No se documenta soporte de tool calling, function calling, modo thinking ni capacidades de audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede ingerir libros tecnicos completos, expedientes o bases de codigo enteras en una sola peticion, evitando tecnicas de chunking y recuperacion.
- Asistente de codigo sobre repositorios grandes: la ventana de un millon de tokens permite cargar varios modulos y ficheros de configuracion simultaneamente para tareas de refactorizacion o revision, siempre que el runtime Flare exponga una API compatible con OpenAI (`--served-model-name` y puerto 18088 en el ejemplo de la model card).
- Procesamiento de imagenes tecnicas: la torre de vision incluida admite diagramas, capturas de pantalla o planos de hasta 67M pixeles, util para extraer texto de documentacion escaneada o describir figuras en informes.
- Despliegue on-premise en dos nodos DGX Spark: equipos de 2x GB10 con 256 GB de memoria unificada pueden servir el modelo sin GPU de centro de datos, usando los graficos CUDA precompilados (108 grafos, 1.606 kernels) para arrancar en 21,9 s desde NVMe.
- Servicio multiusuario de baja concurrencia: con C=16 y 194,6 tok/s agregados en contexto corto, es adecuado para un equipo pequeno de desarrollo o investigacion que comparta un cluster de dos nodos.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible de EXL3 a 3,05 bpw con metricas KLD por dominio, util para investigadores que comparen esquemas de compresion.
- Prototipado de agentes con contexto largo: la combinacion de contexto de un millon de tokens y cache KV de 2,7M tokens en pool permite mantener el historial completo de una sesion de agente sin truncar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo aporta metricas de fidelidad de cuantizacion y de rendimiento del runtime.

Metricas de fidelidad de cuantizacion:

| Metrica | Valor |
|---|---|
| KLD medio en 6 dominios | 0,0686 |
| Coincidencia Top-1 frente a BF16 | 89,38 % |
| Ruido de fondo | 0,0257 |

Rendimiento de prefill medido en 2x GB10 con Flare v0.7.5:

| Contexto | Tokens de prompt | TTFT | Velocidad de prefill |
|---|---:|---:|---:|
| 8k | 8.189 | 2,40 s | 3.405 tok/s |
| 32k | 32.254 | 8,58 s | 3.757 tok/s |
| 64k | 64.353 | 18,01 s | 3.574 tok/s |
| 128k | 128.520 | 32,59 s | 3.943 tok/s |

Rendimiento de decode agregado sostenido (tok/s):

| Contexto | C=1 | C=2 | C=4 | C=8 | C=16 |
|---|---:|---:|---:|---:|---:|
| 0 (corto) | 41,7 | 65,5 (32,8/u) | 95,8 (24,0/u) | 136,0 (17,0/u) | 194,6 (12,2/u) |
| 8k | 41,3 | 63,0 (31,5/u) | 97,4 (24,4/u) | 134,0 (16,8/u) | 199,4 (12,5/u) |
| 32k | 45,2 | 58,3 (29,2/u) | 92,8 (23,2/u) | 126,3 (15,8/u) | 186,8 (11,7/u) |

## Requisitos de hardware

- VRAM: 213,6 GiB de pesos y graficos repartidos en TP2 (106,8 GiB por rank), mas 188,8 GiB de Engrams en NVMe SSD (0,0 GiB de VRAM). El total del payload es de 402,41 GiB.
- GPU recomendadas: 2x NVIDIA GB10 (SM121, DGX Spark), cada una con 128 GB de memoria unificada (256 GB totales) e interconexion ConnectX-7 RoCE con dos rails directos por peer (200GbE).
- No cabe en GPU de consumo convencionales (RTX 4090, 24 GB) ni en una unica GB10: la model card especifica TP=2 obligatorio.
- Opciones de despliegue: exclusivamente el runtime Flare v0.7.5 (`flare run`), con rango 0 como head y rango 1 como worker, verificacion de pesos y claves de publisher. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 2,40 s con 8k de contexto y 32,59 s con 128k; decode de 41,7 tok/s con un usuario y 194,6 tok/s agregados con 16 usuarios en contexto corto.
- Arranque: carga de 106,8 GiB por rank desde NVMe en 21,9 s (4,88 GiB/s); subida de 108 grafos CUDA (1.606 kernels) en 1,4 s.
- Almacenamiento: se requiere NVMe SSD para los Engrams y para la carga inicial de pesos.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el paquete es un artefacto de despliegue especifico para 2x GB10 y Flare v0.7.5, por lo que sus alternativas naturales serian otras cuantizaciones del mismo modelo base (por ejemplo, superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3 sin el empaquetado Flare) o despliegues del modelo base sin cuantizar, pero no se aportan cifras de parametros, contexto ni rendimiento de esos artefactos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10 | no disponible | 1.048.576 tokens | 41,7 tok/s C=1; 194,6 tok/s C=16 | MIT | Repo Hugging Face, 0 descargas |
| DeepSeek-V4.1-Flash-1214-EXL3 | no disponible | no disponible | no disponible | MIT | Repo Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible | Modelo base referenciado |

## Limitaciones y advertencias

- Dependencia total del runtime Flare v0.7.5 y del hardware 2x GB10: no hay instrucciones ni formato compatible con vLLM, llama.cpp, Ollama o TGI, lo que limita su portabilidad.
- La cuantizacion EXL3 a 3,05 bpw introduce una perdida medible de calidad (0,0686 KLD medio, 89,38 % Top-1 frente a BF16); en tareas sensibles a la precision conviene validar frente al modelo base.
- Los Engrams residen en NVMe: el rendimiento depende de la velocidad y latencia del SSD y de la cache de 512 MiB; cargas de trabajo con acceso aleatorio intensivo a la tabla de embeddings pueden degradarse.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado en Hugging Face es de 0.0 GB frente a los 402,41 GiB descritos en la model card: conviene verificar la integridad del payload antes de desplegar.
- La model card incluye el uso de `--dangerously-accept-publisher local-development` y `--dangerously-approve-key`, lo que implica confiar en una clave de publisher; en produccion debe sustituirse por verificacion con claves propias.
- La concurrencia de imagen esta limitada a 1 (`image_concurrency = 1`), por lo que cargas con muchas imagenes simultaneas se serializan.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un modelo de la familia DeepSeek, la evaluacion de sesgos y alucinaciones debe hacerse de forma independiente antes de uso en produccion.
- La licencia MIT del repositorio cubre el artefacto cuantizado, pero las condiciones del modelo base DeepSeek-V4.1-Flash-1214 deben verificarse por separado en su repositorio de origen.
- El contexto maximo de 1.048.576 tokens es una capacidad declarada del runtime; el rendimiento real con prompts cercanos al limite no se reporta (las mediciones llegan hasta 128k).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10
- Repositorio de cuantizacion base: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Diagrama de arquitectura y precision: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10/resolve/main/assets/precision_architecture.png
- Diagrama de KLD por dominio: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3-Flare-2xGB10/resolve/main/assets/per_domain_kld.png
