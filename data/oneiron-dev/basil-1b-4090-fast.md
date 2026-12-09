# oneiron-dev/Basil-1B-4090-Fast

## Resumen

Basil-1B-4090-Fast es un runtime de inferencia distribuido como repositorio de Hugging Face por oneiron-dev, no un conjunto de pesos. Su proposito es ejecutar los modelos Basil-1B de Rhine AI Lab (Rhine-AI/basil-1b y Rhine-AI/basil-1b-tsd) sobre una unica NVIDIA RTX 4090 (Ada Lovelace, SM89), aprovechando las tensor cores FP8 nativas de esa GPU. El runtime descarga los pesos del repositorio correspondiente en el primer arranque y cuantiza las capas lineales a FP8 en tiempo de carga.

El modelo subyacente, Basil-1B, es un transformer con bucle (looped transformer) que repite un nucleo de cinco capas hasta cuatro veces por cada paso de decodificacion por difusion de bloques, reutilizando proyecciones invariantes al bucle. El runtime anade tres optimizaciones: FP8 nativo en SM89 mediante torch._scaled_mm, hoisting de computo invariante al bucle con CUDA Graphs estaticos, y una politica de profundidad de bucle dinamica (early_R2_late_R4) que reduce la profundidad media efectiva de 4,00 a 2,80 sin reentrenar.

Es relevante porque el camino de servicio FP8 del proyecto original restringe la ejecucion FP8 a Hopper y Blackwell (SM90+), dejando a los usuarios de RTX 4090 en BF16. Este runtime recupera aceleraciones de 1,5x a 1,6x frente al mismo modelo en BF16 sobre esa GPU, con un pico de VRAM por debajo de 2 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle (looped transformer) y decodificacion por difusion de bloques; nucleo de 5 capas repetido hasta 4 veces por paso |
| Parametros totales | no disponible (el nombre indica 1B; no se confirma en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (bloques de decodificacion de 32 tokens) |
| Tipos de cuantizacion | FP8 W8A8 (sm89_w8a8_fp8) en tiempo de carga; BF16 como referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (runtime); pesos upstream sin licencia declarada en el Hub |
| Formato de pesos | pesos descargados desde Hugging Face en el primer arranque; cuantizacion FP8 aplicada en carga; no se especifica el formato de almacenamiento |

## Arquitectura y entrenamiento

El modelo base Basil-1B emplea una arquitectura de transformer con bucle: un nucleo de cinco capas se ejecuta hasta cuatro veces por cada paso de difusion de bloques, reutilizando las proyecciones del preludio (DiagonalWrite) y los terminos de modulacion (adaLN_modulation) que son invariantes al bucle. La decodificacion combina difusion de bloques con un modo gated_of que compromete varios tokens por pase forward (hasta 3,38 tokens por forward en la configuracion FP8). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El runtime de oneiron-dev introduce tres innovaciones tecnicas. Primero, FP8 nativo en SM89 mediante torch._scaled_mm con bias BF16 fusionado y acumulacion rapida, con una aceleracion de kernel de 1,90x (0,0314 ms frente a 0,0596 ms en BF16) y coseno de 0,9993. Segundo, hoisting de computo invariante al bucle y captura de CUDA Graphs estaticos por bucket activo y profundidad de bucle, con paridad de coseno de logits de 0,999835 frente a la referencia en PyTorch puro. Tercero, profundidad de bucle dinamica sobre una unica KV cache compartida (early_R2_late_R4): dos pasadas de nucleo en la primera mitad de cada bloque de 32 tokens y cuatro en la segunda, reduciendo la profundidad media efectiva de 4,00 a 2,80 sin reentrenamiento.

## Capacidades

- Generacion de texto autoregresiva mediante decodificacion por difusion de bloques con compromiso multi-token por forward.
- Razonamiento matematico: evaluado en GSM8K con precision de retencion de 0,6719 a 0,7500 segun configuracion.
- Decodificacion acelerada en una sola GPU de consumo (RTX 4090) con FP8 nativo.
- Politica de profundidad de bucle configurable (fixed o early_R2_late_R4) para intercambiar velocidad y precision.
- Modos de decodificacion seleccionables: stepwise (referencia lenta token a token), lossless y gated_of.
- Soporte de dos variantes de pesos: basil-1b y basil-1b-tsd (esta ultima con mayor throughput agregado).
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues en la informacion disponible.

## Casos de uso

- Prototipado de investigacion en decodificacion por difusion de bloques: el runtime permite experimentar con politicas de profundidad de bucle (fixed frente a early_R2_late_R4) y modos de decodificacion sobre una RTX 4090, sin necesidad de GPU de datacenter.
- Evaluacion de modelos looped transformer en hardware de consumo: investigadores que quieran medir el impacto de la profundidad de bucle en precision y throughput pueden usar los modos stepwise, lossless y gated_of como referencias comparables.
- Servicio de generacion de texto de baja latencia en estaciones de trabajo con RTX 4090: con 813,97 tok/s agregados y 1,82 GiB de VRAM pico, el modelo deja margen para ejecutar otras tareas en la misma GPU.
- Razonamiento matematico ligero en entornos con recursos limitados: la precision retenida en GSM8K (0,6719-0,7500) permite tareas de resolucion de problemas aritmeticos con un consumo de memoria inferior a 2 GiB.
- Benchmarking de kernels FP8 en Ada Lovelace: el repositorio sirve como referencia reproducible de torch._scaled_mm con bias fusionado y CUDA Graphs para comparar implementaciones propias.
- Despliegue en pipelines de investigacion que requieran throughput alto por GPU unica: la aceleracion de 1,5x-1,6x frente a BF16 reduce el tiempo de barrido en experimentos de evaluacion a gran escala.

## Benchmarks y rendimiento

Resultados medidos en 64 problemas GSM8K no vistos (hasta 1024 tokens generados, batch uno, una RTX 4090, PyTorch 2.10.0+cu128, ejecucion LP-097b-basil1b-sm89-4090-release).

| Repo upstream | Precision | Modo | Politica de bucle | GSM8K | tok/s agregado | tok/s medio | Aceleracion pareada vs BF16 gated_of | TPF | Tiempo forward | R_eff | VRAM pico |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| basil-1b | BF16 | stepwise (n=16) | fixed | 0,8750 | 182,07 | 181,29 | - | 0,87 | 4,79 ms | 4,00 | 2,39 GiB |
| basil-1b | BF16 | lossless | fixed | 0,7344 | 279,27 | 277,92 | 0,530x | 2,07 | 7,42 ms | 4,00 | 2,39 GiB |
| basil-1b | BF16 | gated_of | fixed | 0,7031 | 470,72 | 524,10 | 1,000x | 3,15 | 6,70 ms | 4,00 | 2,39 GiB |
| basil-1b | SM89 FP8 | lossless | fixed | 0,6875 | 417,35 | 418,95 | 0,799x | 2,04 | 4,89 ms | 4,00 | 1,82 GiB |
| basil-1b | SM89 FP8 | gated_of | fixed | 0,7500 | 748,03 | 796,07 | 1,519x | 3,38 | 4,52 ms | 4,00 | 1,82 GiB |
| basil-1b | SM89 FP8 | gated_of | early_R2_late_R4 | 0,6719 | 813,97 | 848,67 | 1,619x | 3,21 | 3,94 ms | 2,81 | 1,82 GiB |
| basil-1b-tsd | BF16 | prefix_eb | fixed | 0,7031 | 405,42 | 423,68 | 0,766x | 2,74 | 6,77 ms | 4,00 | 2,51 GiB |
| basil-1b-tsd | BF16 | gated_of | fixed | 0,7031 | 514,91 | no disponible | no disponible | no disponible | no disponible | 4,00 | no disponible |

Resultados adicionales de la configuracion mas rapida (basil-1b-tsd, FP8, gated_of, early_R2_late_R4): 819,40 tok/s agregados, 925,22 tok/s medios, 1,673x de aceleracion pareada frente a TSD BF16 gated_of (514,91 tok/s) y 4,50x frente a base BF16 stepwise (182,07 tok/s), 3,17 TPF, 3,86 ms por forward, R_eff 2,80, GSM8K 0,6875, VRAM pico 1,94 GiB.

## Requisitos de hardware

- GPU: NVIDIA RTX 4090 (Ada Lovelace, SM89) como objetivo principal; el runtime depende de tensor cores FP8 de SM89 y de torch._scaled_mm.
- VRAM: 1,82 GiB pico con basil-1b en FP8; 1,94 GiB pico con basil-1b-tsd en FP8; 2,39-2,51 GiB en BF16.
- Cabe holgadamente en cualquier GPU consumer con al menos 4 GiB de VRAM, aunque el camino FP8 requiere SM89 (RTX 4090; otras Ada Lovelace no se mencionan).
- Despliegue: CLI propio del repositorio que descarga los pesos en el primer arranque; requiere PyTorch 2.10.0+cu128, Triton y CUDA Graphs.
- Throughput medido: 813,97-819,40 tok/s agregados en la configuracion mas rapida; 748,03 tok/s en la de mayor precision; 3,86-4,52 ms por forward.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K retenida | Throughput en RTX 4090 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Basil-1B-4090-Fast (basil-1b, FP8) | ~1B (no confirmado) | no disponible | 0,7500 | 748,03 tok/s agregados | Apache-2.0 (runtime); pesos upstream sin licencia | Hugging Face (runtime) |
| Basil-1B-4090-Fast (basil-1b-tsd, FP8) | ~1B (no confirmado) | no disponible | 0,6875 | 819,40 tok/s agregados | Apache-2.0 (runtime); pesos upstream sin licencia | Hugging Face (runtime) |
| Basil-1B upstream en BF16 | ~1B (no confirmado) | no disponible | 0,7031 | 470,72 tok/s agregados | no disponible | Hugging Face (Rhine-AI) |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la comparativa se limita a las variantes del propio Basil-1B.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo un runtime. Los pesos se descargan de Rhine-AI/basil-1b y Rhine-AI/basil-1b-tsd, cuyos repositorios en el Hub no declaran licencia, lo que genera incertidumbre sobre el uso comercial de los pesos aunque el runtime sea Apache-2.0.
- La ruta FP8 esta ligada a SM89 (RTX 4090); no se documenta funcionamiento en otras GPU Ada Lovelace ni en arquitecturas anteriores.
- La politica early_R2_late_R4 reduce la precision retenida en GSM8K (0,6719 frente a 0,7500 con bucle fijo), por lo que no es adecuada cuando prima la exactitud.
- El modo stepwise, usado como referencia de maxima precision (0,8750), es muy lento (182,07 tok/s) y solo se midio en 16 problemas.
- La evaluacion se limita a GSM8K con 64 problemas y batch uno; no hay datos sobre otros dominios, idiomas ni contextos largos.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue del modelo base.
- El rendimiento depende de la version de PyTorch (2.10.0+cu128) y de Triton; cambios de version pueden romper las CUDA Graphs capturadas.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio del runtime: https://huggingface.co/oneiron-dev/Basil-1B-4090-Fast
- Pesos base: https://huggingface.co/Rhine-AI/basil-1b
- Pesos TSD: https://huggingface.co/Rhine-AI/basil-1b-tsd
- Pagina del proyecto Basil: https://basil.rhinelab.ai
- Codigo fuente upstream: https://github.com/Rhine-AI-Lab/basil
