# verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF

## Resumen

Qwen4-35B-A3B-REAP-20B-12GB-GGUF es una cuantizacion GGUF de un modelo derivado de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) desarrollado por Qwen. La variante concreta ha sido creada por el usuario verycoololiver (obstudio.org) aplicando poda de expertos enrutados mediante la tecnica REAP (Layerwise Cerebras REAP, arXiv:2510.13999) sobre la version TableFree de gr0010/Qwen4-35B-A3B-TableFree, que a su vez elimina la tabla PLE de n-gramas de 41 GB del modelo original.

El resultado es un modelo de aproximadamente 20.200 millones de parametros totales con unos 3.000 millones activos por token, obtenido al podar los expertos enrutados de 256 a 128 en las 40 capas MoE. El objetivo es claro: hacer viable la inferencia en calidad 4-bit real dentro de 12 GB de VRAM o 16 GB de RAM, algo imposible con el modelo original (cuyo Q4_K_M pesa unos 33 GB mas un sidecar Engram de 10-38 GB) y tambien con el TableFree sin podar (20,56 GiB en Q4_K_XL). Los archivos IQ4_XS (9,88 GiB) y Q4_K_M (11,10 GiB) caben en GPUs de 12 GB y Macs de 16 GB, conservando vision (mmproj) y MTP, y sin necesidad de flag `--ple` ni archivo sidecar.

Es relevante ahora porque demuestra que la poda estructurada de expertos sobre un MoE multimodal permite mantener capacidades de razonamiento y codigo (90% en GSM8K y 70-85% en HumanEval pass@1 segun la evaluacion del autor) con la mitad del peso, abriendo el despliegue en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal image-text-to-text, derivada de Qwen4-35B-A3B con poda REAP de expertos enrutados (256 a 128 en 40 capas MoE) |
| Parametros totales | 19.355.674.496 (metadatos del Hub); ~20,2B segun la model card |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | 32.768 tokens verificados en los benchmarks del autor (`-c 32768`); contexto maximo nominal no disponible |
| Tipos de cuantizacion | IQ4_XS (9,88 GiB), Q4_K_M (11,10 GiB), Q5_K_M (12,91 GiB), Q6_K (14,84 GiB), Q8_0 (19,20 GiB); calibradas con imatrix desde Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file, sin sidecar PLE/Engram) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Qwen4 con 35B de parametros totales y 3B activos, pensado para tareas image-text-to-text. La variante TableFree elimina la tabla PLE (n-gram sidecar) de 41 GB que el modelo original requiere en la capa 2. Sobre esa base, el autor aplica poda REAP (`weighted_ean_sum`) capa a capa, reduciendo los expertos enrutados de 256 a 128 en las 40 capas MoE.

La seleccion de expertos se calibro con un conjunto equilibrado de 128 muestras de chat Qwen4 (codigo, matematicas/razonamiento y general) con 65.536 tokens. Segun la model card, los 128 expertos conservados retienen el 89,0% de la masa de activacion ponderada por router y el 82,6% de todos los enrutamientos, sin expertos raros de pico (conteo minimo de enrutamiento 278). Las cuantizaciones se generaron con llama.cpp (commit `10c75011184e`) a partir de Q8_0 y calibracion imatrix. Se conservan intactos los componentes de vision (mmproj) y MTP (multi-token prediction).

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas: 90,0% de exact-match en GSM8K (subconjunto de 20 problemas) tanto en Q4_K_M como en IQ4_XS.
- Generacion de codigo: 70,0% HumanEval pass@1 con Q4_K_M y 85,0% con IQ4_XS (subconjunto de 20 problemas, ejecucion real).
- Vision: pipeline image-text-to-text con mmproj conservado.
- MTP (multi-token prediction) intacto en los GGUF.
- Modo de razonamiento con etiquetas think y parametro `reasoning_effort` (evaluado con `reasoning_effort=low`).
- Compatibilidad con endpoints y con el ecosistema llama.cpp, Ollama y LM Studio.
- Soporte de `--lora` en llama.cpp: probado junto con el LoRA de agente `qwen4-35b-a3b-pi-all-efforts-f16.gguf` de verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF.
- Tool calling y soporte de agentes: no documentado de forma explicita en la informacion disponible (el LoRA de agente asociado sugiere uso agentico, pero no hay detalle de la API).

## Casos de uso

- Asistente de codigo local en GPU de 12 GB: con Q4_K_M (11,10 GiB) o IQ4_XS (9,88 GiB) se puede ejecutar en una RTX 3060 12GB o RTX 4070 con `-ngl 99`, generando codigo Python con 70-85% de pass@1 en HumanEval y sin offload a RAM.
- Razonamiento matematico en estaciones de trabajo modestas: el 90% de exact-match en GSM8K con 3B de parametros activos permite resolver problemas aritmeticos de varios pasos en portatiles con 16 GB de RAM a traves de llama.cpp u Ollama.
- Analisis de imagenes con descripcion textual: al conservar el mmproj, se puede usar como pipeline image-text-to-text para describir capturas, diagramas o documentos escaneados en un Mac de 16 GB (Apple Silicon) con IQ4_XS.
- Agente con LoRA especializado: el autor verifico la carga combinada del GGUF Q4_K_M con su LoRA de agente en una Tesla T4 de 16 GB, lo que habilita flujos agenticos multi-paso en hardware de gama media.
- Despliegue en contexto largo (32K): verificado con `-c 32768` en T4 con `-ngl 99 -fa on`, adecuado para resumir documentos largos o mantener conversaciones extensas con atencion flash.
- Servidor de inferencia con vLLM/TGI alternativo: al ser GGUF, el despliegue natural es llama.cpp u Ollama; para entornos con endpoints compatibles se puede usar llama.cpp server o LM Studio, aunque no hay datos de integracion con vLLM/TGI en la informacion disponible.
- Prototipado de investigacion sobre poda MoE: el modelo sirve como referencia reproducible para comparar calidad frente a peso (PPL de WikiText-2 pasa de 7,72 a 13,79-14,06) en experimentos de compresion.

## Benchmarks y rendimiento

Evaluacion del autor con ajustes deterministas (`temperature=0`, `reasoning_effort=low`, `max_tokens=1536`, llama.cpp, mismos subconjuntos de 20 problemas):

| Metrica | TableFree 256E Q4_K_XL (20,56 GiB) | REAP 128E Q4_K_M (11,10 GiB) | REAP 128E IQ4_XS (9,88 GiB) |
|---|---:|---:|---:|
| Tamano del GGUF | 20,56 GiB | 11,10 GiB (-46%) | 9,88 GiB (-52%) |
| GSM8K exact-match | 95,0% (19/20) | 90,0% (18/20) | 90,0% (18/20) |
| HumanEval pass@1 | 65,0% (13/20) | 70,0% (14/20) | 85,0% (17/20) |
| Etiqueta think limpia / tasa de parada | 100% / 95-100% | 100% / 85-90% | 100% / 95-100% |
| Perplejidad WikiText-2 (10 chunks) | 7,7198 | 13,7872 | 14,0595 |
| Velocidad decode en CPU (Xeon 4 vCPU) | 4,4 tok/s | 4,9 tok/s | 4,2 tok/s |

Rendimiento en GPU (1x NVIDIA Tesla T4, 16 GB VRAM, 320 GB/s, llama.cpp b13467 CUDA 12.8, `-ngl 99 -fa 1 -r 3`):

| Cuantizacion | Tamano | Prefill pp512 | Prefill pp2048 | Decode tg128 | Contexto verificado |
|---|---:|---:|---:|---:|---|
| IQ4_XS | 9,88 GiB | 1.121,1 ± 159,0 tok/s | 1.178,3 ± 3,5 tok/s | 55,07 ± 0,77 tok/s | 8K y 32K |
| Q4_K_M | 11,10 GiB | 1.141,6 ± 0,8 tok/s | 1.114,5 ± 4,5 tok/s | 55,16 ± 0,59 tok/s | 8K y 32K + `--lora` |
| Q5_K_M | 12,91 GiB | 1.112,8 ± 2,0 tok/s | no disponible | 52,00 ± 0,41 tok/s | 8K |

No hay resultados de benchmarks estandar completos (MMLU, HumanEval completo, etc.) en la informacion disponible; los datos anteriores corresponden a subconjuntos de 20 problemas definidos por el autor.

## Requisitos de hardware

- IQ4_XS (9,88 GiB): cabe en GPUs de 12 GB (RTX 3060 12GB, RTX 4070) y Macs de 16 GB; verificado en T4 de 16 GB con contexto de 32K.
- Q4_K_M (11,10 GiB): recomendado como opcion por defecto; cabe en 12 GB de VRAM y 16 GB de RAM con margen para KV cache; probado con `-ngl 99` y `--lora` en T4.
- Q5_K_M (12,91 GiB): requiere GPU de 16 GB o Mac de 24 GB.
- Q6_K (14,84 GiB): requiere GPU o Mac de 24 GB.
- Q8_0 (19,20 GiB): requiere 24 GB o mas (la model card esta truncada en este punto; el requisito exacto no esta disponible).
- GPU recomendadas segun los datos: NVIDIA Tesla T4 16 GB (medida), cualquier GPU de 12 GB para IQ4_XS/Q4_K_M.
- Despliegue: llama.cpp (commit de referencia `10c75011184e` o posterior), Ollama, LM Studio, servidor llama.cpp con endpoints compatibles. No hay datos de vLLM o TGI.
- Throughput medido en T4: ~55 tok/s de decode con ambas cuantizaciones 4-bit y ~1.110-1.180 tok/s de prefill. En CPU Xeon de 4 vCPU: 4,2-4,9 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | ~35B / 3B | no disponible | referencia; Q4_K_M ~33 GB + sidecar Engram 10-38 GB | Apache 2.0 (base) | Hugging Face |
| TableFree 256E Q4_K_XL | ~35B / 3B | no disponible | GSM8K 95%, HumanEval 65%, PPL 7,72 (20,56 GiB) | Apache 2.0 | Hugging Face |
| Este modelo (REAP 128E Q4_K_M) | ~20,2B / 3B | 32K verificado | GSM8K 90%, HumanEval 70%, PPL 13,79 (11,10 GiB) | Apache 2.0 | Hugging Face, 4.021 descargas |
| Este modelo (REAP 128E IQ4_XS) | ~20,2B / 3B | 32K verificado | GSM8K 90%, HumanEval 85%, PPL 14,06 (9,88 GiB) | Apache 2.0 | Hugging Face |

No hay datos de otros modelos MoE comparables de terceros en la informacion proporcionada; la comparativa se limita a las variantes del mismo linaje Qwen4-35B-A3B.

## Limitaciones y advertencias

- Perplejidad en WikiText-2 degradada: pasa de 7,72 a 13,79-14,06 tras la poda y la eliminacion de la tabla PLE, lo que indica peor cobertura de conocimiento factual de cola larga (trivia de Wikipedia).
- Evaluaciones con subconjuntos pequenos (20 problemas) y ajustes deterministas; los porcentajes tienen alta varianza y no sustituyen a benchmarks completos.
- Tasa de parada en Q4_K_M de 85-90% (frente a 95-100% en IQ4_XS), lo que puede dejar respuestas truncadas o sin cierre en algunos casos.
- Solo ingles y chino; no hay soporte multilingue documentado para espanol.
- Contexto maximo nominal no disponible; solo se ha verificado 32K con atencion flash.
- Capacidades de tool calling y agentes no documentadas de forma explicita; el uso agentico depende del LoRA externo del mismo autor.
- Modelo comunitario derivado (no oficial de Qwen) con solo 2 likes y 4.021 descargas; la reproducibilidad depende de un commit concreto de llama.cpp (`10c75011184e`).
- La model card esta truncada en la seccion de Q8_0; faltan datos de requisitos para esa cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y del TableFree antes de produccion.
- Riesgo de alucinacion no medido en la informacion disponible; la degradacion de PPL sugiere mayor propension en conocimiento factual.

## Enlaces

- Hugging Face: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF
- Resultados de benchmark GPU: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF/blob/main/gpu_bench_results.json
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base TableFree: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- LoRA de agente: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF
- Paper REAP: https://arxiv.org/abs/2510.13999
- Autor: https://obstudio.org
