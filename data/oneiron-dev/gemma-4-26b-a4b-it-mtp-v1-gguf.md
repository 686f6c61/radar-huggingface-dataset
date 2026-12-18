# oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF

## Resumen

`gemma-4-26B-A4B-it-MTP-v1-GGUF` es un drafter de decodificacion especulativa basado en prediccion multi-token (MTP) en formato GGUF, publicado por `oneiron-dev` como complemento de `google/gemma-4-26B-A4B-it`. No es un modelo autonomo: es un modelo auxiliar pequeno que propone varios tokens por adelantado para que el modelo principal los verifique en una sola pasada, acelerando la generacion sin alterar la distribucion de salida.

El modelo base es un Gemma 4 de 26B parametros totales con 4B activos (arquitectura MoE, segun la nomenclatura A4B), y Google distribuye junto a el un modelo asistente de 4 capas cuya cabeza de salida de 262.144 tokens domina el ancho de banda de memoria por paso en una sola GPU. Esta release v1 sustituye esa cabeza por una version cuantizada en `Q2_K` sobre una rejilla equilibrada, manteniendo un cuerpo de 4 capas en `F16`, y anade destilacion on-policy sobre 12.431 prompts con la cabeza congelada byte a byte.

Su relevancia practica es directa: en una unica RTX 4090 con `llama.cpp` upstream, alcanza 281,49 tok/s frente a 163,94 tok/s del modelo objetivo sin drafter (1,717x), y supera al competidor publico mas rapido (264,18 tok/s) por un 6,6%. El repo pesa 0,2 GB y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter MTP de 4 capas (cuerpo F16) con cabeza de salida cuantizada Q2_K; modelo base Gemma 4 MoE |
| Parametros totales | No disponible (el recuento del repo no esta verificado; el modelo base es de 26B) |
| Parametros activos | No disponible (el modelo base es A4B, ~4B activos) |
| Longitud de contexto | No disponible para el drafter; la cabeza de salida del asistente original maneja 262.144 tokens |
| Tipos de cuantizacion | Cuerpo en F16, cabeza de salida en Q2_K (rejilla equilibrada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gemma-4-26B-A4B-it-mtp-fresh-astra.gguf`, 201.441.440 bytes) |

## Arquitectura y entrenamiento

El drafter sigue el esquema MTP de decodificacion especulativa: un modelo auxiliar de 4 capas propone hasta `n` tokens por ronda (`--spec-draft-n-max 4` en la configuracion de referencia) y el modelo objetivo los valida en un unico forward pass. La innovacion de esta release es el reparto de precision: el cuerpo de 4 capas se mantiene en `F16` para preservar la calidad de las propuestas, mientras que la cabeza de salida de 262.144 tokens, que concentra el coste de ancho de banda, se cuantiza a `Q2_K` sobre una rejilla equilibrada. Esto reduce la huella del drafter a unos 201 MB.

El entrenamiento consta de cinco rondas iterativas sobre una RTX 4090, partiendo de cuantizacion compacta del asistente original y terminando en una destilacion on-policy con datos frescos y disjuntos sobre 12.431 prompts, con la cabeza `Q2_K` empaquetada mantenida congelada byte a byte. El benchmark se ejecuta sobre 80 prompts deterministas de `google/IFEval` excluidos de todos los datos de entrenamiento, con decodificacion greedy, cache KV en `q8_0` y dos ejecuciones en frio del baseline (dispersion A/A del 0,09%, 0 diferencias en la traza del modelo plano).

## Capacidades

- Decodificacion especulativa multi-token para `google/gemma-4-26B-A4B-it` en `llama.cpp` upstream, con `--spec-type draft-mtp`.
- Aceptacion media de 3,167 tokens vivos por ronda con `n=4` y `p=0`.
- Cero divergencias greedy de margen amplio atribuibles al drafter y cero diferencias sin clasificar en el benchmark publicado.
- Funciona tanto con decodificacion greedy como con muestreo no greedy (256,77 tok/s frente a 163,61 tok/s del objetivo plano en 16 prompts).
- Integracion con `llama-server` mediante flags estandar (`-md`, `-ngl`, `-ngld`, `-c`, `--cache-type-k/v`, `--jinja`).
- No es un modelo de chat ni de generacion autonoma: no tiene capacidades propias de razonamiento, codigo o vision; hereda las del modelo objetivo al que acompana.
- Solo ingles en los metadatos del repo.

## Casos de uso

- Servicio de inferencia de baja latencia en una sola GPU: emparejar el drafter con `gemma-4-26B-A4B-it` en `llama-server` con `-ngl 99 -ngld 99` para pasar de 163,94 a 281,49 tok/s en una RTX 4090, util en endpoints interactivos donde el tiempo hasta el primer token y el throughput sostenido son criticos.
- Generacion de codigo en produccion: en HumanEval el drafter alcanza 365,81 tok/s frente a 163,50 tok/s del objetivo plano (2,24x), lo que lo hace adecuado para asistentes de autocompletado o pipelines de CI/CD que generan parches y tests.
- Razonamiento matematico por lotes: en GSM8K rinde 375,76 tok/s frente a 163,69 tok/s del plano (2,30x), adecuado para evaluaciones masivas de problemas escolares o generacion de cadenas de razonamiento.
- Cumplimiento de instrucciones en agentes: en IFEval mantiene 281,49 tok/s con 1,066x sobre el competidor publico mas rapido, apto para flujos multi-paso donde el modelo debe respetar formatos estrictos.
- Despliegue en hardware de gama alta con memoria justa: el drafter ocupa solo 201 MB y el pico de VRAM del par completo es de 17.296 MiB, por lo que encaja en configuraciones de 24 GB con cuantizacion Q4_K_M del objetivo.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia reproducible para medir MTP frente a DFlash (222,01 tok/s) y DSpark (225,87 tok/s) bajo el mismo benchmark pareado.
- Servicio con muestreo estocastico: con temperatura activa mantiene 256,77 tok/s (1,569x sobre plano), adecuado para generacion creativa o diversa donde no se usa greedy.

## Benchmarks y rendimiento

Benchmark pareado en una RTX 4090 con `llama.cpp` upstream, 80 prompts deterministas de `google/IFEval`, usuario unico, greedy, cache KV `q8_0`.

| Modelo | Repositorio / tipo | tok/s ponderado | vs plano [IC 95%] | vs mas rapido publico [IC 95%] | Long. acept. viva | ms/ronda | VRAM pico (MiB) |
|---|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frio) | `unsloth/gemma-4-26B-A4B-it-GGUF` | 163,94 | baseline | — | — | — | 17.028 |
| Scientist42 GKD+D-PACE Q4_0 | `Scientist42/gemma-4-26B-A4B-it-mtp-dpace-Q4_0-GGUF` | 259,80 | 1,585x | — | 2,963 | 11,407 | 17.344 |
| xbill9 QAT-Exact Q4_0 | `xbill9/gemma-4-26B-A4B-it-qat-assistant-q4_0-exact-gguf` | 252,29 | 1,539x | — | 3,103 | 12,298 | 17.344 |
| AtomicChat MTP Q4_K_S (mas rapido publico) | `AtomicChat/gemma-4-26B-A4B-it-assistant-GGUF` | 264,18 | 1,611x | baseline | 3,110 | 11,773 | 17.410 |
| Unsloth MTP Q8_0 | `unsloth/gemma-4-26B-A4B-it-GGUF` | 254,53 | 1,552x | — | 3,128 | 12,290 | 17.544 |
| RachidAR QAT MTP IQ4_NL-q4emb | `RachidAR/gemma-4-26B-A4B-it-qat-assistant-q4_0-gguf` | 253,73 | 1,548x | — | 2,893 | 11,400 | 17.344 |
| RachidAR QAT MTP IQ3_M-q4emb | `RachidAR/gemma-4-26B-A4B-it-qat-assistant-q4_0-gguf` | 251,07 | 1,531x | — | 2,855 | 11,372 | 17.328 |
| Anbeeld/z-lab DFlash Q4_K_M | `Anbeeld/gemma-4-26B-A4B-it-DFlash-GGUF` | 222,01 | 1,354x | — | 2,561 | 11,534 | 18.454 |
| williamliao/makora-ai DSpark IQ4_XS | `williamliao/dspark_gemma4_26b-a4b-it-GGUF` | 225,87 | 1,378x | — | 2,509 | 11,106 | 18.574 |
| Ronda previa: Q2_K rejilla equilibrada | `draft-mtp`, `n=4`, `p=0` | 277,25 | 1,691x [1,645; 1,739] | 1,050x [1,040; 1,059] | 3,123 | 11,264 | 17.296 |
| **v1: cuerpo F16 + cabeza Q2_K congelada** | `draft-mtp`, `n=4`, `p=0` | **281,49** | **1,717x [1,670; 1,766]** | **1,066x [1,055; 1,076]** | **3,167** | **11,252** | **17.296** |

Evaluaciones adicionales en la misma ejecucion pareada:

| Conjunto | Plano tok/s | Mas rapido publico tok/s | Ronda previa tok/s | v1 tok/s | v1 vs mas rapido publico [IC 95%] | v1 vs ronda previa [IC 95%] |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (80 prompts) | 163,95 | 264,18 | 277,25 | 281,49 | 1,066x [1,055; 1,076] | 1,015x [1,008; 1,022] |
| HumanEval (20 prompts) | 163,50 | 352,36 | 364,41 | 365,81 | 1,038x [0,999; 1,078] | 1,004x [0,992; 1,014] |
| GSM8K (20 prompts) | 163,69 | 357,89 | 374,93 | 375,76 | 1,050x [1,036; 1,063] | 1,002x [0,994; 1,010] |
| Muestreo no greedy (16 prompts) | 163,61 | 243,51 | 251,55 | 256,77 | 1,054x [1,034; 1,077] | 1,021x [1,007; 1,035] |

Muestreo no greedy (16 prompts): objetivo plano 163,61 tok/s; el mas rapido publico en IFEval (AtomicChat MTP Q4_K_S) 238,66 tok/s (1,459x); este drafter 256,77 tok/s (1,569x sobre plano, 1,076x sobre el mas rapido publico en IFEval).

## Requisitos de hardware

- El drafter ocupa 201.441.440 bytes (~201 MB) en disco, por lo que la VRAM anadida es marginal frente al modelo objetivo.
- Pico de VRAM medido del par completo con el objetivo en Q4_K_M y cache KV `q8_0`: 17.296 MiB (~16,9 GiB).
- GPU de referencia del benchmark: una RTX 4090 de 24 GB. Cabe en consumer GPU de 24 GB con el objetivo cuantizado a Q4_K_M; en GPUs de 16 GB no cabe con esta configuracion de cache.
- Para despliegues de mayor contexto o lote, se recomienda A100 40/80 GB o H100; no hay mediciones publicadas en esas GPUs.
- Opciones de despliegue: `llama.cpp` upstream con `llama-server` y flags `--spec-type draft-mtp --spec-draft-n-max 4 --spec-draft-p-min 0`, `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput medido: 281,49 tok/s en IFEval, 365,81 tok/s en HumanEval y 375,76 tok/s en GSM8K; 11,252 ms por ronda en el caso IFEval.

## Comparativa con modelos similares

| Drafter | Tipo | tok/s (IFEval) | Long. acept. viva | VRAM pico (MiB) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **oneiron-dev MTP v1 (este)** | MTP, cuerpo F16 + cabeza Q2_K | **281,49** | **3,167** | **17.296** | Apache-2.0 | GGUF en HF |
| AtomicChat MTP Q4_K_S | MTP, Q4_K_S | 264,18 | 3,110 | 17.410 | No disponible | GGUF en HF |
| Scientist42 GKD+D-PACE Q4_0 | MTP, Q4_0 | 259,80 | 2,963 | 17.344 | No disponible | GGUF en HF |
| Unsloth MTP Q8_0 | MTP, Q8_0 | 254,53 | 3,128 | 17.544 | No disponible | GGUF en HF |
| RachidAR QAT MTP IQ4_NL-q4emb | MTP, QAT | 253,73 | 2,893 | 17.344 | No disponible | GGUF en HF |
| Anbeeld/z-lab DFlash Q4_K_M | DFlash | 222,01 | 2,561 | 18.454 | No disponible | GGUF en HF |
| williamliao/makora-ai DSpark IQ4_XS | DSpark | 225,87 | 2,509 | 18.574 | No disponible | GGUF en HF |

## Limitaciones y advertencias

- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion muy reciente (creada el 2026-12-18) sin validacion externa independiente.
- Los benchmarks son del propio autor, en una unica RTX 4090, con 80 prompts de IFEval y tan solo 20 prompts en HumanEval y GSM8K; los intervalos de confianza en HumanEval cruzan la unidad (1,038x [0,999; 1,078]), por lo que la ventaja en codigo no es concluyente.
- El drafter solo funciona emparejado con `google/gemma-4-26B-A4B-it` y con una version de `llama.cpp` que soporte `--spec-type draft-mtp`; no es un modelo autonomo.
- Solo ingles en los metadatos; no hay evaluacion multilingue.
- La cuantizacion Q2_K de la cabeza de salida puede introducir degradaciones en dominios fuera de los evaluados; el autor reporta 0 divergencias greedy de margen amplio, pero no se han publicado pruebas de regresion de calidad mas alla de esas metricas.
- El modelo base Gemma 4 puede tener terminos de uso adicionales de Google distintos de la licencia Apache-2.0 declarada en este repo; conviene revisar la licencia del modelo objetivo antes de uso comercial.
- La longitud de contexto practica depende de la configuracion del modelo objetivo y de la cache KV; el benchmark se ejecuto con `-c 4096`.
- El tamano de repo (0,2 GB) y el recuento de parametros no verificado no permiten inferir el tamano completo del sistema; el consumo real de VRAM viene dominado por el modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-26B-A4B-it-MTP-v1-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo asistente base: https://huggingface.co/google/gemma-4-26B-A4B-it-assistant
- Objetivo cuantizado usado en el benchmark: https://huggingface.co/unsloth/gemma-4-26B-A4B-it-GGUF
- Competidor mas rapido publico: https://huggingface.co/AtomicChat/gemma-4-26B-A4B-it-assistant-GGUF
- Drafter DFlash: https://huggingface.co/Anbeeld/gemma-4-26B-A4B-it-DFlash-GGUF
- Drafter DSpark: https://huggingface.co/williamliao/dspark_gemma4_26b-a4b-it-GGUF
- Drafter Scientist42: https://huggingface.co/Scientist42/gemma-4-26B-A4B-it-mtp-dpace-Q4_0-GGUF
- Drafter xbill9: https://huggingface.co/xbill9/gemma-4-26B-A4B-it-qat-assistant-q4_0-exact-gguf
- Drafter RachidAR: https://huggingface.co/RachidAR/gemma-4-26B-A4B-it-qat-assistant-q4_0-gguf
- Dataset de evaluacion: https://huggingface.co/datasets/google/IFEval
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
