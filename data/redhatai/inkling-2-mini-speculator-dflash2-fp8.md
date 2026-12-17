# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8

## Resumen

Inkling-2-Mini-speculator.dflash2-FP8 es un modelo borrador (drafter) para decodificacion especulativa del verificador Inkling 2 Mini (thinkingmachines/Inkling-2-Mini), publicado por RedHatAI. No es un modelo de lenguaje autonomo: se usa junto al verificador para proponer tokens que este valida, acelerando la generacion sin cambiar la distribucion de salida. Su arquitectura de borrador consta de tres capas decoder con atencion deslizante de 1.024 tokens y un bloque de borrador de tamano 8 con muestreo de ancla.

La variante FP8-block cuantiza los pesos a FP8 E4M3 en bloques de 128x128 con escalas de activacion dinamicas en grupos de 128, manteniendo en BF16 el selector de candidatos, las proyecciones de convolucion y las normalizaciones. El archivo de pesos ocupa 497.445.368 bytes, un 35,5 % menos que la version BF16, y los metadatos del Hub indican 385.819.392 parametros totales.

Es relevante porque permite desplegar decodificacion especulativa con DFlash2 en vLLM sobre GPUs H100 con una perdida minima de longitud de aceptacion (aceptacion agregada de 4,568 frente a 4,558 en BF16 en MRCR 8-needle) y un rendimiento del verificador 2,18 veces superior al modo solo verificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DFlash2: tres capas decoder con atencion deslizante de 1.024 tokens |
| Parametros totales | 385.819.392 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada para el borrador; el verificador se evalua con hasta 1.204.224 tokens (limite experimental) y 32.768 tokens en la configuracion de servicio recomendada |
| Tipos de cuantizacion | FP8 E4M3 en bloques de 128x128 con escalas de activacion FP8 dinamicas en grupos de 128; componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato float-quantized, esquema compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un borrador de tres capas decoder con atencion deslizante de 1.024 tokens, disenado para capturar los estados ocultos del verificador en los IDs de captura `[0, 41, 42, 47, 48]`. Genera bloques de borrador de tamano 8 mediante muestreo de ancla y se integra en vLLM con el metodo `dflash`. La cuantizacion se aplico con LLM Compressor 0.15.0 y compressed-tensors 0.20.1 usando `QuantizationModifier` con el esquema `FP8_BLOCK` sobre 22 matrices (proyecciones de atencion, MLP y proyeccion de entrada de estados ocultos del verificador), con escalas de bloque en FP32. El manifiesto de cuantizacion incluye checksums de origen y salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los datos de evaluacion indican que el borrador se selecciono usando prompts de benchmark, lo que conviene tener en cuenta al interpretar los resultados.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa junto al verificador Inkling 2 Mini.
- Integracion con vLLM mediante `--speculative-config` con metodo `dflash` y cuantizacion `compressed-tensors`.
- Soporte de muestreo probabilistico de borradores y rechazo estandar.
- Funcionamiento con hasta 7 u 8 tokens especulativos por paso (`num_speculative_tokens`).
- Evaluado en contextos largos de hasta mas de 1 millon de tokens (MRCR 8-needle).
- No es un modelo conversacional: no genera respuestas por si mismo ni soporta tool calling, agentes o capacidades multimodales.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: desplegar Inkling 2 Mini con este borrador para reducir la latencia por token generado, manteniendo la calidad del verificador gracias al rechazo estandar.
- Servicio de alto rendimiento en H100: la configuracion recomendada (TP=1, `max-model-len` 32768, `max-num-seqs` 128) permite servir cargas concurrentes con 2,18 veces mas rendimiento del verificador que el modo solo verificador.
- Evaluacion de agentes de razonamiento largo: el borrador mantiene aceptacion estable en prompts de hasta 1M de tokens, adecuado para pipelines con contexto extenso y modo de razonamiento maximo.
- Generacion de codigo asistida: los benchmarks de HumanEval y MBPP muestran aceptacion agregada de 4,322 y 4,516, lo que lo hace apto para tareas de codigo con verificador Inkling 2 Mini.
- Procesamiento de documentos largos (RAG y resumen): la aceptacion en MRCR 8-needle se mantiene por encima de 4,5 en la mayoria de rangos de longitud, util para resumen y extraccion sobre contextos de cientos de miles de tokens.
- Despliegue con memoria reducida: al ocupar un 35,5 % menos que la version BF16, permite ajustar presupuestos de VRAM en nodos con verificador y borrador co-localizados.

## Benchmarks y rendimiento

Aceptacion agregada (longitud de aceptacion agrupada, 1 + tokens aceptados / pasos de verificacion), BF16 frente a FP8-block, con 8 propuestas probabilisticas y rechazo estandar:

| Benchmark | Peticiones emparejadas | BF16 | FP8-block |
|---|---:|---:|---:|
| GSM8K | 80 | 5,425 | 5,240 |
| HumanEval | 80 | 4,361 | 4,322 |
| Math500 | 80 | 4,439 | 4,361 |
| MBPP | 80 | 4,436 | 4,516 |
| MT-Bench | 160 | 3,369 | 3,349 |
| MRCR 8-needle | 100 | 5,019 | 4,803 |

SPEED-Bench cualitativo (930 peticiones, concurrencia 32):

| Categoria | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| Coding | 89 | 4,110 | 4,107 |
| Humanities | 16 | 2,821 | 2,852 |
| Math | 36 | 5,115 | 5,060 |
| Multilingual | 80 | 3,398 | 3,356 |
| QA | 80 | 3,367 | 3,352 |
| RAG | 105 | 3,957 | 3,900 |
| Reasoning | 190 | 3,504 | 3,498 |
| Roleplay | 158 | 2,831 | 2,806 |
| STEM | 12 | 2,994 | 2,989 |
| Summarization | 80 | 3,923 | 3,925 |
| Writing | 84 | 2,984 | 2,964 |
| Overall | 930 | 3,388 | 3,373 |

Contexto largo MRCR 8-needle (800 peticiones, TP=4 en cuatro H100, limite experimental de 1.204.224 tokens):

| Longitud de prompt | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| 4K-8K | 89 | 4,165 | 4,185 |
| 8K-16K | 89 | 4,259 | 4,211 |
| 16K-32K | 101 | 4,356 | 4,299 |
| 32K-64K | 97 | 4,517 | 4,506 |
| 64K-128K | 109 | 4,756 | 4,818 |
| 128K-256K | 98 | 4,954 | 4,868 |
| 256K-512K | 98 | 4,724 | 4,875 |
| 512K-1M | 92 | 4,516 | 4,536 |
| Mas de 1M | 27 | 4,810 | 4,892 |
| Overall | 800 | 4,558 | 4,568 |

Rendimiento e interactividad: FP8-block logra 2,18 veces el rendimiento del modo solo verificador y 1,008 veces el rendimiento del borrador BF16 (medias geometricas de 36 comparaciones emparejadas, una ejecucion por configuracion, concurrencias de 1 a 128 en una H100).

## Requisitos de hardware

- Tamano del repositorio: 1,0 GB; archivo de pesos de 497.445.368 bytes.
- VRAM estimada: el borrador cabe holgadamente en GPU consumer; el requisito dominante es el verificador Inkling 2 Mini, no incluido en este repositorio.
- GPU recomendadas: NVIDIA H100 para las configuraciones evaluadas (TP=1 en concurrencias hasta 128; TP=4 para contexto de hasta 1,2M tokens).
- Despliegue: vLLM con soporte de Inkling 2 Mini, DFlash2 y compressed-tensors block FP8 (evaluado con vLLM 0.34.1rc1.dev58+gba4b266df y AIPerf 0.13.0).
- Configuracion recomendada: `--max-model-len 32768`, `--max-num-seqs 128`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.88`, `--no-enable-prefix-caching`, `num_speculative_tokens` 7 (8 para aceptacion), `draft_sample_method` probabilistico, `rejection_sample_method` estandar.
- Latencia y throughput: 2,18 veces el throughput del verificador frente al modo solo verificador; no se publican valores absolutos de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2 (BF16) | 385.819.392 | no especificado | Aceptacion agregada 4,558 en MRCR 8-needle; rendimiento base | no disponible | Hugging Face (RedHatAI) |
| Inkling-2-Mini-speculator.dflash2-FP8 (este) | 385.819.392 | no especificado | Aceptacion agregada 4,568 en MRCR 8-needle; 2,18x throughput del verificador | no disponible | Hugging Face (RedHatAI) |
| Otros borradores especulativos (EAGLE, Medusa, n-gram) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador thinkingmachines/Inkling-2-Mini y una version de vLLM con soporte de DFlash2 y compressed-tensors block FP8.
- Licencia no disponible en la informacion proporcionada; verificar terminos antes de uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingue depende del verificador.
- Los prompts de benchmark se usaron para seleccionar el checkpoint, lo que puede introducir sesgo en las metricas de aceptacion.
- La aceptacion agregada cae ligeramente en GSM8K, HumanEval, Math500, MT-Bench y MRCR 8-needle frente a BF16; no se garantiza equivalencia exacta en todos los dominios.
- Los resultados de contexto extremo (mas de 1M tokens) usan un limite experimental de 1.204.224 tokens y TP=4 en cuatro H100.
- Una ejecucion por configuracion en las pruebas de throughput; no se reportan intervalos de confianza.
- Riesgo de alucinacion y sesgos: heredados del verificador; el borrador no los mitiga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8
- Modelo base BF16: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Manifiesto de cuantizacion: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/quantization-manifest.json
- Resultados de aceptacion: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/eval/acceptance-4096.csv
- Resultados SPEED-Bench: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/eval/speedbench-qualitative-4096.csv
- Resultados MRCR 8-needle: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8/blob/main/eval/mrcr-8needle-4096.csv
