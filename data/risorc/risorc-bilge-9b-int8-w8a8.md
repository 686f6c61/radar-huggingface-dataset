# risorc/risorc-Bilge-9B-INT8-W8A8

## Resumen

risorc-Bilge-9B-INT8-W8A8 es una cuantizacion no oficial en INT8 (W8A8) del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por TUBITAK BILGEM. El modelo original es un transformer de 9.031.693.312 parametros orientado a generacion de texto en turco e ingles, y esta version cuantizada reduce el peso en disco de 18,06 GB (BF16) a 10,23 GB mediante pesos y activaciones de 8 bits en formato `compressed-tensors`.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 9B en GPUs con 12 GB o mas de VRAM, manteniendo presumiblemente una degradacion minima respecto a BF16 (la variante FP8 del mismo autor pierde solo 0,03 puntos de media en el harness propio). No obstante, el propio autor advierte de que esta build se publica sin evaluar: la conversion se completo y genero una muestra coherente, pero la ejecucion de benchmarks no termino antes de apagar las GPUs alquiladas.

Es importante senalar que se trata de un modelo base sin plantilla de chat: no responde a instrucciones conversacionales, sino que continua texto. Ademas, vLLM 0.35 rechaza este formato en GPUs RTX 50 (SM120), por lo que en Blackwell debe usarse la variante FP8 del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 4096`) |
| Tipos de cuantizacion | INT8 W8A8 (GPTQ 8-bit, pesos y activaciones de 8 bits, formato compressed-tensors) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y transformers |

## Arquitectura y entrenamiento

El modelo subyacente es BILGEM-AI/Bilge-9B-base, un transformer de 9B parametros de la familia Qwen3 segun los tags del repositorio. Esta version concreta no ha sido entrenada ni afinada: el autor indica explicitamente que solo se realizo conversion de formato y cuantizacion de los pesos originales.

La cuantizacion es INT8 W8A8 en formato `compressed-tensors`, generada con llm-compressor 0.15.0 y compressed-tensors 0.20.1. Se calibró con 256 muestras de 512 tokens. La cabeza de salida (`lm_head`) no esta cuantizada. El proceso produce pesos y activaciones de 8 bits enteros, lo que reduce el tamano en disco a 10,23 GB frente a los 18,06 GB de BF16. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en turco e ingles mediante continuacion de prompt (modelo base, sin plantilla de chat).
- Razonamiento y respuesta a preguntas en formato few-shot: el autor recomienda incluir ejemplos en el prompt para tareas de Q&A.
- Matematicas basicas y problemas aritmeticos (evaluado en GSM8K-TR con protocolo 8-shot).
- Capacidad multilingue limitada a turco e ingles.
- No soporta tool calling ni function calling de forma nativa (modelo base sin ajuste instruct).
- No dispone de modo thinking ni capacidades de vision o audio.
- No es un modelo de agentes ni de razonamiento multi-paso conversacional; requiere prompts de continuacion.

## Casos de uso

- Continuacion de texto en turco para generacion de articulos, resumenes o borradores: al ser un modelo base, se le proporciona un prefijo y completa el texto, aprovechando su dominio del turco.
- Evaluacion comparativa de cuantizaciones: el harness propio del autor permite medir el impacto de INT8 frente a BF16, FP8, NVFP4, AWQ y GPTQ en las mismas tareas turcas.
- Investigacion academica en PLN turco: el modelo puede usarse como referencia base para experimentos de fine-tuning o evaluacion en benchmarks como ARC-TR, HellaSwag-TR, PIQA-TR y GSM8K-TR.
- Preguntas y respuestas con few-shot: incluyendo ejemplos etiquetados en el prompt, el modelo puede responder consultas factuales o de sentido comun en turco.
- Generacion de codigo y numeros con precaucion: el autor advierte de que debe desactivarse la penalizacion por repeticion (`repetition_penalty: 1.0`) para numeros, codigo y formatos few-shot, ya que con 1.1 la puntuacion en GSM8K-TR cae por debajo de 1.
- Despliegue en entornos con VRAM limitada: con 10,23 GB en disco y 12 GB+ de VRAM sugeridos, puede servirse en GPUs de gama media mediante vLLM, aunque no en RTX 50 (SM120) con vLLM 0.35.
- Servicio de inferencia por lotes: el modelo es compatible con text-generation-inference y endpoints compatibles, lo que facilita su integracion en pipelines de generacion masiva de texto en turco.

## Benchmarks y rendimiento

El autor publica una tabla comparativa de variantes cuantizadas del mismo modelo base, evaluadas con un harness propio sobre los conjuntos oficiales de BILGEM-AI en turco. Esta variante INT8-W8A8 aparece como `n/m` (no medida) porque la ejecucion de benchmarks no termino.

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| FP8 | 10,23 | 73,21 | 60,55 | 72,31 | 57,54 | 65,90 (-0,03) | 18,32 | 16,33 |
| NVFP4 | 6,79 | 69,20 | 59,20 | 72,80 | 52,84 | 63,51 (-2,42) | 19,04 | 17,31 |
| NVFP4A16 | 6,79 | 70,39 | 59,91 | 72,63 | 52,46 | 63,85 (-2,08) | 18,72 | 16,83 |
| AWQ-INT4 | 6,45 | 71,16 | 59,59 | 72,91 | 54,21 | 64,47 (-1,46) | 18,57 | 16,67 |
| GPTQ-INT4 | 6,42 | 71,08 | 59,85 | 73,12 | 54,89 | 64,73 (-1,20) | 18,49 | 16,60 |
| INT8-W8A8 (este repo) | 10,23 | n/m | n/m | n/m | n/m | n/m | n/m | n/m |

Velocidad en vLLM sobre una RTX 5090 (256 tokens nuevos por peticion):

| Modelo | 1 stream (tok/s) | 8 streams (tok/s) | 32 streams (tok/s) |
|---|---:|---:|---:|
| BF16 | 85 | 633 | 2368 |
| FP8 | 139 | 1092 | 3941 |
| NVFP4 | 205 | 1590 | 5600 |
| NVFP4A16 | 199 | 1541 | 4569 |
| AWQ-INT4 | 210 | 1624 | 4713 |
| GPTQ-INT4 | 211 | 1634 | 4751 |

No hay datos de velocidad para INT8-W8A8, ya que vLLM 0.35 rechaza el formato en RTX 50. El autor indica que el ruido entre ejecuciones del harness es de aproximadamente ±0,3 puntos.

## Requisitos de hardware

- VRAM estimada: 12 GB o mas (pesos de 10,23 GB mas cache KV; vLLM preasigna lo que se le permita).
- GPU recomendadas: RTX 5090 (probado con driver 610 y CUDA 13), aunque vLLM 0.35 rechaza este formato en SM120; en Blackwell debe usarse la variante FP8.
- GPUs consumer: cabe en GPUs con 12 GB o mas de VRAM de arquitecturas anteriores a RTX 50 (por ejemplo, RTX 3090, RTX 4090, A5000, A6000).
- Opciones de despliegue: vLLM >= 0.35 (`vllm serve risorc/risorc-Bilge-9B-INT8-W8A8 --max-model-len 4096`), transformers >= 5 con compressed-tensors, text-generation-inference.
- Latencia y throughput: no disponibles para esta variante; como referencia, FP8 con el mismo tamano en disco alcanza 139 tok/s en un stream y 3941 tok/s con 32 streams en RTX 5090.
- Endpoint recomendado: `/v1/completions` (modelo base, sin plantilla de chat).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-INT8-W8A8 (este) | 9,03B | no disponible | compressed-tensors INT8 W8A8 / 10,23 GB | bilge-community-1.0 | Hugging Face |
| risorc-Bilge-9B-FP8 | 9,03B | no disponible | FP8 / 10,23 GB | bilge-community-1.0 | Hugging Face |
| risorc-Bilge-9B GPTQ-INT4 | 9,03B | no disponible | GPTQ INT4 / 6,42 GB | bilge-community-1.0 | Hugging Face |
| BILGEM-AI/Bilge-9B-base (BF16) | 9,03B | no disponible | safetensors BF16 / 18,06 GB | bilge-community-1.0 | Hugging Face |

Todas las alternativas comparten el mismo modelo base y difieren en cuantizacion. El FP8 iguala el tamano en disco de INT8 (10,23 GB) y pierde solo 0,03 puntos de media, ademas de ser compatible con RTX 50; las variantes INT4 reducen el peso a unos 6,4 GB a cambio de perder entre 1,2 y 1,5 puntos de media. No se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no responde a instrucciones conversacionales; solo continua texto. Para Q&A requiere few-shot.
- Build publicada sin evaluar: no hay resultados de benchmarks ni de velocidad para esta variante INT8-W8A8; el autor no garantiza su calidad.
- Incompatibilidad con RTX 50 (SM120) en vLLM 0.35: el formato INT8 no esta soportado en esa arquitectura; usar FP8 en Blackwell.
- Penalizacion por repeticion: vLLM aplica por defecto `repetition_penalty: 1.1` desde `generation_config.json`, lo que degrada tareas de numeros, codigo y few-shot (en GSM8K-TR la puntuacion cae por debajo de 1). Pasar `repetition_penalty: 1.0` en esos casos.
- Idiomas limitados a turco e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion propio de un modelo base sin ajuste instruct ni RLHF documentado.
- Licencia bilge-community-1.0: Apache-2.0 con terminos adicionales; revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de uso comercial. El autor aclara que esta cuantizacion es no oficial y no esta respaldada por TUBITAK ni TUBITAK BILGEM.
- Al ser una conversion no oficial, no hay soporte del desarrollador original y los archivos difieren del modelo publicado por BILGEM.
- No soporta tool calling, agentes ni razonamiento multi-paso conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-INT8-W8A8
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Variante FP8 recomendada para RTX 50: https://huggingface.co/risorc/risorc-Bilge-9B-FP8
- Sitio del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- Dataset ARC-Challenge-TR: https://huggingface.co/datasets/BILGEM-AI/ARC-Challenge-TR
- Dataset Hellaswag-TR: https://huggingface.co/datasets/BILGEM-AI/Hellaswag-TR
- Dataset PIQA-TR: https://huggingface.co/datasets/BILGEM-AI/PIQA-TR
- Dataset GSM8K-TR: https://huggingface.co/datasets/BILGEM-AI/GSM8K-TR
