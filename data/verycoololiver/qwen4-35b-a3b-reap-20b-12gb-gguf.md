# verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF

## Resumen

Qwen4-35B-A3B-REAP-20B-12GB-GGUF es una version cuantizada y podada del modelo Qwen/Qwen4-35B-A3B, desarrollada por el usuario verycoololiver. El proceso parte de la variante TableFree de gr0010, en la que se elimina la tabla n-gram de enrutamiento lexico (PLE) de 41 GB, y aplica poda de expertos enrutados mediante la tecnica Layerwise Cerebras REAP (arXiv:2510.13999). El resultado reduce los expertos de 256 a 128 en las 40 capas MoE, dejando aproximadamente 20,2 mil millones de parametros totales con 3 mil millones activos.

El objetivo es hacer viable la inferencia cuantizada a 4 bits reales en tarjetas graficas de 12 GB de VRAM y equipos Apple Silicon de 16 GB de RAM. Sin la poda, el modelo TableFree en Q4_K_XL pesa 20,56 GiB; tras la poda, la variante Q4_K_M ocupa 11,10 GiB y la IQ4_XS 9,88 GiB, ambas en un unico archivo GGUF sin sidecar adicional. El repo incluye capturas de evaluacion con HumanEval pass@1 del 70% y 85% (segun cuantizacion) y GSM8K del 90%, y soporta vision mediante mmproj y decodificacion especulativa con MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4 MoE) con poda REAP de expertos enrutados; variante TableFree sin tabla PLE |
| Parametros totales | 19.355.674.496 (~20,2 B segun el autor) |
| Parametros activos | ~3 B |
| Longitud de contexto | Verificada en los benchmarks hasta 32K (`-c 32768`); no se especifica el maximo nominal |
| Tipos de cuantizacion | IQ4_XS (9,88 GiB), Q4_K_M (11,10 GiB), Q5_K_M (12,91 GiB); calibradas con imatrix desde Q8_0 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico archivo, sin sidecar; compatible con llama.cpp, Ollama y LM Studio) |
| Modelo base | Qwen/Qwen4-35B-A3B y gr0010/Qwen4-35B-A3B-TableFree (relacion: quantized) |
| Pipeline | image-text-to-text (soporte de vision mediante mmproj) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B con 40 capas MoE, de las que se han eliminado 128 de los 256 expertos enrutados por capa mediante Layerwise Cerebras REAP con ponderacion `weighted_ean_sum`. Ademas, parte de la variante TableFree, que ya habia prescindido de la tabla PLE n-gram de capa 2 de 41 GB. Segun la model card, sobre un conjunto de calibracion de 128 muestras (65.536 tokens) de codigo, matematicas/razonamiento y dominio general, los 128 expertos conservados retienen el 89,0% de la masa de activacion ponderada por router y el 82,6% de los enrutamientos, sin expertos de pico raro (minimo de enrutamientos: 278).

Las cuantizaciones GGUF se generaron desde Q8_0 con imatrix usando llama.cpp commit `10c75011184e`. Se conservan intactos el modulo de vision (mmproj) y el soporte de MTP (multi-token prediction). No se detalla en la informacion disponible el numero de tokens de entrenamiento original del modelo base ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y matematicas: evaluado en GSM8K con resultados registrados.
- Generacion de codigo: evaluado con ejecucion de HumanEval (`pass@1`).
- Entrada de imagen y texto (pipeline image-text-to-text, con mmproj para vision).
- Modo de razonamiento con etiquetas think controlable por `reasoning_effort` (evaluado en nivel `low`).
- Decodificacion especulativa mediante MTP.
- Compatible con endpoints y con pila de adaptadores LoRA en tiempo de ejecucion (`--lora`), segun las pruebas del autor.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 12 GB: la variante Q4_K_M (11,10 GiB) cabe completamente en VRAM con `-ngl 99`, permitiendo ejecutar un MoE de 20B con solo 3B activos de forma local para autocompletado, explicacion y refactorizacion.
- Automatizacion de pruebas y CI en equipos modestos: los resultados del autor muestran HumanEval pass@1 del 70% (Q4_K_M) y 85% (IQ4_XS), suficiente para generar parches de codigo y ejecutarlos en un runner con GPU consumer.
- Razonamiento matematico en local: con 90% de acierto en GSM8K (18/20 exactas), puede usarse en herramientas de resolucion de problemas paso a paso sin enviar datos a terceros.
- Analisis de imagenes combinado con texto: el soporte mmproj permite tareas de descripcion o interpretacion de capturas en aplicaciones de escritorio, con latencias verificadas en T4.
- Despliegue en Mac de 16 GB: la IQ4_XS (9,88 GiB) deja margen amplio para contexto largo y KV cache, adecuada para asistentes personales en Apple Silicon.
- Investigacion sobre destilacion de MoE: la diferencia entre el baseline 256E TableFree y la variante 128E REAP (con datos de PPL, HumanEval y GSM8K) ofrece un caso de estudio reproducible sobre el compromiso entre compresion y calidad.
- Agentes locales con LoRA: el autor verifica la carga conjunta de un LoRA de agente con el Q4_K_M en una sola T4, habilitando pipelines de agente con llamadas a herramientas en hardware limitado.

## Benchmarks y rendimiento

Evaluacion del autor con `temperature=0`, `reasoning_effort=low`, `max_tokens=1536`, llama.cpp y subconjuntos identicos:

| Metrica | TableFree 256E Q4_K_XL (20,56 GiB) | REAP 128E Q4_K_M (11,10 GiB) | REAP 128E IQ4_XS (9,88 GiB) |
|---|---:|---:|---:|
| Tamano GGUF | 20,56 GiB | 11,10 GiB (-46%) | 9,88 GiB (-52%) |
| GSM8K exact-match (20 problemas) | 95,0% (19/20) | 90,0% (18/20) | 90,0% (18/20) |
| HumanEval ejecucion pass@1 (20 problemas) | 65,0% (13/20) | 70,0% (14/20) | 85,0% (17/20) |
| Tasa de cierre de etiquetas think / stop | 100% / 95-100% | 100% / 85-90% | 100% / 95-100% |
| WikiText-2 Perplejidad (10 fragmentos) | 7,7198 | 13,7872 | 14,0595 |
| Decodificacion CPU (vCPU Xeon, 4 hilos) | 4,4 tok/s | 4,9 tok/s | 4,2 tok/s |

Rendimiento en una unica NVIDIA Tesla T4 (16 GB VRAM, 320 GB/s, llama.cpp b13467 CUDA 12.8, `-ngl 99 -fa 1`, 100% en GPU):

| Cuantizacion | Tamano | Prefill pp512 | Prefill pp2048 | Decode tg128 | Contexto verificado |
|---|---:|---:|---:|---:|---|
| IQ4_XS | 9,88 GiB | 1.121,1 ± 159,0 tok/s | 1.178,3 ± 3,5 tok/s | 55,07 ± 0,77 tok/s | 8K y 32K |
| Q4_K_M | 11,10 GiB | 1.141,6 ± 0,8 tok/s | 1.114,5 ± 4,5 tok/s | 55,16 ± 0,59 tok/s | 8K y 32K, con `--lora` |
| Q5_K_M | 12,91 GiB | 1.112,8 ± 2,0 tok/s | No publicado | 52,00 ± 0,41 tok/s | 8K |

Nota del autor: la caida de perplejidad en WikiText-2 (7,72 a 13,79) se atribuye a la poda del 50% de expertos sobre una variante TableFree que ya habia eliminado la tabla lexica n-gram, en linea con lo documentado en el articulo de REAP.

## Requisitos de hardware

- VRAM estimada: 9,88 GiB (IQ4_XS) y 11,10 GiB (Q4_K_M) para los pesos; con KV cache, encajan en GPU de 12 GB para contexto de hasta 32K segun la verificacion del autor.
- GPU recomendadas: NVIDIA Tesla T4 de 16 GB (medida por el autor), cualquier GPU consumer de 12 GB o mas; la variante Q5_K_M (12,91 GiB) requiere GPU de 16 GB.
- Equipos Apple Silicon: 16 GB de RAM unificada con IQ4_XS o Q4_K_M (recomendacion del autor).
- Opciones de despliegue: llama.cpp (con `-ngl 99 -fa 1`), Ollama, LM Studio; el repo declara compatibilidad con endpoints.
- Latencia y throughput medidos en T4: decodificacion de 55 tok/s y prefill superior a 1.100 tok/s; en CPU Xeon de 4 vCPU, 4,2-4,9 tok/s.
- El modelo no requiere sidecar y funciona en un unico archivo; soporta carga adicional de LoRA.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Tamano en disco | GSM8K (autor) | HumanEval pass@1 (autor) | Licencia |
|---|---:|---|---:|---:|---:|---|
| Este modelo (REAP 128E, Q4_K_M) | ~20,2 B (3 B activos) | GGUF, un archivo | 11,10 GiB | 90,0% | 70,0% | Apache 2.0 |
| gr0010/Qwen4-35B-A3B-TableFree (256E Q4_K_XL) | 35 B originales sin tabla PLE | GGUF | 20,56 GiB | 95,0% | 65,0% | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (stock Q4_K_M, segun el autor) | 35 B (3 B activos) | GGUF + Engram/PLE (10-38 GB sidecar) | ~33 GB + sidecar | No disponible | No disponible | Apache 2.0 |

La poda reduce el tamano un 46-52% frente al TableFree sin podar, con una perdida de 5 puntos porcentuales en GSM8K (según el subconjunto de 20 problemas) y mejora observada en HumanEval en el mismo subconjunto. Solo se dispone de datos de un unico modelo base comparado; no hay benchmarks publicados de modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- Alucinaciones: la poda de expertos y la eliminacion de la tabla PLE degradan la perplejidad en dominio general (7,72 a 13,79 en WikiText-2), por lo que aumenta el riesgo de contenido impreciso en conocimiento de cola larga.
- Evaluacion con muestras pequenas (20 problemas por benchmark), de modo que las cifras tienen alta varianza; son datos del autor, no de laboratorio independiente.
- La tasa de parada en modo razonamiento bajo Q4_K_M baja al 85-90% frente al 95-100% del baseline IPC.
- Idiomas limitados a ingles y chino; no se garantiza buen rendimiento en castellano.
- Licencia Apache 2.0 permisiva para uso comercial, pero los pesos base dependen de Qwen/Qwen4-35B-A3B y de la variante TableFree, conviene verificar sus terminos.
- Los cuantizados Q4_K_M y IQ4_XS son, segun la model card, compromisos entre precision y memoria; para tareas que exijan maxima fidelidad conviene valorar el modelo sin podar.
- El rendimiento en GPU de 12 GB exactos depende del driver y del build de llama.cpp; la prueba documentada fue en una T4 de 16 GB.
- La cuantizacion IQ4_XS muestra perplejidad ligeramente peor que Q4_K_M (14,06 frente a 13,79) aunque humanEval sea superior en la muestra del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF
- Modelo base TableFree: https://huggingface.co/gr0010/Qwen4-35B-A3B-TableFree
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Articulo REAP (Cerebras): https://arxiv.org/abs/2510.13999
- Guia y comandos del autor: https://obstudio.org/models/qwen4-reap-20b-12gb/
- Todos los modelos del autor: https://obstudio.org/models/
- LoRA de agente compatible: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-Agent-LoRA-GGUF
- Resultados de benchmark en GPU: https://huggingface.co/verycoololiver/Qwen4-35B-A3B-REAP-20B-12GB-GGUF/blob/main/gpu_bench_results.json
