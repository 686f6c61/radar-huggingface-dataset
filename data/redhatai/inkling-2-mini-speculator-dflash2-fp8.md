# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8

## Resumen

Inkling-2-Mini-speculator.dflash2-FP8 es un modelo borrador (draft model) para decodificación especulativa, cuantizado en FP8 por bloques, publicado por RedHatAI. No es un modelo generativo autónomo: es el componente "speculator" que propone tokens candidatos para acelerar la inferencia del modelo verificador Inkling-2-Mini de Thinking Machines. Se distribuye como complemento del drafter original en BF16 y está pensado para desplegarse junto al verificador dentro de vLLM.

El borrador emplea tres capas de decoder con atención deslizante de 1.024 tokens y genera bloques de 8 propuestas con muestreo de ancla. La cuantización FP8 E4M3 en bloques de 128×128 afecta a las proyecciones de atención, MLP y a la proyección de entrada de estados ocultos del verificador, mientras que el selector de candidatos, las proyecciones de convolución y las normalizaciones permanecen en BF16. El resultado es un checkpoint de 385,8 millones de parámetros (497.445.368 bytes, un 35,5 % más pequeño que la versión BF16).

Su relevancia es práctica: permite mantener la tasa de aceptación del drafter en BF16 (3,234 frente a 3,226 de longitud de aceptación agrupada en SPEED-Bench) con menor huella de memoria, lo que libera VRAM para el verificador y mejora el throughput en despliegues de decodificación especulativa sobre H100.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 3 capas con atención deslizante de 1.024 tokens (modelo borrador para decodificación especulativa DFlash2) |
| Parametros totales | 385.836.132 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como modelo autónomo; opera sobre el contexto del verificador Inkling-2-Mini (hasta 32.768 tokens en la configuración de servicio) |
| Tipos de cuantizacion | FP8 E4M3 en pesos con bloques 128×128 y grupos dinámicos de activación FP8 de 128; componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el código de configuración Speculators incluido se rige por Apache 2.0) |
| Formato de pesos | safetensors (con código personalizado, compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un borrador de tres capas de decoder con atención deslizante limitada a 1.024 tokens. No predice tokens de forma autoregresiva completa, sino que genera bloques de 8 propuestas con muestreo de ancla, que el verificador Inkling-2-Mini valida en un solo paso. La captura de estados ocultos del verificador se realiza en las capas con identificadores [0, 41, 42, 47, 48], que alimentan la proyección de entrada del borrador.

La cuantización aplica FP8 E4M3 a los pesos en bloques de 128×128, con grupos dinámicos de activación FP8 de tamaño 128, en las proyecciones de atención, MLP y en la proyección de entrada de estados ocultos del verificador. El selector de candidatos, las proyecciones de convolución y las normalizaciones se mantienen en BF16 para preservar la calidad de la selección. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Decodificación especulativa: propone hasta 8 tokens candidatos por paso de verificación para acelerar la generación del modelo Inkling-2-Mini.
- Muestreo probabilístico del borrador y rechazo estándar, configurables en vLLM.
- Soporte de verificación adaptativa (desactivable mediante `enable_adaptive_verification`).
- Métricas por petición de decodificación especulativa (`--per-request-spec-decode-metrics summary`).
- Funcionamiento sobre contextos largos del verificador, validado hasta más de 1M de tokens en pruebas MRCR de 8 agujas.
- No genera texto de forma autónoma ni soporta tool calling, agentes o visión por sí mismo: hereda esas capacidades del verificador.

## Casos de uso

- Aceleración de inferencia en producción: desplegar el par borrador + verificador en vLLM para reducir la latencia de generación de Inkling-2-Mini manteniendo la calidad, con un borrador FP8 que ocupa menos VRAM que la versión BF16.
- Servicio de razonamiento de alto throughput: usar 7 propuestas por paso (configuración de barrido de throughput) para maximizar tokens por segundo en cargas de razonamiento y matemáticas, donde la longitud de aceptación es mayor (5,144 en BF16 y 4,870 en FP8 en la categoría Math).
- Generación de código asistida: integrar el par en pipelines de autocompletado o generación de código, aprovechando la aceptación de 3,951 en la categoría Coding con 89 peticiones emparejadas.
- Procesamiento de documentos largos y RAG: emplear el borrador sobre el verificador con contextos de hasta 1M de tokens para resumir o responder preguntas sobre corpus extensos, con aceptación de 4,521 agrupada en MRCR.
- Atención al cliente multi-turno: servir conversaciones con contexto largo y baja latencia, apoyándose en la aceptación estable en las categorías QA (3,056) y Roleplay (2,685).
- Evaluación comparativa de cuantizaciones: usar el checkpoint como referencia para medir el impacto de FP8 por bloques frente a BF16 en la tasa de aceptación antes de adoptar la cuantización en producción.
- Despliegue multi-GPU: escalar el verificador con tensor parallelism (validado con tamaño 4 en H100) mientras el borrador FP8 reduce el coste de memoria del conjunto.

## Benchmarks y rendimiento

Longitud de aceptación agrupada (uno más tokens aceptados dividido por pasos de verificación) en SPEED-Bench, 930 peticiones emparejadas, 8 propuestas, temperatura 1,0, esfuerzo de razonamiento máximo y límite de salida de 4.096 tokens:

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

Aceptación en contexto largo (MRCR de 8 agujas, 800 peticiones emparejadas, tensor parallel 4 en H100):

| Longitud de prompt | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| 4K–8K | 89 | 4,225 | 4,190 |
| 8K–16K | 89 | 4,225 | 4,224 |
| 16K–32K | 101 | 4,279 | 4,185 |
| 32K–64K | 97 | 4,475 | 4,519 |
| 64K–128K | 109 | 4,671 | 4,663 |
| 128K–256K | 98 | 4,748 | 4,839 |
| 256K–512K | 98 | 4,558 | 4,828 |
| 512K–1M | 92 | 4,530 | 4,583 |
| Más de 1M | 27 | 4,520 | 4,606 |
| Overall | 800 | 4,481 | 4,521 |

Los datos de throughput e interactividad se publican como gráficas y CSV en el repositorio (SPEED-Bench Coding, MT-Bench, GSM8K, HumanEval, MBPP y Math500), con salidas fijas de 2.048 tokens y una H100 por configuración. No se han publicado resultados de benchmarks de calidad del modelo verificador en la información disponible.

## Requisitos de hardware

- VRAM del borrador: el checkpoint pesa 497.445.368 bytes (aproximadamente 0,5 GB); en inferencia requiere además memoria para activaciones y estados ocultos del verificador, por lo que el consumo real es mayor que el tamaño del fichero.
- GPU recomendadas: NVIDIA H100 para la configuración evaluada (vLLM 0.34.1rc1.dev58+gba4b266df y AIPerf 0.13.0); el verificador puede escalarse con tensor parallelism (validado con tamaño 4).
- GPU de consumo: no disponible; no se han publicado pruebas en RTX 4090 u otras GPU consumer.
- Despliegue: vLLM con soporte de Inkling-2-Mini, DFlash2 y compressed-tensors block FP8; configuración de ejemplo con `--max-model-len 32768`, `--max-num-seqs 64`, `--max-num-batched-tokens 8192` y `--gpu-memory-utilization 0.88`.
- Throughput y latencia: no se proporcionan cifras numéricas en la información disponible; solo gráficas y CSV enlazados en el repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2-FP8 (este) | 385,8 M | depende del verificador | FP8 E4M3 por bloques | no disponible | Hugging Face |
| Inkling-2-Mini-speculator.dflash2 (BF16) | no disponible | depende del verificador | BF16 | no disponible | Hugging Face |
| Otros borradores especulativos (EAGLE, Medusa) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros borradores no está disponible en la información proporcionada; el contraste más relevante es con la versión BF16 del mismo drafter, que ofrece una aceptación prácticamente idéntica (3,226 frente a 3,234) con un checkpoint un 35,5 % mayor.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el verificador Inkling-2-Mini y una build de vLLM con soporte específico de DFlash2 y compressed-tensors block FP8.
- La licencia no está declarada en la información disponible; el código de configuración Speculators incluido se rige por Apache 2.0, pero la licencia de los pesos debe verificarse antes de uso comercial.
- La aceptación en Math cae de 5,144 (BF16) a 4,870 (FP8), la mayor degradación observada entre categorías.
- Los idiomas soportados no están documentados; las capacidades multilingües dependen del verificador.
- Riesgo de alucinación y sesgos: heredados del modelo verificador, no caracterizados en esta ficha.
- La configuración de referencia usa `enable_adaptive_verification: false` y desactiva el prefix caching en las pruebas de aceptación; otros ajustes pueden alterar los resultados.
- El número de propuestas óptimo difiere según el objetivo: 7 para throughput y 8 para la configuración de aceptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8
- Modelo base (BF16): https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Manifiesto de cuantización: quantization-manifest.json (en el repositorio)
- Licencia Apache 2.0 del código Speculators: licenses/Speculators-Apache-2.0.txt (en el repositorio)
- Gráficas de throughput: eval/speed_bench_coding.png, eval/mtbench.png, eval/gsm8k.png, eval/humaneval.png, eval/mbpp.png, eval/math500.png
- Gráficas interactivas AIPerf: eval/throughput-2048-aiperf.html
- CSV de throughput: eval/throughput-2048.csv
