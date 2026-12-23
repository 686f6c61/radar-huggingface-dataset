# Xylolabs/gemma-4-26B-A4B-GGUF

## Resumen

Xylolabs/gemma-4-26B-A4B-GGUF es una coleccion de cuantizaciones GGUF del modelo google/gemma-4-26B-A4B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un modelo multimodal de tipo image-text-to-text de Google con 25.233.142.046 parametros (aproximadamente 26B), del que se derivan versiones comprimidas en precisiones que van desde Q2_K (10,582 GB) hasta Q8_0 (26,765 GB), ademas de ficheros mmproj para la torre de vision.

La relevancia de esta publicacion es practica: permite ejecutar un modelo de 26B en GPU de consumo de 24 GB o en Macs con Apple Silicon manteniendo hasta 64K de contexto con la cuantizacion Q4_K_M (16,783 GB). El autor documenta la fidelidad de cada cuantizacion frente a la referencia BF16 mediante divergencia KL y acuerdo top-1, lo que facilita elegir el compromiso entre tamano y calidad. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Gemma 4; arquitectura con mezcla de expertos segun el sufijo A4B del nombre, no confirmada en la informacion proporcionada) |
| Parametros totales | 25.233.142.046 (aproximadamente 26B) |
| Parametros activos | No disponible (el sufijo A4B sugiere del orden de 4B activos, no confirmado) |
| Longitud de contexto | Hasta 64K segun la model card (con Q4_K_M en 24 GB o mas) |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y BF16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); ficheros mmproj para vision |

## Arquitectura y entrenamiento

La informacion disponible corresponde a la cuantizacion, no al entrenamiento del modelo base. El modelo original es google/gemma-4-26B-A4B, un modelo multimodal image-text-to-text de Google con 25.233.142.046 parametros. El sufijo A4B del nombre sugiere una arquitectura de mezcla de expertos con aproximadamente 4B de parametros activos, pero la informacion proporcionada no detalla la arquitectura, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

El trabajo de Xylolabs consiste en generar cuantizaciones GGUF con imatrix (el tag imatrix aparece en el repositorio) y medir su fidelidad frente a la referencia BF16 con `-ngl 99`. Las mediciones se realizan sobre WikiText-2 (80x512), chat plano (40x512) y texto reservado (40x512). El changelog indica que el 2026-12-03 se reemplazo Q4_K_M, reduciendo la KL en WikiText-2 de 0,0501 a 0,0074. Se requiere llama.cpp b8730 o superior.

## Capacidades

- Generacion de texto y conversacion multi-turno con el modelo base Gemma 4.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante los ficheros mmproj (`mmproj-gemma-4-26B-A4B-Q8_0.gguf` o `mmproj-gemma-4-26B-A4B-BF16.gguf`) y `llama-mtmd-cli`.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU.
- Contexto de hasta 64K tokens en configuraciones de 24 GB o mas.
- Soporte de tool calling, agentes, razonamiento o modo thinking: no disponible en la informacion proporcionada.
- Idiomas: ingles y coreano segun los metadatos del repositorio.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: con Q4_K_M (16,783 GB) y el mmproj Q8_0 se puede ejecutar en una GPU de 24 GB o en un Mac con Apple Silicon, procesando imagenes y texto con hasta 64K de contexto sin depender de la nube.
- Analisis de documentos con imagenes en entorno aislado: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o formularios escaneados en equipos sin conexion, usando llama.cpp en CPU o Metal.
- Prototipado de aplicaciones de vision y lenguaje: los distintos niveles de cuantizacion (de Q2_K a Q8_0) permiten ajustar el modelo a la memoria disponible en fases de desarrollo y pruebas.
- Despliegue en portatiles con GPU de consumo: las variantes IQ4_XS (13,915 GB) o Q4_K_S (15,433 GB) caben en GPUs de 16 GB, con un acuerdo top-1 frente a BF16 del 92,42% y 93,80% respectivamente.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md con KL y top-1 por fichero, util para decidir que cuantizacion usar en produccion segun presupuesto de memoria y tolerancia a perdida de calidad.
- Servicio de inferencia local con llama.cpp: la integracion con `llama-completion` y `llama-mtmd-cli` permite montar un endpoint interno para tareas de generacion y vision en ingles y coreano.

## Benchmarks y rendimiento

Fidelidad de cada cuantizacion frente a la referencia BF16 (medida por el autor sobre WikiText-2 80x512, chat plano 40x512 y texto reservado 40x512):

| Cuantizacion | Tamano | KL media | Top-1 |
|---|---:|---:|---:|
| Q2_K | 10,582 GB | 0,468140 | 75,36% |
| IQ3_S | 12,221 GB | 0,129965 | 86,74% |
| IQ3_M | 12,392 GB | 0,107997 | 87,79% |
| Q3_K_M | 13,255 GB | 0,094654 | 88,64% |
| IQ4_XS | 13,915 GB | 0,037479 | 92,42% |
| IQ4_NL | 14,439 GB | 0,036390 | 92,56% |
| Q4_K_S | 15,433 GB | 0,027244 | 93,80% |
| Q4_K_M | 16,783 GB | 0,006907 | 96,99% |
| Q5_K_M | 19,038 GB | 0,009131 | 96,14% |
| Q6_K | 22,543 GB | 0,004758 | 97,34% |
| Q8_0 | 26,765 GB | 0,002474 | 98,16% |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para las cuantizaciones.

## Requisitos de hardware

- VRAM estimada: entre 10,582 GB (Q2_K) y 26,765 GB (Q8_0) solo para los pesos; hay que anadir el mmproj (Q8_0 o BF16) para vision y la memoria de contexto.
- GPU recomendadas: la model card indica que Q4_K_M (16,783 GB) cabe en GPUs de 24 GB o mas y en Apple Silicon Macs con hasta 64K de contexto. No se especifican modelos concretos (A100, H100, RTX 4090).
- GPU de consumo: Q4_K_M e inferiores caben en GPUs de 24 GB; IQ4_XS y Q4_K_S caben en GPUs de 16 GB; Q2_K e IQ3_S en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp b8730 o superior, con soporte CUDA, Metal y CPU; `llama-completion` para texto y `llama-mtmd-cli` con `--mmproj` para multimodal.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-GGUF | 25,23B (26B) | Hasta 64K | Apache 2.0 | GGUF | Cuantizaciones de Gemma 4 26B A4B con metricas KL/top-1 |
| google/gemma-4-26B-A4B | 25,23B (26B) | No disponible | No disponible | No disponible | Modelo base original de Google, multimodal |
| Otras alternativas de 26B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Las cuantizaciones de baja precision (Q2_K, IQ3_S) pierden calidad de forma notable: Q2_K presenta una KL media de 0,468140 y un top-1 del 75,36% frente a BF16.
- El modelo base es multimodal, pero la informacion proporcionada no detalla el comportamiento de la torre de vision en cada cuantizacion; el mmproj se ofrece en Q8_0 y BF16.
- Idiomas soportados limitados a ingles y coreano segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos del modelo base: no disponible en la informacion proporcionada.
- La licencia Apache 2.0 se aplica a esta cuantizacion; deben revisarse las condiciones del modelo base google/gemma-4-26B-A4B antes de uso comercial.
- Requiere llama.cpp b8730 o superior; versiones anteriores pueden no cargar los ficheros correctamente.
- El repositorio ocupa 179,4 GB en total por incluir todas las cuantizaciones; conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico de Gemma 4: https://arxiv.org/abs/2607.02770
- Guia de ejecucion de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
