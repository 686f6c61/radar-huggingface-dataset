# qwegnai/Inkling-2-Mini-QWP-Mixed-Fast

## Resumen

Inkling-2-Mini-QWP-Mixed-Fast es un pack de pesos cuantizados del modelo multimodal Inkling-2-Mini de Thinking Machines, empaquetado por el usuario qwegnai para su uso exclusivo con el motor de inferencia Qwegn, un runtime escrito en Swift 6.2 y Metal 4 para Apple Silicon. No se trata de un modelo nuevo, sino de una distribucion optimizada del modelo base (26.390 millones de parametros) mediante la tecnica Spherical Hadamard Vector Quantization (SHVQ, arXiv:2611.09501), que reduce el peso total del pack a unos 10,20 GiB.

El modelo base emplea una arquitectura denominada `inkling2_loop`: un transformer con capas fisicas que se recorren en bucle (24 capas fisicas que producen 48 visitas efectivas), mezcla de expertos enrutados (128 expertos, 8 activos por token), atencion dispersa latente (LSA) y una torre de vision de 23 capas. Soporta un contexto nativo de 1.048.576 tokens y un modo de decodificacion especulativa propio del motor (DSpark, DFlash 2).

La relevancia de este pack radica en que demuestra la viabilidad de ejecutar un modelo MoE multimodal de 26.000 millones de parametros en un unico Mac con memoria unificada de 128 GB, con velocidades de prefill superiores a 3.000 tokens por segundo y decodificacion de entre 70 y 155 tokens por segundo segun el modo. Es, por tanto, una pieza de interes para quienes trabajan con inferencia local en Apple Silicon, aunque su utilidad queda restringida al ecosistema Qwegn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer con bucle de capas, MoE, atencion dispersa latente (LSA), torre de vision de 23 capas |
| Parametros totales | 26.388.641.280 (26,39 B) en 1.115 tensores, mas 317,90 M del drafter DSpark |
| Parametros activos | 8 de 128 expertos enrutados por token (intermediate_size 1152) |
| Longitud de contexto | 1.048.576 tokens (1M) nativo; KV de DSpark limitada a 16K |
| Tipos de cuantizacion | SHVQ4_G32 (tronco, coda y cabeza), SHVQ2_G64 / SHVQ3_G64 / SHVQ4_G64 (MoE enrutado), BF16 / F32 en algunas capas; KV en q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (`model.qwp`, `dspark.qwp`, `model.qlsa`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini se articula en torno a la arquitectura `inkling2_loop`, con 24 capas fisicas que recorren en bucle el tramo [6..<18] tres veces, dando lugar a 48 visitas efectivas de capa (4 de tronco, 12x3 en bucle y 4 de coda). La dimension oculta es 2304, con atencion de 24 cabezas de consulta y 8 de clave/valor (head_dim 128), mecanismo Sink+RelBias con 4 capas de atencion completa y 20 de ventana deslizante de 1024 tokens, mas AttnRes-6 y SConv-4. La mezcla de expertos consta de 128 expertos enrutados con 8 activos por token e intermediate_size de 1152. Incorpora una torre de vision de 23 capas y 1024 dimensiones, y un vocabulario BPE con ignore_merges de 201.024 entradas (200.058 sin padding).

Sobre el entrenamiento del modelo base no se dispone de datos en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si documenta la model card es el proceso de cuantizacion: SHVQ (Spherical Hadamard Vector Quantization) agrupa los pesos en bloques de 32 o 64 elementos y los proyecta sobre una base Hadamard esferica antes de cuantizar, lo que permite reducir el trafico activo de pesos por token a 2,089 GB/tok frente a los 5,544 GB/tok de MXFP8/NVFP4 (una mejora de 2,65x). El pack incorpora ademas un drafter DSpark de 3 capas basado en Markov/Tree MTP para decodificacion especulativa sin perdida.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento de multiples pasos y modo de decodificacion especulativa (DSpark, DFlash 2) para acelerar la generacion.
- Generacion de codigo: la model card reporta 9/10 en Code-10, 75/100 en Code-100 (44/50 HumanEval, 31/50 MBPP) y resultados EvalPlus de 76,8 %/73,8 % en HumanEval y 84,4 %/71,4 % en MBPP.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text) gracias a la torre de vision de 23 capas.
- Recuperacion de informacion en contexto largo (multi-hop needle recall 3/3, 12/12, entre 8K y 1M tokens).
- Soporte de tool calling y function calling: la model card menciona conformidad de API del 100 % (292/292, 211/211 en v0.49.0) y 8/8 en pruebas agenticas v0.6.18.
- Capacidades de agente y razonamiento multi-paso, con modos CLI `code` y `reason`.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en local sobre Mac: el modelo puede integrarse en un flujo de trabajo de edicion de codigo asistida en Apple Silicon, con decodificacion de 84,8 tok/s en modo CLI `code` y soporte de tool calling para invocar herramientas del entorno de desarrollo.
- Analisis de repositorios completos: gracias a su ventana de 1M tokens y a la atencion dispersa latente, permite cargar grandes bases de codigo o documentacion y responder preguntas sobre ellas sin trocear el contexto.
- Procesamiento de documentos con imagenes: al ser multimodal, puede extraer informacion de capturas, diagramas o PDF escaneados y combinarla con texto en una misma conversacion.
- Servidor de inferencia concurrente: con QWServer y batching wavefront (B=3, B=4) alcanza 77,36 y 100,56 tok/s respectivamente, lo que lo hace apto para dar servicio a varios usuarios simultaneos en un unico equipo.
- Agente autonomo con memoria de largo plazo: la recuperacion multi-hop en 1M tokens y la conformidad agentica permiten construir agentes que mantienen el hilo de tareas extensas sin perder informacion.
- Analisis de conversaciones o registros extensos: con 1M de contexto y cache de prefijo exacto (49 ms en repeticion caliente), resulta adecuado para auditar transcripciones largas o registros de sistema.
- Prototipado de asistentes multimodales en investigacion: al ser un pack Apache 2.0 ejecutable en un solo Mac de 128 GB, sirve para experimentar con modelos MoE multimodales sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles son mediciones del motor Qwegn sobre un Apple M5 Max (18 nucleos de CPU, GPU Apple10 NAX de 40 nucleos, 128 GB de memoria unificada, 585 GB/s de DRAM) con `--kv-mode q4 --temperature 0 --no-profile`.

| Metrica | Resultado |
|---|---|
| Prefill NAX (2K / 8K / 16K / 32K / 128K) | 3.507,4 / 3.637,9 / 3.430,3 / 3.217,9 / 3.200,0 tok/s |
| Decodificacion DFlash 2 (predicha) | 154,9 tok/s (7,68 tok/paso) |
| Decodificacion DFlash 2 en QWServer T=1.0 | 171,4 tok/s |
| Decodificacion CLI `code` greedy | 90,7 tok/s |
| Decodificacion CLI `reason` | 136,33 tok/s |
| Decodificacion serie d=0 | 72,68-73,18 tok/s |
| DSpark d=3 pico | 99,89 tok/s |
| DSpark d=3 code256 | 76,38 tok/s |
| MoE-Spec (budget 12) code256 / 16K | 86,18 / 96,55 tok/s |
| Batching concurrente B=3 / B=4 | 77,36 / 100,56 tok/s |
| Contexto lleno 8K / 256K / 512K / 1M (prefill/decode) | 3.164,8/55,73 · 2.338,6/43,40 · 2.298,4/42,32 · 2.016,5/33,92 tok/s |
| Cache de prefijo caliente | 49 ms (frente a 490 ms en frio) |
| Code-10 / Code-100 | 9/10 · 75/100 |
| EvalPlus HumanEval / MBPP | 76,8 %/73,8 %+ · 84,4 %/71,4 %+ |
| Recuperacion multi-hop needle | 3/3 (12/12) entre 8K y 1M |

No se han publicado resultados de benchmarks del modelo base en la informacion disponible; las cifras anteriores corresponden al pack cuantizado ejecutado en Qwegn.

## Requisitos de hardware

- VRAM/memoria unificada: el pack ocupa 10,20 GiB en disco (9,94 GiB `model.qwp` + 247,4 MiB `dspark.qwp` + 6,0 MiB `model.qlsa`); en ejecucion, 11,10 GiB planificados a 8K y 21,77 GiB de RSS a 1M con contexto lleno.
- GPU recomendadas: Apple Silicon con Metal 4; las mediciones se hicieron en un M5 Max de 40 nucleos. No hay soporte para GPU NVIDIA o AMD en este runtime.
- Memoria del sistema: se recomienda un Mac con 128 GB de memoria unificada para explotar el contexto de 1M; con contextos menores y 64 GB podria ser viable, aunque no esta confirmado en la informacion disponible.
- No cabe en GPUs de consumo tipo RTX 4090, ya que el runtime Qwegn solo funciona en Apple Silicon.
- Opciones de despliegue: exclusivamente el motor Qwegn (v0.33.0+, recomendado v0.49.0+), con CLI y QWServer para HTTP. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de hasta 3.637,9 tok/s a 8K; decodificacion entre 72 y 171 tok/s segun modo; cache de prefijo caliente de 49 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| qwegnai/Inkling-2-Mini-QWP-Mixed-Fast | 26,39 B | 1M | QWP1 / Qwegn | Apache 2.0 | Pack SHVQ4 + SHVQ2/3 + DSpark, 10,20 GiB |
| qwegnai/Inkling-2-Mini-QWP-Mixed | 26,39 B | 1M | QWP1 / Qwegn | Apache 2.0 | 15,15 GiB, SHVQ4_G32 + NVFP4 sin perdida, mayor fidelidad (KL 0,013170, Top-1 97,92 %) |
| Inkling-2-Mini-MLX-4-8bit | 26,39 B | 1M | MLX | no disponible | Referencia de recall 12/12 entre 256K y 1M |
| thinkingmachines/Inkling-2-Mini | 26,39 B | 1M | safetensors (base) | no disponible | Modelo original sin cuantizar |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de modelos alternativos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo carga en el motor Qwegn (v0.33.0+); no es un safetensors, GGUF ni MLX, por lo que no puede usarse con las herramientas habituales de inferencia.
- Dependencia exclusiva de Apple Silicon con Metal 4; no hay soporte para otras plataformas.
- La cuantizacion SHVQ2/3 en los expertos enrutados introduce perdida respecto al modelo base; la propia model card remite al pack `QWP-Mixed` (15,15 GiB) para maxima fidelidad.
- La decodificacion especulativa DSpark limita su KV a 16K, por lo que el contexto efectivo de esa ruta es menor que el nativo de 1M.
- No se dispone de informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad del modelo base.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado tasas de alucinacion en la informacion disponible.
- El rendimiento medido corresponde a un M5 Max con 128 GB; en equipos con menos memoria o GPU de menos nucleos las cifras seran inferiores.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de Thinking Machines y conviene verificar las condiciones del modelo original antes de desplegarlo en produccion.
- El numero de descargas (19) y la ausencia de likes sugieren poca validacion externa del pack.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Inkling-2-Mini-QWP-Mixed-Fast
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pack de mayor fidelidad: https://huggingface.co/qwegnai/Inkling-2-Mini-QWP-Mixed
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Paper SHVQ: arXiv:2611.09501
