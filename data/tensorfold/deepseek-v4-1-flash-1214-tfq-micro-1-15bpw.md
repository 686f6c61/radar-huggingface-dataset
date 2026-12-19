# TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw es un checkpoint cuantizado del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por TensorFold el 16 de diciembre de 2026. Se trata de una cuantizacion extrema de un modelo MoE (mixture of experts) con un ratio de 1,1497 bits por peso (bpw) en las capas MoE, disenada especificamente para ejecutarse en equipos con 128 GB de memoria unificada (portatiles Apple Silicon, DGX Spark, Surface Ultra RTX Spark N1X). El repo ocupa 379,3 GB, de los cuales 73,46 GiB corresponden a los pesos MoE cuantizados, y requiere entre 85,9 y 90,6 GiB de memoria residente en GPU segun se use densa MXFP4 o FP8 sin tocar.

La relevancia de esta ficha radica en que demuestra hasta donde se puede comprimir un modelo de razonamiento multimodal con soporte de tool calling sin destruir su utilidad en agentes. La version v2 (Agent-MCKP) recalibra 46.080 tensores sobre 196.608 tokens, incluyendo 48 trazas de agentes con etiquetas think y llamadas a herramientas, reduciendo los expertos infrautilizados en tool calling del 44,3 % al 5,2 % y verificando 0/12 bucles en harnesses de agentes con 10 herramientas. Es un caso atipico: cuantizacion agresiva con calibracion especifica para agentes, no una simple reduccion de precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, derivada de DeepSeek-V4.1-Flash-1214; cuantizacion TFQ v6 / TFP6 zero-LUT con A8 (int8 firmado nativo + FLAG_A8_HADAMARD) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse del tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | TFQ Micro 1.15 bpw (1,1497 bpw en MoE, 1,1609 bpw de fichero); variantes A8 y A16; densa MXFP4 lossless o densa FP8 sin tocar; formato TFP6 v6 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, 40 shards con verificacion XXH64; shards Engram (model-00047/48) en streaming desde NVMe |
| Memoria residente en GPU | 85,9 GiB (densa MXFP4) a 90,6 GiB (densa FP8) |
| Pipeline | image-text-to-text (multimodal entrada imagen + texto) |
| Libreria | tensorfold |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint base DeepSeek-V4.1-Flash-1214, que emplea arquitectura MoE. La cuantizacion TFQ v6 (TFP6) usa una representacion zero-LUT con ALU pura y enteros int8 firmados nativos, mas una transformada Hadamard (FLAG_A8_HADAMARD) para reducir el error de cuantizacion. La calibracion v2 Agent-MCKP se realizo sobre 196.608 tokens, de los cuales 48 son trazas multi-turno de agentes con etiquetas think y llamadas a herramientas, lo que permite ajustar los expertos responsables de tool calling. Los shards Engram (model-00047 y model-00048) se transmiten directamente desde NVMe sin ocupar memoria de GPU.

Los datos de entrenamiento originales del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion si documenta metricas de fidelidad: evaluacion KL en FP64 sobre 49.104 tokens y vocabulario de 129.280 entradas, con KL global de 0,3597 (A8, densa FP8), 0,3596 (A16) y 0,3768 (Metal Q4a, densa MXFP4). El modelo soporta decodificacion especulativa nativa DSpark.

## Capacidades

- Generacion de texto conversacional y multimodal imagen-texto (pipeline image-text-to-text).
- Razonamiento con modo de pensamiento (etiquetas think segun la model card).
- Tool calling y function calling estructurado: 12/12 llamadas estructuradas limpias en harnesses de 10 herramientas, 0/12 fugas de XML/DSML crudo.
- Ejecucion de agentes multi-paso: 0/12 disparos de loop-guard en 12 semillas de prueba.
- Razonamiento matematico y generacion de codigo, con metricas de fidelidad KL especificas por dominio (Code KL 0,1250; Math KL 0,1304 en A8).
- Capacidades multilingues: no disponible.
- Decodificacion especulativa nativa DSpark para acelerar la generacion.

## Casos de uso

- Agentes autonomos con multiples herramientas: el modelo esta calibrado especificamente para trazas de tool calling (48 trazas en la calibracion v2) y verifica 0/12 bucles en harnesses de 10 herramientas, lo que lo hace adecuado para pipelines donde el agente debe encadenar llamadas sin entrar en bucles infinitos.
- Asistente multimodal en portatil de 128 GB: al requerir 85,9-90,6 GiB residentes, cabe en Apple Silicon de 128 GB o DGX Spark, permitiendo ejecutar un modelo de razonamiento con vision en local sin servidor externo.
- Generacion de codigo asistida con razonamiento: el dominio Code alcanza Top-1 del 92,20 % y KL de 0,1250 en la evaluacion de fidelidad, adecuado para autocompletado y refactorizacion en entornos con restricciones de memoria.
- Razonamiento matematico en produccion: Math Top-1 del 93,51 % y KL de 0,1304, util para tutoria o resolucion de problemas paso a paso con etiquetas think.
- Prototipado de agentes en estaciones de trabajo sin GPU de datacenter: la combinacion de streaming de shards Engram desde NVMe y 40 shards verificados XXH64 permite desplegar en hardware consumer de gama alta.
- Evaluacion comparativa de cuantizacion: las metricas KL, PPL y Top-1 publicadas frente a TFQ Pro 4.00 bpw y TFQ Ultra 4.60 bpw permiten medir el coste de comprimir a 1,15 bpw en tareas de agentes y codigo.

## Benchmarks y rendimiento

Evaluacion KL en FP64 sobre 49.104 tokens y vocabulario de 129.280 entradas (referencia PPL 2,8082):

| Variante | GPU residente | MoE bpw | KL global | Code KL / Top-1 | Math KL / Top-1 | Top-1 | Top-5 | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| TFQ Micro 1.15bpw v2 (A8, FP8 densa) | 90,6 GiB | 1,1497 | 0,3597 | 0,1250 / 92,20 % | 0,1304 / 93,51 % | 84,21 % | 96,91 % | 3,4618 (+23,27 %) |
| TFQ Micro 1.15bpw v2 (A16, FP8 densa) | 90,6 GiB | 1,1497 | 0,3596 | 0,1242 / 92,22 % | 0,1307 / 93,58 % | 84,21 % | 96,91 % | 3,4603 (+23,22 %) |
| TFQ Micro 1.15bpw v2 (Metal Q4a, MXFP4 densa) | 85,9 GiB | 1,1497 | 0,3768 | 0,1249 / 92,00 % | 0,1491 / 92,74 % | 83,57 % | 96,65 % | 3,5133 (+25,11 %) |
| TFQ Pro 4.00bpw (A8) | 271,0 GiB | 4,0000 | 0,0264 | 0,0156 / 97,69 % | 0,0168 / 98,18 % | 95,93 % | 99,89 % | 2,8184 (+0,36 %) |
| TFQ Ultra 4.60bpw (A8) | 308,9 GiB | 4,6000 | 0,0228 | no disponible | no disponible | 96,34 % | 99,83 % | 2,8386 (+1,08 %) |

Rendimiento de agentes verificados (Surface Ultra RTX Spark, harnesses de 12,9K tokens con 10 herramientas y 12,7K multi-tool): 12/12 llamadas estructuradas limpias, 0/12 disparos de loop-guard, 0/12 fugas de XML/DSML, 28,7-42,4 tok/s de decodificacion, TTFT en cache de 0,23-0,29 s. SNR de capa MoE verificado en 40/40 capas.

## Requisitos de hardware

- VRAM estimada: 85,9 GiB con densa MXFP4 (variante Metal Q4a) o 90,6 GiB con densa FP8 sin tocar. Los shards Engram (model-00047/48) no ocupan RAM de GPU, se leen desde NVMe.
- GPU recomendadas: equipos de 128 GB de memoria unificada, como Apple Silicon 128 GB, NVIDIA DGX Spark 128 GB o Surface Ultra RTX Spark N1X 128 GB. No cabe en GPUs consumer de 24 GB (RTX 4090) ni en A100 de 80 GB sin tecnicas adicionales de offload.
- Cabe en GPU consumer: no en RTX 4090 ni en GPUs de 24-48 GB; si en plataformas unificadas de 128 GB.
- Opciones de despliegue: libreria tensorfold (inferencia nativa TFQ); la model card declara `inference: false` en metadatos de transformers, por lo que no es directamente ejecutable con transformers estandar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 28,7-42,4 tok/s de decodificacion y TTFT en cache de 0,23-0,29 s en Surface Ultra RTX Spark con decodificacion especulativa DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw (este) | no disponible | no disponible | KL 0,3597; Top-1 84,21 %; PPL 3,4618 | MIT | Hugging Face, 379,3 GB, 192 descargas |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | PPL referencia 2,8082 | no disponible | Hugging Face (deepseek-ai) |
| TFQ Pro 4.00bpw (A8) | no disponible | no disponible | KL 0,0264; Top-1 95,93 %; PPL 2,8184 | MIT (misma familia) | 271,0 GiB residentes |
| TFQ Ultra 4.60bpw (A8) | no disponible | no disponible | KL 0,0228; Top-1 96,34 %; PPL 2,8386 | MIT (misma familia) | 308,9 GiB residentes |

La comparativa con modelos de otras familias y tamanos equivalentes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 1,15 bpw degrada la fidelidad: la PPL sube un 23,27 % respecto a la referencia (3,4618 frente a 2,8082) y el Top-1 baja al 84,21 %, frente al 95,93 % de TFQ Pro 4.00bpw. No es equivalente al modelo base en precision.
- Requiere 85,9-90,6 GiB de memoria residente; no es desplegable en GPUs consumer convencionales de 24-48 GB.
- La model card marca `inference: false` y la libreria es tensorfold, no transformers estandar; el ecosistema de despliegue (vLLM, llama.cpp, Ollama) no esta documentado.
- El recuento de parametros no esta verificado y el tamano del repo (379,3 GB) no debe usarse para inferir parametros ni VRAM.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion especificas; el KL de 0,3597 indica divergencia apreciable respecto al modelo de referencia.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: MIT permite uso comercial, pero al ser una cuantizacion de un modelo base hay que verificar que la licencia del base (no disponible en esta ficha) sea compatible.
- Las metricas de agentes (0/12 bucles, 12/12 llamadas limpias) se obtuvieron en harnesses concretos (10 herramientas, ~12,9K tokens) y no garantizan el mismo comportamiento en otros dominios o con mas herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia (MIT): https://huggingface.co/TensorFold/DeepSeek-V4.1-Flash-1214-TFQ-Micro-1.15bpw/blob/main/LICENSE
