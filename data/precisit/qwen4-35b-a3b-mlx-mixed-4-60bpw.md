# precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw

## Resumen

Qwen4-35B-A3B-MLX-Mixed-4.60bpw es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B (revision `c06f0c19d9411aba77f8d5948f69ae825c7161cb`), publicada por el usuario precisit y orientada a Apple Silicon. El checkpoint completo contiene 56.823.261.843 parametros (el nombre "35B" proviene del modelo original), de los cuales 20,5B corresponden a una tabla de embeddings n-gram PLE y unos 0,45B a la torre de vision. El pipeline declarado es image-text-to-text, con soporte de vision, y la licencia es Apache 2.0.

La relevancia de esta ficha radica en la estrategia de asignacion de bits: en lugar de una cuantizacion uniforme a 4 bits, se reparten anchos de 3 a 8 bits segun la sensibilidad medida con KL-Fisher en BF16 completo, protegiendo el "compute spine" siempre activo del modelo MoE y comprimiendo agresivamente la tabla n-gram, mucho menos sensible. El resultado es un payload de 32.670.658.400 bytes (30,43 GiB) en 7 shards, con un tamano efectivo de 4,600 bits por parametro, que cabe en Macs de 48-64 GB o, mediante streaming SSD-PLE, en Macs de 32 GB con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con torre de vision BF16, atencion lineal (DeltaNet), atencion dispersa con indexador, bloques hyper_connection y cabeza MTP |
| Parametros totales | 56.823.261.843 (checkpoint completo, incluyendo tabla n-gram PLE de 20,48B, torre de vision de 446,6M y MTP) |
| Parametros activos | No disponible (el nombre del modelo base indica A3B, pero no se detalla el numero exacto en la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta afín (MLX) con asignacion SegKGB: `3@128` (1), `3@32` (128), `3@64` (1), `4@128` (34), `4@64` (25), `5@64` (34), `6@64` (151), `8@32` (116), `8@64` (134); tabla PLE uniforme `3@32` en 128 shards; torre de vision, routers MoE, gates de shared-expert, hyper_connection, in_proj_a/in_proj_b de DeltaNet, indexador de atencion dispersa, normas y conv1d en BF16 |
| Idiomas soportados | No disponible (la evaluacion de perplejidad menciona EN + SV) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 32.670.658.400 bytes (30,43 GiB); tamano de repo 32,7 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con innovaciones estructurales: atencion lineal DeltaNet, atencion dispersa con indexador, bloques hyper_connection de cuatro flujos y una cabeza MTP (multi-token prediction). Incluye una torre de vision completa en BF16 (333 tensores, 446,6M parametros) tal como la publica Qwen, ademas de una tabla de embeddings n-gram PLE de 20,48B parametros (36,9% de los pesos) en 128 shards. Los pesos de la cabeza MTP se incluyen en cuantizacion `4@64`, aunque `mlx-vlm` los descarta al cargar.

La cuantizacion se realizo midiendo la sensibilidad KL-Fisher de segundo orden en BF16 completo sobre los 624 tensores cuantizables del modelo de lenguaje, lo que revelo un rango de sensibilidad de aproximadamente 1.000x por byte. El 4,1% del modelo siempre activo (hyper_connection, self_attn, shared_expert, lm_head, linear_attn) concentra el 79-85% del error de una cuantizacion uniforme a 4 bits, mientras que la tabla n-gram es unas 1.000 veces menos sensible por byte. La asignacion SegKGB (minimax RDO multi-eje EN + Code + Math, ponderacion por margen de decision beta = 1,0, sin suelos manuales) redistribuye bits desde la tabla n-gram hacia el compute spine. No se dispone de informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Comprension de imagenes y video (pipeline image-text-to-text, torre de vision BF16 sin cuantizar y procesadores de imagen/video incluidos).
- Generacion de codigo: el autor reporta 90,85% en HumanEval+ (n=164).
- Razonamiento matematico: evaluacion en GSM8K (n=200) reportada parcialmente en la model card.
- Modo de razonamiento configurable mediante plantilla de chat Jinja de Qwen, con soporte de `enable_thinking` y `reasoning_effort`.
- Cabeza MTP (multi-token prediction) incluida en los pesos, aunque descartada por `mlx-vlm` al cargar.
- Capacidades de agentes y tool calling: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; las mediciones de perplejidad cubren ingles y sueco (EN + SV).

## Casos de uso

- Inferencia local en Mac con vision: el modelo permite describir imagenes y videos desde la linea de comandos con `mlx-vlm.generate`, aprovechando la torre de vision BF16 intacta para tareas de captioning, VQA y analisis documental en equipos Apple Silicon de 48-64 GB.
- Contexto largo en Mac de 32 GB: activando el streaming SSD-PLE (`3@32` desde NVMe con `ple-store.json`), la RAM de carga baja de 29,98 GiB a 20,71 GiB (22,05 GiB a 1,6k de contexto), lo que habilita cargas de trabajo de contexto extendido en equipos de 32 GB donde un modelo de este tamano no cabria de otra forma.
- Asistente de codigo en local: con 90,85% en HumanEval+ (n=164) y perplejidad de codigo de 2,992 frente a 3,836 de la cuantizacion uniforme 4-bit, es adecuado para autocompletado y generacion de codigo en entornos sin conexion o con requisitos de privacidad.
- Razonamiento matematico y resolucion de problemas: el soporte de `reasoning_effort` y `enable_thinking` permite ajustar el presupuesto de razonamiento segun la tarea, util para tutoria o verificacion de calculos en local.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia reproducible para investigar asignacion de bits por sensibilidad, con metricas publicadas de KL frente a BF16 (0,07564 frente a 0,39077 de la uniforme 4-bit) y acuerdo top-1 del 89,69%.
- Despliegue de bajo consumo energetico en portatiles Apple: al ejecutarse de forma residente en aproximadamente 30 GiB de RAM, permite mantener un asistente multimodal siempre disponible en un MacBook de gama alta sin GPU dedicada.

## Benchmarks y rendimiento

Los datos de la model card se midieron en un Mac mini M5 Pro (64 GB, macOS 27, limite de memoria cableada 56 GB), `mlx 0.32.5`, `mlx-vlm bb224121`, decodificacion greedy (`reasoning_effort=low`, `max_tokens=2048`). Los 2.415 tensores del modelo de lenguaje se verificaron identicos byte a byte respecto a la build solo-texto.

| Metrica | BF16 completo (105 GiB) | Uniforme 4-bit (`4@64`, 29,6 GiB texto) | Este modelo | Delta vs 4-bit uniforme |
|---|---:|---:|---:|---|
| KL verdadera `KL(p_BF16 \|\| q)` (32.768 tokens reservados) | 0,00000 | 0,39077 | 0,07564 | -80,6% (5,17x menor, p=0,0001, 64/64 victorias) |
| Acuerdo top-1 con BF16 | 100,00% | 77,96% | 89,69% | +11,73 pp |
| Perplejidad chat reservado (169 docs, 217k tokens, EN+SV) | — | 10,6896 (8,25 EN / 12,05 SV) | 8,8743 (7,19 EN / 9,78 SV) | -1,8153 |
| Perplejidad codigo reservado (8,2k tokens) | 2,968 | 3,836 | 2,992 | -0,844 |
| GSM8K (n=200) | — | 197/... (truncado en la informacion) | No disponible | — |
| HumanEval+ (n=164) | — | No disponible | 90,85% | — |
| MMLU-Pro (n=200) | — | No disponible | 79,0% | — |

## Requisitos de hardware

- RAM residente por defecto: aproximadamente 29,98 GiB de carga en Apple Silicon.
- RAM con streaming SSD-PLE (`3@32`): aproximadamente 20,71 GiB de carga y 22,05 GiB a 1,6k de contexto.
- Equipos recomendados: Macs con 48-64 GB o mas de memoria unificada para carga residente; Macs de 32 GB con streaming SSD-PLE para contexto largo.
- Medicion de referencia realizada en Mac mini M5 Pro (64 GB, macOS 27, limite de memoria cableada 56 GB).
- No cabe en GPUs consumer de 24 GB o menos en MLX; el formato MLX esta orientado a Apple Silicon y no a CUDA.
- Opciones de despliegue: `mlx-vlm` (commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` probado con `mlx 0.32.5`), con streaming opcional de la tabla n-gram PLE desde NVMe SSD.
- En macOS es necesario ejecutar `ulimit -n 4096` porque los 128 shards abren 384 descriptores mmap, por encima del limite por defecto de 256.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16 original) | 56,8B (checkpoint completo) | No disponible | Apache 2.0 | safetensors BF16 | 105 GiB, calidad de referencia; KL 0,00000 |
| Qwen4-35B-A3B cuantizacion uniforme `4@64` | 56,8B | No disponible | Apache 2.0 | MLX | 29,6 GiB texto; KL 0,39077, acuerdo top-1 77,96% |
| Este modelo (`MLX-Mixed-4.60bpw`) | 56,8B | No disponible | Apache 2.0 | MLX safetensors | 30,43 GiB; KL 0,07564, acuerdo top-1 89,69%, 5,17x menor KL que la uniforme 4-bit |

No se dispone de datos de otros modelos comparables de la misma categoria (cuantizaciones MLX de Qwen4 u otros MoE multimodales) en la informacion proporcionada.

## Limitaciones y advertencias

- El checkpoint esta disenado exclusivamente para Apple Silicon con MLX; no es directamente utilizable en CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Requiere una version especifica de `mlx-vlm` con soporte `qwen4_moe` (probada en el commit `bb224121e7f5a88ba727635a2f1ae7a4a9b0ccb1` con `mlx 0.32.5`); otras versiones pueden no cargar el modelo.
- En macOS, cargar los 128 shards de la tabla PLE requiere elevar `ulimit -n` a 4096; de lo contrario falla la apertura de descriptores mmap.
- La cabeza MTP incluida en los pesos es descartada por `mlx-vlm` al cargar, por lo que la aceleracion por multi-token prediction no esta disponible de serie.
- La cuantizacion introduce divergencia respecto a BF16: KL de 0,07564 y acuerdo top-1 del 89,69%, con perplejidad de chat de 8,8743 (7,19 EN / 9,78 SV); el rendimiento en sueco es notablemente peor que en ingles.
- Los datos de evaluacion disponibles son limitados: GSM8K aparece truncado, y no hay resultados publicados de tool calling, agentes ni multilingue.
- Sesgos conocidos y riesgos de alucinacion del modelo base: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El recuento de parametros de la ficha de Hugging Face figura como no verificado; los datos de la model card indican 56.823.261.843 parametros en el checkpoint completo, no 35B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm
- Visualizacion de asignacion de bits en TensorLens: https://tensorlens.dev/precisit/Qwen4-35B-A3B-MLX-Mixed-4.60bpw
