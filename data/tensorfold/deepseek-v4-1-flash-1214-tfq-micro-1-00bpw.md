# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw es una cuantizacion mixta de precision ultra compacta del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicada por TensorFold. Emplea el esquema propietario TFQ6 (TFP6 v6) con precision mixta entre 0,50 y 4,50 bits por peso (bpw), combinando tecnicas como zero-LUT IH-4 SWAR, LDLQ-H y MCKP, y se distribuye en formato `tensorfold` con pesos safetensors.

El objetivo declarado del autor es reducir la huella de memoria del modelo hasta unos 81,2 GiB de pesos activos en RAM/VRAM, de modo que pueda ejecutarse en equipos con 128 GB de memoria unificada (Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X/GB10 y AMD Strix Halo). El repositorio ocupa 290,2 GB, ya que una parte (Engram, `model-00047/00048`, 186,6 GiB) se transmite directamente desde NVMe mediante `O_DIRECT` o mmap.

Es relevante porque demuestra la viabilidad de ejecutar modelos MoE de gran tamano en hardware de consumo o estaciones de trabajo con memoria unificada, con metricas de rendimiento medidas en un Apple M5 Ultra y en un Surface Laptop Ultra con RTX Spark N1X. La licencia es MIT y el pipeline declarado es `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con expertos enrutados, expertos compartidos y componente DSpark; detalles completos del modelo base no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo es MoE, pero el recuento no esta publicado en la informacion proporcionada) |
| Longitud de contexto | no disponible en la model card; las pruebas de rendimiento se realizaron con 32K y 64K de contexto |
| Tipos de cuantizacion | TFQ6 (TFP6 v6) de precision mixta, 0,50..4,50 bpw; variantes A8 y A16; variante Metal 4 Q4a/Q5; pesos densos en FP8/BF16 nativo y MXFP4 para DSpark |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors con formato propietario `tensorfold` (`.tffp6` para MoE); libreria `tensorfold` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, de arquitectura MoE. La cuantizacion TFQ6 v6 aplica precision mixta entre 0,50 y 4,50 bpw a los expertos enrutados (`moe_L00..L39.tffp6`, 63,99 GiB, con 1,0000 bpw de peso y 1,0111 bpw de archivo, A8 Hadamard y verificacion XXH64 en 40/40 capas). Los componentes densos, atencion, experto compartido y DSpark (`nonmoe-00001..00004`, 17,17 GiB) se mantienen en FP8/BF16 nativo y MXFP4 para DSpark (`mtp.0..2`). El componente Engram (`model-00047/00048`, 186,6 GiB) se transmite desde disco en lugar de cargarse en memoria.

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base. La innovacion tecnica destacable es el esquema de cuantizacion TFQ6 con zero-LUT IH-4 SWAR, LDLQ-H y MCKP, orientado a minimizar la huella de memoria manteniendo la calidad, junto con el soporte de carga en streaming de NVMe y el decodificador especulativo DSpark presente en el modelo base.

## Capacidades

- Generacion de texto en modo prosa, con decodificacion medida en las pruebas del autor.
- Razonamiento y matematicas: la model card reporta pruebas de matematicas (consulta `311`) con resultado PASS.
- Generacion de codigo: pruebas de decodificacion de codigo con resultado `rc=0` y precision DSpark del 74,5% en el Surface Laptop Ultra.
- Capacidades de vision: el pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada de imagen, aunque no se detallan capacidades concretas.
- Recuperacion de informacion en contexto largo: prueba needle a 11,5K tokens con resultado PASS/EXACT.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local de un MoE de gran tamano en portatiles con 128 GB de memoria unificada: el modelo esta disenado para Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X/GB10 y AMD Strix Halo, con unos 81,2 GiB de pesos activos que dejan margen en maquinas de 128 GB.
- Asistencia de codigo en estacion de trabajo: con decodificacion de codigo de 136,9 tok/s en M5 Ultra y 48,0 tok/s en RTX Spark N1X, es adecuado para autocompletado y generacion de codigo en entornos locales sin GPU de datacenter.
- Razonamiento matematico y resolucion de problemas: las pruebas del autor muestran PASS en consultas de matematicas a 121,6 tok/s en M5 Ultra y 48,2-50,2 tok/s en RTX Spark N1X, con calidad KL especifica para el dominio de matematicas.
- Procesamiento de documentos largos y recuperacion en contexto: la prueba needle a 11,5K tokens con resultado PASS/EXACT y el soporte de contexto de 32K/64K en las pruebas permiten tareas de resumen y QA sobre documentos extensos.
- Inferencia con memoria limitada mediante streaming desde NVMe: el componente Engram de 186,6 GiB se transmite con `O_DIRECT`/mmap sin cargarse en RAM, lo que permite ejecutar el modelo en equipos con menos de 290 GB de memoria.
- Evaluacion de tecnicas de cuantizacion extrema: el autor publica evaluaciones KL FP64 exactas (48x1024, 49.104 tokens, vocabulario de 129.280) que permiten comparar variantes A8, A16 y Metal 4 Q4a/Q5 en tareas de codigo, matematicas y perplejidad.
- Despliegue en pipelines de generacion multimodal: al declarar el pipeline `image-text-to-text`, puede integrarse en flujos que combinen texto e imagen, aunque las capacidades concretas de vision no estan detalladas.

## Benchmarks y rendimiento

Evaluacion KL FP64 exacta (48x1024, 49.104 tokens, vocabulario de 129.280):

| Modelo | RAM activa | MoE bpw | KL global | Codigo KL / Top-1 | Matematicas KL / Top-1 | Top-1 | Top-5 | PPL (ref. 2,8082) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1.15bpw (A8) | ~90,6 GiB | 1,1500 | 0,3192 | 0,1186 / 92,53% | 0,1129 / 93,80% | 85,32% | 97,26% | 3,3559 (+19,50%) |
| TFQ Micro 1.15bpw (A16) | ~90,6 GiB | 1,1500 | 0,3206 | 0,1199 / 92,54% | 0,1154 / 93,62% | 85,25% | 97,19% | 3,3563 (+19,52%) |
| TFQ Micro 1.15bpw (Metal 4 Q4a/Q5) | 94,7 GiB | 1,1500 | 0,3384 | 0,1231 / 92,42% | 0,1367 / 93,24% | 84,72% | 97,08% | 3,4061 (+21,29%) |
| TFQ Micro 1.00bpw (A16) | ~81,2 GiB | 1,0000 | 0,4080 | 0,1516 / 91,01% | 0,1534 / 92,77% | 82,74% | 96,30% | 3,5824 (+27,57%) |
| TFQ Micro 1.00bpw (A8) | ~81,2 GiB | 1,0000 | 0,4086 | 0,1520 / 90,96% | 0,1504 / 92,82% | 82,82% | 96,27% | 3,5858 (+27,69%) |
| TFQ Micro 1.00bpw (Metal 4 Q4a/Q5) | 85,2 GiB | 1,0000 | 0,4278 | 0,1610 / 90,69% | 0,1684 / 92,22% | 82,33% | 96,09% | 3,6352 (+29,45%) |

Rendimiento en vivo en Apple M5 Ultra (TensorFold Metal 4 + DSpark, contexto de 32K):

| Cuantizacion | RAM fijada | Prefill 11,5k | Decodificacion codigo | Matematicas (`311`) | Needle 11,5k (`ORBIT-7492-SIGMA`) | Decodificacion prosa |
|---|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1.00bpw | 85,2 GiB | 2.565 tok/s (4,48 s) | 136,9 tok/s | 121,6 tok/s (PASS) | 93,9 tok/s (PASS) | 78,0 tok/s |
| TFQ Micro 1.15bpw | 94,7 GiB | 2.550 tok/s (4,51 s) | 124,7 tok/s | 118,8 tok/s (PASS) | 94,9 tok/s (PASS) | 71,0 tok/s |

Rendimiento en vivo en Microsoft Surface Laptop Ultra (NVIDIA RTX Spark N1X `sm_121a`, 128 GB, TensorFold CUDA + DSpark, contexto de 64K, 254 GB/s de LPDDR5X unificada, 48 SMs, 76,9 GiB de pesos activos, 63,3 s de carga en frio):

| Cuantizacion | Pesos activos | Prefill 11,5k | Decodificacion codigo (A\*) | Matematicas (`311`) | Needle 11,5k (`ORBIT-7492-SIGMA`) | Decodificacion prosa |
|---|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1.00bpw | 76,9 GiB (64,0 MoE + 12,9 densos) | 649,3 tok/s (17,7 s) | 48,0 tok/s (`rc=0`, 74,5% precision DSpark) | 48,2-50,2 tok/s (PASS) | 38,1-39,6 tok/s (EXACT) | 31,9 tok/s |

## Requisitos de hardware

- VRAM/RAM activa estimada: unos 81,2 GiB para la variante 1.00bpw (63,99 GiB MoE + 17,17 GiB densos); 85,2 GiB fijados en M5 Ultra y 76,9 GiB de pesos activos (64,0 MoE + 12,9 densos) en RTX Spark N1X.
- Almacenamiento: repositorio de 290,2 GB, con 186,6 GiB de Engram transmitidos desde NVMe mediante `O_DIRECT`/mmap.
- GPU recomendadas: Apple Silicon M3/M4/M5 Max/Ultra, NVIDIA RTX Spark N1X/GB10 (128 GB), AMD Strix Halo (128 GB). No se recomienda para GPU de consumo con menos de 128 GB de memoria unificada o dedicada.
- Cabe en GPU de consumo: si, en equipos con 128 GB de memoria unificada (Apple Silicon Max/Ultra, RTX Spark N1X, Strix Halo); no cabe en GPUs consumer convencionales de 24-48 GB.
- Opciones de despliegue: libreria `tensorfold` con backend TensorFold Metal 4 (Apple) y TensorFold CUDA (NVIDIA `sm_121a`), con decodificador especulativo DSpark. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en M5 Ultra, prefill de 11,5k a 2.565 tok/s, decodificacion de codigo a 136,9 tok/s y prosa a 78,0 tok/s; en RTX Spark N1X, prefill de 11,5k a 649,3 tok/s, decodificacion de codigo a 48,0 tok/s y prosa a 31,9 tok/s (contexto de 64K). Carga en frio de 63,3 s en RTX Spark N1X.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw | no disponible | no disponible (32K/64K en pruebas) | KL 0,4080; Top-1 82,74%; PPL 3,5824 (+27,57%) | MIT | Hugging Face (TensorFold) |
| DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw | no disponible | no disponible (32K en pruebas) | KL 0,3192; Top-1 85,32%; PPL 3,3559 (+19,50%) | MIT | Hugging Face (TensorFold) |
| DeepSeek-V4.1-Flash-1214 (base, sin cuantizar) | no disponible | no disponible | no disponible | no disponible | Hugging Face (`deepseek-ai`) |

La comparativa se limita a las variantes publicadas por el mismo autor y al modelo base; no se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,00 bpw introduce una degradacion medible: la perplejidad aumenta un 27,57% respecto a la referencia (3,5824 frente a 2,8082) y la precision Top-1 baja al 82,74%, frente al 85,32% de la variante 1.15bpw.
- La variante Metal 4 Q4a/Q5 rinde peor que A8/A16 en calidad (KL 0,4278 y PPL +29,45% en 1.00bpw), por lo que la eleccion de backend afecta al resultado.
- El recuento de parametros no esta verificado y la model card advierte de no inferir tamano de pesos ni VRAM a partir de el.
- Requiere hardware especifico con 128 GB de memoria unificada y la libreria `tensorfold`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- El componente Engram (186,6 GiB) depende de streaming desde NVMe, lo que exige almacenamiento rapido y puede afectar a la latencia en escenarios de acceso frecuente.
- Los datos de benchmarks son evaluaciones KL y pruebas internas del autor, no resultados de benchmarks estandar (MMLU, HumanEval, GSM8K); no se han publicado resultados de esos benchmarks en la informacion disponible.
- No se dispone de informacion sobre sesgos, idiomas soportados, tool calling, agentes ni restricciones adicionales de uso comercial mas alla de la licencia MIT.
- La fecha de creacion (2026-12-16) y el modelo base deben verificarse en el repositorio oficial antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.00bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio de la libreria `tensorfold`: no disponible en la informacion proporcionada
- Paper, blog o demo: no disponibles en la informacion proporcionada
