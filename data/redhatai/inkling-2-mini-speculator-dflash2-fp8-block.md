# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block

## Resumen

Inkling-2-Mini-speculator.dflash2-FP8-block es un modelo "drafter" (borrador) para decodificacion especulativa, desarrollado por RedHatAI como version cuantizada en FP8 por bloques del Inkling-2-Mini-speculator.dflash2 en BF16. No es un modelo generativo autonomo, sino un componente auxiliar que propone tokens candidatos que luego verifica el modelo principal Inkling-2-Mini (de Thinking Machines). Su proposito es acelerar la inferencia del verificador sin degradar de forma apreciable la calidad de las respuestas aceptadas.

El modelo emplea una arquitectura de tres capas decoder con atencion deslizante de 1.024 tokens, y captura estados ocultos del verificador en los indices `[0, 41, 42, 47, 48]`. Genera bloques de borrador de tamano 8 con muestreo por ancla. La cuantizacion FP8 E4M3 en bloques de 128x128 reduce el fichero de pesos a 497.445.368 bytes (un 35,5 % menos que la version BF16), con escalas de activacion dinamicas calculadas en tiempo de inferencia.

Su relevancia radica en que permite obtener aproximadamente 2,18 veces el throughput del verificador solo, manteniendo una longitud de aceptacion muy cercana a la version BF16 en benchmarks como GSM8K, HumanEval, MBPP, MT-Bench y MRCR de contexto largo (hasta mas de 1 millon de tokens en pruebas experimentales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 3 capas con atencion deslizante de 1.024 tokens (drafter para decodificacion especulativa) |
| Parametros totales | 385.819.392 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como valor propio; el borrador usa ventana deslizante de 1.024 tokens y depende del verificador (se probo con limites de 32.768 y hasta 1.204.224 tokens en el verificador) |
| Tipos de cuantizacion | FP8 E4M3 en bloques de 128x128, escalas de activacion FP8 dinamicas por grupos de 128; componentes en BF16 (selector de candidatos, proyecciones de convolucion y normalizacion) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (`float-quantized`), 497.445.368 bytes |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa con tres capas decoder y atencion deslizante de 1.024 tokens. Durante la generacion captura los estados ocultos del verificador Inkling-2-Mini en los indices `[0, 41, 42, 47, 48]` y produce bloques de borrador de tamano 8 mediante muestreo por ancla. La cuantizacion se aplico con LLM Compressor 0.15.0 y compressed-tensors 0.20.1 usando el esquema `FP8_BLOCK` sobre 22 matrices seleccionadas (proyecciones de atencion, MLP y la proyeccion de entrada de estados ocultos del verificador), con precision FP32 para el escalado por bloques. El manifiesto de cuantizacion incluye checksums de origen y salida.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO. La innovacion tecnica principal es la combinacion de cuantizacion FP8 por bloques con decodificacion especulativa DFlash2 y rechazo estandar, que permite mantener la longitud de aceptacion casi identica a BF16 con un fichero de pesos un 35,5 % menor.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa en bloques de 8 con muestreo probabilistico.
- Integracion con el verificador Inkling-2-Mini mediante la captura de estados ocultos en indices concretos.
- Compatibilidad con rejection sampling estandar y con metricas por peticion de decodificacion especulativa en vLLM.
- Soporte de contexto largo heredado del verificador: se probo con prompts de hasta 1.196.481 tokens (limite experimental de 1.204.224 tokens).
- No es un modelo autonomo: no genera texto final, no tiene tool calling propio ni capacidades multimodales.
- Modo de razonamiento: el verificador asociado usa `--reasoning-parser inkling` y esfuerzo de razonamiento maximo en las evaluaciones.

## Casos de uso

- Aceleracion de inferencia en produccion con vLLM: desplegar el verificador Inkling-2-Mini con `--speculative-config` apuntando a este drafter para obtener aproximadamente 2,18 veces el throughput del verificador solo en H100.
- Servicio de chat multi-turno de baja latencia: con concurrencias de 1 a 128 y hasta 128 secuencias en servidor, el drafter mantiene la interactividad en cargas de MT-Bench y SPEED-Bench.
- Procesamiento de documentos largos (RAG y resumen): el par verificador+drafter mantiene longitudes de aceptacion de 4,5 a 4,9 tokens en rangos de 64K a mas de 1M tokens, adecuado para pipelines de analisis documental extenso.
- Generacion de codigo asistida: en HumanEval y MBPP la aceptacion FP8 (4,322 y 4,516) es practicamente identica a BF16 (4,361 y 4,436), por lo que sirve para asistentes de codigo en produccion.
- Razonamiento matematico en lote: en GSM8K y Math500 la aceptacion ronda 5,24 y 4,36 tokens por paso, util para servicios de resolucion de problemas con alto volumen.
- Evaluacion y benchmarking de infraestructura: usar este drafter como referencia para medir el impacto de la cuantizacion FP8 en decodificacion especulativa frente a BF16.
- Despliegue con memoria reducida: al ocupar un 35,5 % menos que BF16, permite servir el par especulativo en GPUs con menos VRAM disponible.

## Benchmarks y rendimiento

Longitud de aceptacion agrupada (1 + tokens aceptados / pasos de verificacion), temperatura 1, esfuerzo de razonamiento maximo, 8 propuestas probabilisticas, rejection sampling estandar, limite de salida 4.096 tokens:

| Benchmark | Peticiones emparejadas | BF16 | FP8-block |
|---|---:|---:|---:|
| GSM8K | 80 | 5,425 | 5,240 |
| HumanEval | 80 | 4,361 | 4,322 |
| Math500 | 80 | 4,439 | 4,361 |
| MBPP | 80 | 4,436 | 4,516 |
| MT-Bench | 160 | 3,369 | 3,349 |
| MRCR 8-needle | 100 | 5,019 | 4,803 |

SPEED-Bench cualitativo (930 peticiones, 11 categorias, concurrencia 32):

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

MRCR 8-needle por longitud de prompt (800 peticiones, 4 H100 con tensor parallel 4):

| Longitud | Peticiones | BF16 | FP8-block |
|---|---:|---:|---:|
| 4K-8K | 89 | 4,165 | 4,185 |
| 8K-16K | 89 | 4,259 | 4,211 |
| 16K-32K | 101 | 4,356 | 4,299 |
| 32K-64K | 97 | 4,517 | 4,506 |
| 64K-128K | 109 | 4,756 | 4,818 |
| 128K-256K | 98 | 4,954 | 4,868 |
| 256K-512K | 98 | 4,724 | 4,875 |
| 512K-1M | 92 | 4,516 | 4,536 |
| Above 1M | 27 | 4,810 | 4,892 |
| Overall | 800 | 4,558 | 4,568 |

Throughput: FP8-block entrega 2,18 veces el throughput del verificador solo y 1,008 veces el throughput del drafter BF16 (medias geometricas de 36 comparaciones emparejadas, una ejecucion por configuracion).

## Requisitos de hardware

- VRAM estimada del drafter: aproximadamente 0,5 GB para los pesos FP8 (497 MB); el consumo total depende del verificador Inkling-2-Mini.
- GPU recomendadas: NVIDIA H100 (configuracion evaluada de forma oficial con vLLM 0.34.1rc1.dev58+gba4b266df y AIPerf 0.13.0, tensor parallel 1; tensor parallel 4 para contexto extremo).
- Cabe en GPU consumer: no hay datos oficiales; por tamano de pesos es viable en GPUs consumer, pero el verificador asociado determina el requisito real.
- Opciones de despliegue: vLLM con soporte de Inkling 2 Mini, DFlash2 y compressed-tensors block FP8. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,18 veces el throughput del verificador solo en H100 con concurrencias de 1 a 128 y limite de 128 secuencias; limite de salida de 2.048 tokens con parada natural.
- Configuracion recomendada: `num_speculative_tokens` 7 para throughput, 8 para aceptacion; `--max-num-seqs` 64 para pruebas de aceptacion en contexto corto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2-FP8-block | 385,8 M | Ventana deslizante 1.024 tokens (drafter) | Aceptacion 5,240 en GSM8K, 4,322 en HumanEval; 2,18x throughput del verificador | No disponible | Hugging Face (1.292 descargas) |
| Inkling-2-Mini-speculator.dflash2 (BF16) | No disponible | Ventana deslizante 1.024 tokens (drafter) | Aceptacion 5,425 en GSM8K, 4,361 en HumanEval; 1,008x throughput del FP8 | No disponible | Hugging Face |
| Otros drafters de decodificacion especulativa | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita a la version BF16 del mismo drafter, ya que no se dispone de datos de otros modelos de decodificacion especulativa en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el verificador Inkling-2-Mini para producir texto final.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar el repositorio base.
- Idiomas soportados no disponibles.
- La cuantizacion FP8 introduce una ligera perdida de aceptacion frente a BF16 (por ejemplo, 5,240 frente a 5,425 en GSM8K y 4,803 frente a 5,019 en MRCR 8-needle).
- Los resultados de contexto extremo (mas de 1M tokens) se obtuvieron con un limite experimental de 1.204.224 tokens y cuatro H100 en tensor parallel 4; no son configuraciones de produccion estandar.
- Los prompts de benchmark tambien informaron la seleccion del checkpoint, lo que puede introducir sesgo en las metricas reportadas.
- Requiere una build de vLLM con soporte especifico de Inkling 2 Mini, DFlash2 y compressed-tensors block FP8; no funcionara en versiones genericas.
- Riesgo de alucinacion: no aplica directamente al drafter, pero las propuestas rechazadas dependen del verificador.
- El rendimiento medido corresponde a decodificacion; no se reportan metricas de calidad final de las respuestas generadas.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block
- Modelo base BF16: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Resultados de aceptacion por posicion: eval/acceptance-4096.csv (en el repositorio)
- Resultados SPEED-Bench: eval/speedbench-qualitative-4096.csv (en el repositorio)
- Resultados MRCR 8-needle: eval/mrcr-8needle-4096.csv (en el repositorio)
