# urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ

## Resumen

Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario urakozz. El modelo base es un transformer MoE (mezcla de expertos) de Qwen con 35B parametros nominales y 3B activos por token, orientado a generacion de codigo y texto conversacional. Esta version cuantizada reduce el peso a aproximadamente 41 GB de descarga para que quepa y funcione en una unica tarjeta Intel Arc Pro B70 (Battlemage) de 32 GB mediante el motor intel-arc-inference-server del mismo autor.

La cuantizacion emplea Auto-Round en modo tuned con esquema W4A16 (pesos de 4 bits, activaciones de 16 bits), simetrico y con group size 64, empaquetado en formato GPTQ. Se ha calibrado especificamente sobre nvidia/OpenCodeInstruct aplicando la plantilla de chat del modelo, con el objetivo de preservar el razonamiento sobre codigo y las llamadas a herramientas. Segun el autor, la calidad frente al original en bf16 alcanza un 93,65 % de acuerdo top-1 y un KL medio de 0,083 sobre un conjunto de 46 contextos.

El interes de esta ficha es doble: por un lado documenta una receta de cuantizacion reproducible para modelos MoE con atencion dispersa y capas hibridas; por otro, demuestra el despliegue de un modelo de 35B en hardware consumer/prosumer de Intel con contextos de hasta 262.144 tokens en una sola tarjeta de 32 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion dispersa (QSA), gated delta-net y capa de embedding por capa (PLE); cabeza MTP |
| Parametros totales | 6.828.067.475 (segun safetensors del repo cuantizado); el nombre comercial indica 35B en el modelo base |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens en una tarjeta de 32 GB; 524.288 con `--kv-cache int8` |
| Tipos de cuantizacion | W4A16 (4 bits pesos, 16 bits activaciones), simetrico, group size 64, formato auto_round:auto_gptq; tabla PLE en int8 con escalas bf16; cabeza MTP routed experts en RTN int4 g64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (empaquetado GPTQ), mas directorio `ple-int8/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mezcla de expertos con 35B parametros totales y 3B activos por token. Incorpora mecanismos poco habituales: atencion dispersa (QSA, con indexer propio), capas gated delta-net con proyecciones qkv/z/out, hyper-connections, capa de embedding por capa (PLE, tabla de n-gramas) y una cabeza MTP (multi-token prediction) para decodificacion especulativa. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre la composicion del dataset del modelo base en la informacion proporcionada.

La cuantizacion se realizo con Auto-Round (fork del autor sobre intel/auto-round, version 0.18.0) con transformers 5.26.0. Se aplico esquema W4A16 simetrico con group size 64 y formato auto_round:auto_gptq, en modo tuned con 200 iteraciones, batch 8 y 128 muestras de 2.048 tokens de nvidia/OpenCodeInstruct aplicando la plantilla de chat. Se cuantizaron los expertos routed y shared, las proyecciones q/k/v/o de atencion dispersa y las qkv/z/out de gated delta-net. Se mantuvieron en bf16 los routers, hyper-connections, shared_expert_gate, in_proj_a/in_proj_b de gated delta-net, el indexer de atencion dispersa, la capa PLE, las normas, el embedding, lm_head, la torre de vision y la atencion y shared expert de la cabeza MTP; los routed experts de la cabeza MTP se cuantizaron con RTN int4 g64. La tabla PLE se distribuye solo en `ple-int8/` (20,8 GB), en el formato que lee el motor de inferencia.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 262.144 tokens (524.288 con KV cache int8).
- Generacion y razonamiento sobre codigo, con calibracion especifica sobre OpenCodeInstruct.
- Tool calling / function calling, con rendimiento medido especificamente en el motor (191 t/s en una tarjeta, 375 t/s en dos).
- Razonamiento multi-paso y modo de esfuerzo de razonamiento configurable por peticion (`reasoning_effort`: xhigh, high, low, off).
- Capacidades multimodales: el modelo base incluye torre de vision (mantenida en bf16 en esta cuantizacion).
- Decodificacion especulativa mediante cabeza MTP, activada por defecto en el motor.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: el modelo esta calibrado sobre OpenCodeInstruct y soporta tool calling, por lo que puede integrarse en pipelines de CI/CD o asistentes de IDE que requieran generar parches, tests o explicaciones de codigo con contexto de repositorio largo.
- Agente autonomo multi-paso: el modo de razonamiento configurable y la cabeza MTP permiten encadenar pasos de planificacion y ejecucion con latencias controladas (142-191 t/s segun carga) en una sola tarjeta.
- Analisis de repositorios completos: con 262.144 tokens de contexto en 32 GB, se pueden procesar arboles de codigo y documentacion extensos en una unica pasada sin truncar.
- Despliegue en hardware Intel: el motor intel-arc-inference-server y la cuantizacion estan optimizados para Arc Pro B70 (Battlemage), lo que permite servir el modelo en estaciones de trabajo sin GPUs NVIDIA.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y tool calling para consultar sistemas internos, con hasta 4 peticiones concurrentes en una tarjeta (`--max-num-seqs 4`).
- Procesamiento de documentos con vision: la torre de vision en bf16 permite extraer y razonar sobre contenido de imagenes o capturas junto con texto.
- Evaluacion y prototipado de modelos MoE de gran tamano: la receta de cuantizacion reproducible (Auto-Round tuned, W4A16 g64) sirve como referencia para cuantizar otros MoE con atencion dispersa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica metricas de calidad de cuantizacion y de rendimiento del motor:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 frente a bf16 (46 contextos) | 93,65 % |
| KL medio frente a bf16 | 0,083 |
| Prefill 4k, una tarjeta | 7.881 t/s |
| Prefill 4k, una tarjeta, `--prefill-backend l0-int8` | 8.050 t/s |
| Prefill 32k, una tarjeta | 7.912 t/s |
| Generacion de codigo, una tarjeta | 164 t/s |
| Generacion de prosa, una tarjeta | 142 t/s |
| Tool calls, una tarjeta | 191 t/s |
| Dos tarjetas `--parallel replica`, 2 peticiones: prefill 4k | 12.723 t/s |
| Dos tarjetas: codigo / prosa / tool calls | 382 / 322 / 375 t/s |

## Requisitos de hardware

- VRAM estimada: 32 GB para una tarjeta con contexto de 262.144 tokens; la descarga del repo es de aproximadamente 41 GB (incluye `ple-int8/` de 20,8 GB).
- GPU recomendada: Intel Arc Pro B70 (Battlemage) de 32 GB; configuracion de dos tarjetas soportada con `--parallel tp`, `pp` o `replica`.
- No se documenta compatibilidad con GPUs NVIDIA ni con llama.cpp, Ollama, vLLM o TGI; el motor objetivo es intel-arc-inference-server.
- Despliegue: contenedor Docker `urakozz/intel-arc-inference-server:latest` con acceso a `/dev/dri`; requiere SSD NVMe rapido para la tabla n-gram (`--n-gram-location ssd`, por defecto).
- Concurrencia: hasta 4 peticiones en una tarjeta (`--max-num-seqs 4`) y hasta 8 en dos tarjetas.
- Opciones de optimizacion: `--kv-cache int8` para 524.288 tokens de contexto; `--prefill-backend l0-int8` para prefill mas rapido; `--prefix-split-last` en el arranque.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ (este) | 35B totales / 3B activos | 262.144 (524.288 con KV int8) | W4A16 g64 GPTQ | no disponible | Intel Arc Pro B70 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | bf16 | no disponible | no disponible |
| Otras cuantizaciones del mismo base | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de licencia de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros y contexto.

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; no se puede confirmar el uso comercial sin consultar el modelo base y el repositorio original.
- No se documentan los idiomas soportados; el rendimiento en castellano no esta verificado.
- La cuantizacion W4A16 introduce perdida de calidad: 93,65 % de acuerdo top-1 y KL 0,083 frente a bf16, lo que puede afectar a tareas de razonamiento fino o generacion de codigo complejo.
- El modelo esta optimizado exclusivamente para el motor intel-arc-inference-server y hardware Intel Arc; no hay garantia de funcionamiento en otros runtimes.
- La tabla PLE se distribuye solo en int8 y requiere lectura desde SSD NVMe rapido; un almacenamiento lento puede degradar el rendimiento.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de sesgo en la informacion disponible.
- El contexto maximo de 524.288 tokens depende de `--kv-cache int8`, lo que puede reducir la precision en recuperacion de informacion lejana.
- El modelo base incluye cabeza MTP y atencion dispersa; las herramientas de cuantizacion estandar pueden no soportar estas arquitecturas sin parches.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/urakozz/Qwen4-35B-A3B-W4A16-g64-AutoRound-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia: https://github.com/urakozz/intel-arc-inference-server
- Auto-Round (Intel): https://github.com/intel/auto-round
- Dataset de calibracion: nvidia/OpenCodeInstruct (referenciado en la model card; no se proporciona URL directa)
