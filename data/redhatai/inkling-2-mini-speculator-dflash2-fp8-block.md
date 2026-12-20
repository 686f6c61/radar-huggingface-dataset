# RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block

## Resumen

Inkling-2-Mini-speculator.dflash2-FP8-block es un modelo borrador (drafter) para decodificacion especulativa, publicado por RedHatAI como version cuantizada a FP8 en bloques del borrador BF16 `Inkling-2-Mini-speculator.dflash2`. No es un modelo generativo autonomo: se usa junto al verificador `thinkingmachines/Inkling-2-Mini` en vLLM para acelerar la decodificacion mediante el metodo DFlash2, proponiendo bloques de tokens que el modelo grande acepta o rechaza en un unico paso de verificacion.

El componente pesa 385.819.392 parametros (repo de 1,0 GB) y emplea una arquitectura de borrador con tres capas de decoder y atencion deslizante de 1.024 tokens. La cuantizacion FP8 E4M3 en bloques de 128x128 reduce el fichero de pesos a 497.445.368 bytes (un 35,5 % menos que BF16), manteniendo tasas de aceptacion practicamente identicas al borrador original.

Su relevancia radica en el coste de despliegue: segun los datos del autor, el borrador FP8-block ofrece 2,18 veces mas throughput que la inferencia solo con verificador y 1,008 veces el throughput del borrador BF16, con una penalizacion minima en aceptacion, lo que lo convierte en una pieza util para servicios de inferencia de alto rendimiento en H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador (drafter) para decodificacion especulativa DFlash2: 3 capas de decoder con atencion deslizante de 1.024 tokens |
| Parametros totales | 385.819.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor nominal; evaluado con prompts de hasta 1.196.481 tokens (limite experimental de 1.204.224 tokens) como borrador del verificador |
| Tipos de cuantizacion | FP8 E4M3 en pesos, bloques de 128x128, con escalado en FP32; activaciones FP8 dinamicas en grupos de 128; componentes en BF16 (selector de candidatos, proyecciones de convolucion y normalizacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `float-quantized` de compressed-tensors) |

## Arquitectura y entrenamiento

El modelo es un borrador de tres capas de decoder con atencion deslizante de 1.024 tokens, disenado para el metodo DFlash2. Captura los estados ocultos del verificador en los indices `[0, 41, 42, 47, 48]` y genera bloques de 8 tokens con muestreo de ancla (anchor sampling); en la configuracion de servicio se usan 7 propuestas por paso. La cuantizacion FP8-block se aplico con LLM Compressor 0.15.0 y compressed-tensors 0.20.1 mediante `QuantizationModifier` con el esquema `FP8_BLOCK` sobre 22 matrices (proyecciones de atencion, MLP y proyeccion de entrada del estado oculto del verificador), con escalas de bloque en FP32 y escalas de activacion calculadas dinamicamente en inferencia. El manifiesto de cuantizacion lista las 22 matrices y los checksums de origen y salida.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. El modelo base es `RedHatAI/Inkling-2-Mini-speculator.dflash2`, del que esta ficha es una version cuantizada.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa en bloques de hasta 8 tokens con muestreo probabilistico.
- Integracion con el verificador `thinkingmachines/Inkling-2-Mini` mediante vLLM con soporte de DFlash2 y compressed-tensors block FP8.
- Rechazo de muestras estandar (standard rejection sampling) y metricas por peticion de decodificacion especulativa (`--per-request-spec-decode-metrics`).
- Funcionamiento con contextos muy largos: evaluado hasta 1,2 millones de tokens en pruebas MRCR 8-needle.
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling ni agentes por si mismo, y no se documentan capacidades multilingues ni de vision/audio.

## Casos de uso

- Servicio de inferencia de alto throughput con Inkling 2 Mini: desplegar el verificador con este borrador en vLLM para reducir la latencia por token en produccion; el autor reporta 2,18 veces el throughput del verificador solo en H100.
- Atencion al cliente y chat multi-turno: con `--max-model-len 32768` y concurrencia de hasta 128 secuencias, el borrador acelera conversaciones largas donde la decodificacion autoregresiva domina el coste.
- Procesamiento de documentos extensos (RAG): la evaluacion con MRCR 8-needle muestra aceptacion estable (4,568 de media en 800 peticiones) con prompts de hasta 1,2 millones de tokens, adecuado para resumen y QA sobre corpus muy grandes.
- Generacion de codigo en pipelines de CI/CD: la categoria Coding de SPEED-Bench mantiene aceptacion de 4,107 frente a 4,110 en BF16, por lo que la aceleracion no degrada la calidad en tareas de programacion.
- Razonamiento matematico y STEM: aceptacion de 5,060 en Math y 2,989 en STEM en SPEED-Bench; util en servicios de resolucion de problemas con modo de razonamiento maximo.
- Evaluacion comparativa de borradores: el modelo sirve como referencia para medir el impacto de la cuantizacion FP8-block en la aceptacion (GSM8K, HumanEval, Math500, MBPP, MT-Bench) antes de adoptar el borrador en produccion.
- Despliegue en nodos con memoria limitada: al ocupar un 35,5 % menos que el borrador BF16, permite servir el verificador con mayor `gpu-memory-utilization` o mas secuencias concurrentes en la misma GPU.

## Benchmarks y rendimiento

Los datos publicados miden la longitud de aceptacion agrupada (uno mas los tokens de borrador aceptados dividido por los pasos de verificacion), con temperatura 1, esfuerzo de razonamiento maximo, 8 propuestas probabilisticas y rechazo estandar. No son benchmarks de calidad del modelo generativo.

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

MRCR 8-needle por longitud de prompt (800 peticiones, 4 H100, tensor parallel 4, limite experimental de 1.204.224 tokens):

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
| Mas de 1M | 27 | 4,810 | 4,892 |
| Overall | 800 | 4,558 | 4,568 |

Throughput: 2,18 veces el throughput del verificador solo y 1,008 veces el del borrador BF16 (medias geometricas de 36 comparaciones emparejadas, una ejecucion por configuracion, H100, concurrencias de 1 a 128).

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 497.445.368 bytes (unos 0,5 GB); el repo completo, 1,0 GB. La VRAM real depende del verificador Inkling 2 Mini y de la configuracion de vLLM.
- GPU recomendadas: el autor evaluo en NVIDIA H100 con vLLM `0.34.1rc1.dev58+gba4b266df` y AIPerf `0.13.0`; las pruebas de 1M de contexto usaron 4 H100 con tensor parallel 4.
- GPU de consumo: no se documenta soporte en GPU consumer; el borrador requiere vLLM con soporte de DFlash2 y compressed-tensors block FP8, y el verificador asociado es un modelo mucho mayor.
- Opciones de despliegue: vLLM con `--speculative-config` usando `"method":"dflash"`, `"quantization":"compressed-tensors"`, `"num_speculative_tokens":7` y `"draft_sample_method":"probabilistic"`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,18 veces el throughput del verificador solo en H100; 1,008 veces el borrador BF16; configuracion de referencia con `--max-model-len 32768`, `--max-num-seqs 128`, `--max-num-batched-tokens 8192` y `--gpu-memory-utilization 0.88`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-speculator.dflash2-FP8-block | 385,8 M | no disponible (evaluado hasta 1,2M como borrador) | Aceptacion 3,373 en SPEED-Bench; 2,18x throughput frente a verificador solo | no disponible | Hugging Face (RedHatAI), 1.454 descargas |
| Inkling-2-Mini-speculator.dflash2 (BF16) | no disponible | no disponible | Aceptacion 3,388 en SPEED-Bench; 1,008x menos throughput que FP8-block | no disponible | Hugging Face (RedHatAI) |
| thinkingmachines/Inkling-2-Mini (verificador) | no disponible | 32.768 en configuracion de servicio; 1.204.224 experimental | Base de la comparacion; throughput 2,18x inferior al par verificador+borrador FP8 | no disponible | Hugging Face (thinkingmachines) |

No se dispone de datos de otros borradores de decodificacion especulativa en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de un verificador concreto (Inkling 2 Mini) y con el metodo DFlash2 en vLLM; no puede usarse para generacion directa.
- Requiere una version de vLLM con soporte de Inkling 2 Mini, DFlash2 y compressed-tensors block FP8; versiones anteriores no cargaran los pesos.
- La cuantizacion FP8-block reduce ligeramente la aceptacion frente a BF16 en la mayoria de benchmarks (por ejemplo, GSM8K de 5,425 a 5,240 y MRCR 8-needle de 5,019 a 4,803), aunque MBPP y algunas franjas de contexto largo mejoran.
- Los resultados de throughput proceden de una unica ejecucion por configuracion y de prompts que tambien se usaron para seleccionar el checkpoint, por lo que deben interpretarse como medidas de decodificacion, no como garantia de rendimiento en produccion.
- La licencia no esta disponible en la informacion proporcionada; debe verificarse antes de cualquier uso comercial.
- Los idiomas soportados no estan documentados; la categoria Multilingual de SPEED-Bench muestra aceptacion algo inferior a la media (3,356 frente a 3,373 global).
- El limite de contexto de 1.204.224 tokens es experimental y se evaluo con tensor parallel 4; no es una configuracion de produccion por defecto.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad del borrador; al ser un componente de decodificacion, estos riesgos recaen en el verificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2-FP8-block
- Modelo base (borrador BF16): https://huggingface.co/RedHatAI/Inkling-2-Mini-speculator.dflash2
- Verificador Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Resultados de aceptacion por posicion: eval/acceptance-4096.csv (en el repositorio del modelo)
- Resultados SPEED-Bench: eval/speedbench-qualitative-4096.csv (en el repositorio del modelo)
- Resultados MRCR 8-needle: eval/mrcr-8needle-4096.csv (en el repositorio del modelo)
- Manifiesto de cuantizacion: quantization-manifest.json (en el repositorio del modelo)
