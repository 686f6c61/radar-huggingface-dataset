# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8

## Resumen

Inkling-2-Mini-speculator.dflash2-FP8 es un modelo borrador (drafter) para decodificacion especulativa del verificador Inkling-2-Mini, desarrollado por Red Hat AI sobre la base del speculator DFlash2 en BF16 de Thinking Machines. No es un modelo generativo autonomo: se emplea junto al verificador para proponer tokens candidatos que el modelo grande valida en paralelo, acelerando la inferencia sin alterar la distribucion de salida.

La arquitectura del borrador consta de tres capas decoder con atencion deslizante de 1.024 tokens, y propone bloques de 8 tokens con muestreo de ancla. Esta edicion aplica cuantizacion FP8 E4M3 en bloques de 128x128 a las proyecciones de atencion, MLP y a la proyeccion de entrada de estados ocultos del verificador, manteniendo en BF16 el selector de candidatos, las proyecciones de convolucion y las normalizaciones.

Con 385.836.132 parametros totales y un fichero de pesos de 497.445.368 bytes (un 35,5 % mas pequeno que la version BF16), el modelo reduce el coste de memoria del borrador manteniendo una longitud de aceptacion practicamente identica a la del original en las pruebas publicadas, lo que lo hace relevante para despliegues de decodificacion especulativa en produccion con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 3 capas con atencion deslizante de 1.024 tokens (modelo borrador para decodificacion especulativa) |
| Parametros totales | 385.836.132 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio indicada (`--max-model-len 32768`); aceptacion evaluada hasta mas de 1M tokens en MRCR |
| Tipos de cuantizacion | FP8 E4M3 en bloques 128x128 (pesos) con grupos dinamicos de activacion FP8 de 128; componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el checkpoint; el codigo de configuracion Speculators incluido se rige por Apache 2.0 |
| Formato de pesos | safetensors (custom_code, compressed-tensors) |

## Arquitectura y entrenamiento

El borrador es un transformer decoder de tres capas con ventana de atencion deslizante de 1.024 tokens, disenado para proponer bloques de 8 tokens mediante muestreo de ancla. La captura de estados ocultos del verificador utiliza los IDs `[0, 41, 42, 47, 48]` de Inkling-2-Mini, de modo que el borrador condiciona sus propuestas a representaciones internas del modelo grande. Esta edicion FP8 cuantiza en bloques de 128x128 los pesos de atencion, MLP y la proyeccion de entrada de estados ocultos del verificador, con activaciones FP8 dinamicas agrupadas en 128; el selector de candidatos, las proyecciones de convolucion y las normalizaciones permanecen en BF16.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la cuantizacion por bloques compatible con compressed-tensors, que reduce el peso del borrador un 35,5 % frente a BF16 conservando la longitud de aceptacion: en SPEED-Bench (930 peticiones emparejadas) la aceptacion global pasa de 3,226 en BF16 a 3,234 en FP8-block, y en MRCR 8-needle (800 peticiones) de 4,481 a 4,521.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa junto al verificador Inkling-2-Mini; no genera texto de forma autonoma.
- Propuesta de bloques de 8 tokens con muestreo de ancla y muestreo probabilistico del borrador.
- Compatibilidad con rechazo estandar (standard rejection sampling) y verificacion adaptativa configurable (desactivada en las pruebas publicadas).
- Aceptacion mantenida en cargas de codigo, matematicas, multilingue, QA, RAG, razonamiento, roleplay, STEM, resumen y escritura segun SPEED-Bench.
- Aceptacion mantenida en contextos largos de hasta mas de 1M tokens (MRCR 8-needle).
- Integracion con vLLM mediante `--speculative-config` con metodo `dflash` y cuantizacion `compressed-tensors`.
- Soporte de tensor parallelism (evaluado con TP=1 y TP=4).
- No dispone de tool calling, vision, audio ni modo de razonamiento propios; esas capacidades residen en el verificador.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: desplegar el borrador junto a Inkling-2-Mini con `num_speculative_tokens` entre 7 y 8 para aumentar el throughput agregado manteniendo la distribucion de salida del verificador.
- Servicio de codigo asistido: el borrador mantiene una aceptacion de 3,951 en la categoria Coding de SPEED-Bench (frente a 3,959 en BF16), adecuado para pipelines de autocompletado y generacion de codigo con salidas de 2.048 tokens.
- Razonamiento matematico por lotes: aceptacion de 4,870 en Math y 2,911 en STEM, util en servicios de resolucion de problemas con verificacion estandar.
- RAG sobre documentos extensos: aceptacion de 3,721 en RAG y mantenimiento en contextos de 512K a 1M tokens (4,583 y 4,606), apropiado para resumen y QA sobre corpus largos.
- Atencion al cliente multi-turno: la ventana de servicio de 32.768 tokens y el soporte de 64 secuencias activas permiten gestionar conversaciones concurrentes con decodificacion acelerada.
- Reduccion de huella de memoria en GPUs H100: el checkpoint de 497 MB frente a los ~770 MB en BF16 libera memoria para el verificador y la cache KV en despliegues con `--gpu-memory-utilization 0.88`.
- Evaluacion comparativa de decodificacion especulativa: usar las metricas por peticion (`--per-request-spec-decode-metrics summary`) para medir aceptacion y throughput en distintos dominios antes de fijar la configuracion.

## Benchmarks y rendimiento

Aceptacion agrupada (longitud de aceptacion = 1 + tokens aceptados / pasos de verificacion) en SPEED-Bench, 930 peticiones emparejadas, 8 propuestas, temperatura 1,0:

| Categoria | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| Coding | 89 | 3,959 | 3,951 |
| Humanities | 16 | 2,682 | 2,678 |
| Math | 36 | 5,144 | 4,870 |
| Multilingual | 80 | 3,244 | 3,239 |
| QA | 80 | 3,146 | 3,056 |
| RAG | 105 | 3,710 | 3,721 |
| Reasoning | 190 | 3,291 | 3,321 |
| Roleplay | 158 | 2,690 | 2,685 |
| STEM | 12 | 2,921 | 2,911 |
| Summarization | 80 | 3,805 | 3,854 |
| Writing | 84 | 2,882 | 2,928 |
| Overall | 930 | 3,226 | 3,234 |

Aceptacion en contexto largo (MRCR 8-needle, 800 peticiones emparejadas, TP=4 en H100):

| Longitud de prompt | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| 4K-8K | 89 | 4,225 | 4,190 |
| 8K-16K | 89 | 4,225 | 4,224 |
| 16K-32K | 101 | 4,279 | 4,185 |
| 32K-64K | 97 | 4,475 | 4,519 |
| 64K-128K | 109 | 4,671 | 4,663 |
| 128K-256K | 98 | 4,748 | 4,839 |
| 256K-512K | 98 | 4,558 | 4,828 |
| 512K-1M | 92 | 4,530 | 4,583 |
| Above 1M | 27 | 4,520 | 4,606 |
| Overall | 800 | 4,481 | 4,521 |

No se publican resultados de benchmarks de calidad del verificador (MMLU, HumanEval, GSM8K) atribuibles a este borrador; las cifras de throughput agregado se presentan solo como graficas (SPEED-Bench Coding, MT-Bench, GSM8K, HumanEval, MBPP, Math500) y CSV, sin valores numericos en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 0,5 GB para los pesos FP8 (497.445.368 bytes); el grueso de la VRAM corresponde al verificador Inkling-2-Mini y a la cache KV.
- GPU evaluada: NVIDIA H100, tanto con TP=1 como con TP=4 para contexto largo.
- Cabe en GPU consumer por tamano de pesos, pero el requisito real lo marca el verificador y el soporte de FP8 por bloques de compressed-tensors en vLLM.
- Despliegue: vLLM con soporte de Inkling-2-Mini, DFlash2 y compressed-tensors block FP8; version de referencia `0.34.1rc1.dev58+gba4b266df`. No se documenta soporte en llama.cpp, Ollama ni TGI.
- Configuracion de servicio de referencia: `--tensor-parallel-size 1`, `--max-model-len 32768`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.88`.
- Throughput: se publican graficas de throughput agregado con salidas fijas de 2.048 tokens y 7 propuestas por paso, pero no se indican cifras numericas de latencia o tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2-FP8 (este) | 385.836.132 | 32.768 en servicio | FP8 E4M3 bloques 128x128 | no disponible | Borrador DFlash2 para Inkling-2-Mini |
| Inkling-2-Mini-speculator.dflash2 (BF16) | no disponible | 32.768 en servicio | BF16 | no disponible | Version base; aceptacion 3,226 en SPEED-Bench |
| Otros borradores de decodificacion especulativa | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion con datos es frente a la version BF16 del mismo borrador: FP8-block reduce el fichero de pesos un 35,5 % y mantiene la aceptacion global (3,234 frente a 3,226 en SPEED-Bench; 4,521 frente a 4,481 en MRCR).

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador Inkling-2-Mini y una build de vLLM con soporte de DFlash2 y compressed-tensors block FP8; no funciona en stacks genericos.
- No se especifica licencia del checkpoint; el uso comercial queda condicionado a la licencia del modelo base y del verificador, que no consta en la informacion disponible.
- Idiomas soportados no documentados; la cobertura multilingue depende del verificador.
- La aceptacion cae en algunas categorias tras la cuantizacion: Math pasa de 5,144 a 4,870 y QA de 3,146 a 3,056, lo que puede reducir la ganancia de velocidad en esos dominios.
- Las pruebas se realizaron con configuraciones concretas (8 propuestas para aceptacion, 7 para throughput, temperatura 1,0, sin verificacion adaptativa ni prefix caching); otros ajustes pueden alterar los resultados.
- No se publican datos de sesgos ni de tasas de alucinacion del sistema completo; el borrador no genera contenido final, por lo que estos riesgos recaen en el verificador.
- Los resultados de throughput solo estan disponibles como graficas, sin valores numericos verificables en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8
- Modelo base (BF16): https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0 del codigo Speculators: licenses/Speculators-Apache-2.0.txt (incluida en el repositorio)
- Manifest de cuantizacion: quantization-manifest.json (incluido en el repositorio)
- CSV de throughput: eval/throughput-2048.csv (incluido en el repositorio)
- Plots interactivos AIPerf: eval/throughput-2048-aiperf.html (incluido en el repositorio)
