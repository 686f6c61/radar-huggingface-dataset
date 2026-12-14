# risorc/risorc-Bilge-9B-bnb-4bit

## Resumen

risorc-Bilge-9B-bnb-4bit es una cuantización no oficial en 4 bits del modelo base Bilge-9B-base, desarrollado por TÜBİTAK BİLGEM (el centro de investigación en informática y matemáticas aplicadas del consejo científico y tecnológico de Turquía). La cuantización la publica el usuario independiente risorc mediante bitsandbytes, con formato NF4 de 4 bits y doble cuantización, manteniendo el cálculo en bf16 y sin cuantizar la cabeza de salida. No se ha realizado ningún entrenamiento ni ajuste fino sobre los pesos: el proceso se limita a la conversión de formato y la cuantización.

El modelo es un transformer de tipo causal para generación de texto, orientado específicamente al turco (con soporte secundario de inglés) y distribuido como modelo base, sin plantilla de chat ni ajuste por instrucciones. Esto implica que no mantiene conversaciones de forma nativa: su función es continuar texto, por lo que para tareas de pregunta-respuesta requiere ejemplos few-shot en el propio prompt. Su relevancia actual radica en que reduce el peso en disco de 18,06 GB (BF16) a 6,42 GB, lo que permite ejecutarlo en GPUs de consumo con una pérdida media de solo 1,45 puntos en el conjunto de benchmarks turcos del autor.

La ficha se centra en la variante cuantizada, pero conserva los datos de referencia del modelo original BF16 para contextualizar el impacto de la cuantización. La licencia es la TÜBİTAK Bilge Community License (bilge-community-1.0), basada en Apache-2.0 con términos adicionales de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3, segun tags del repo); detalles internos no disponibles |
| Parametros totales | 9B (segun denominacion del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NF4 4-bit con doble cuantizacion (bitsandbytes), computo en bf16, cabeza de salida sin cuantizar; variantes bnb-8bit y bnb-dyn-4bit publicadas por el mismo autor |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (TÜBİTAK Bilge Community License, Apache-2.0 con terminos adicionales) |
| Formato de pesos | safetensors (cuantizacion bitsandbytes), libreria transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Bilge-9B-base mas alla de su naturaleza de transformer causal para generacion de texto y su adscripcion a la familia Qwen3 segun los tags del repositorio. No se especifican el numero de capas, dimensiones ocultas, mecanismo de atencion ni innovaciones tecnicas concretas. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; el modelo se distribuye como base, sin ajuste por instrucciones.

Lo que si esta documentado es el proceso de cuantizacion: conversion a NF4 de 4 bits con doble cuantizacion mediante bitsandbytes, manteniendo el computo en bf16 y dejando la cabeza de salida (output head) sin cuantizar. El autor declara explicitamente que no se realizo entrenamiento ni fine-tuning, solo conversion de formato y cuantizacion. El tokenizador es el original: las secuencias comienzan con el token BOS `<|im_start|>` (id 0) y terminan con `<|im_end|>` (id 1).

## Capacidades

- Generacion de texto por continuacion: el modelo es base, sin plantilla de chat, por lo que completa texto a partir de un prompt dado.
- Razonamiento y conocimiento en turco: entrenado y evaluado principalmente en tareas turcas (ARC-TR, HellaSwag-TR, PIQA-TR, GSM8K-TR).
- Razonamiento matematico basico: resuelve problemas de GSM8K-TR con exactitud del 53,37 % en esta cuantizacion (8-shot, greedy).
- Comprension lectora y sentido comun: rendimiento medido en ARC-Challenge-TR, HellaSwag-TR y PIQA-TR.
- Capacidad multilingue limitada: turco como idioma principal e ingles como secundario (perplejidad en wikitext-2 de 16,67).
- Pregunta-respuesta mediante few-shot: al no tener plantilla de chat, requiere ejemplos en el prompt para tareas de QA.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Generacion de texto en turco: continuacion de articulos, resumenes o borradores periodisticos aprovechando su entrenamiento centrado en turco y su perplejidad de 18,71 en Wikipedia turca.
- Pregunta-respuesta con few-shot: construccion de sistemas de QA en turco incluyendo varios ejemplos resueltos en el prompt, ya que el modelo base no sigue instrucciones de forma nativa.
- Prototipado en GPUs de consumo: la version de 6,42 GB permite experimentar con un modelo de 9B en tarjetas con 8-10 GB de VRAM, algo inviable con los 18,06 GB del BF16.
- Evaluacion comparativa de cuantizaciones: util como referencia para medir la degradacion de NF4 frente a BF16, 8 bits o 4 bits dinamico sobre los mismos conjuntos turcos.
- Investigacion en PLN turca: experimentos academicos sobre comprension lectora, sentido comun y matematicas elementales en turco con un modelo de licencia abierta.
- Generacion asistida en entornos con memoria limitada: despliegue en servidores modestos o estaciones de trabajo con una sola GPU donde el BF16 no cabe.
- Filtrado y clasificacion de texto mediante puntuacion de verosimilitud: el modelo permite calcular log-probabilidades de continuaciones, util para ranking o evaluacion de candidatos.

## Benchmarks y rendimiento

Resultados del arnes propio del autor sobre los conjuntos oficiales turcos de BILGEM-AI (prompts no publicados por BILGEM; comparables solo entre variantes del mismo arnes, ruido aproximado de ±0,3 puntos):

| Variante | Tamano (GB) | ARC-TR | HellaSwag-TR | PIQA-TR | GSM8K-TR | Media | PPL tr | PPL en |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (original) | 18,06 | 73,38 | 60,49 | 72,31 | 57,54 | 65,93 | 18,27 | 16,29 |
| bnb-4bit (este repo) | 6,42 | 71,67 | 59,85 | 73,01 | 53,37 | 64,48 (-1,45) | 18,71 | 16,67 |
| bnb-8bit | 10,23 | 72,44 | 60,36 | 72,74 | no medido | no medido | 18,33 | 16,36 |
| bnb-dyn-4bit | 7,31 | 72,61 | 60,04 | 73,29 | 55,34 | 65,32 (-0,61) | 18,52 | 16,56 |

Notas: el autor advierte que estos numeros no coinciden con los de la model card original (54,35 / 58,40 / 72,91 / 51,48) porque los prompts exactos de BILGEM no estan publicados; solo PIQA-TR se reproduce con cercania. Protocolos: ARC-TR con 1.172 preguntas y verosimilitud por etiqueta; HellaSwag-TR con 1.554 items; PIQA-TR con 1.838 items y verosimilitud normalizada por longitud; GSM8K-TR con 1.319 problemas, 8-shot y coincidencia exacta del numero final; perplejidad sobre 64 ventanas de 512 tokens.

## Requisitos de hardware

- VRAM estimada: en torno a 6,4 GB para los pesos mas 1-2 GB adicionales segun el autor (aproximadamente 7,5-8,5 GB en total).
- GPU obligatoria: bitsandbytes requiere una GPU NVIDIA.
- GPU recomendadas: RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070, RTX 4080, RTX 4090; en el ambito profesional, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo con al menos 8 GB de VRAM; no cabe en GPUs de 6 GB ni en CPU sin una ruta de despliegue alternativa.
- Opciones de despliegue: transformers con bitsandbytes (ruta documentada); otras rutas como vLLM, llama.cpp o TGI no estan documentadas para estos pesos cuantizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| risorc-Bilge-9B-bnb-4bit | 9B (sin verificar) | no disponible | Media 64,48 en arnes turco propio | bilge-community-1.0 | Hugging Face (6,42 GB) |
| Bilge-9B-base BF16 (original) | 9B | no disponible | Media 65,93 en el mismo arnes | bilge-community-1.0 | Hugging Face (18,06 GB) |
| bnb-dyn-4bit (misma familia) | 9B | no disponible | Media 65,32 (-0,61 frente a BF16) | bilge-community-1.0 | Hugging Face (7,31 GB) |
| bnb-8bit (misma familia) | 9B | no disponible | ARC-TR 72,44; HellaSwag-TR 60,36; PIQA-TR 72,74 | bilge-community-1.0 | Hugging Face (10,23 GB) |

No se dispone de datos que permitan comparar con modelos de otros desarrolladores en el mismo arnes; la comparativa se limita a las variantes de cuantizacion de la propia familia Bilge-9B.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no sigue instrucciones de forma nativa ni mantiene conversaciones; para QA hay que usar few-shot.
- Cuantizacion no oficial: no esta creada, probada, respaldada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Perdida de calidad medible: -1,45 puntos de media frente a BF16, con la mayor caida en GSM8K-TR (57,54 a 53,37); la variante dyn-4bit conserva mejor el rendimiento (-0,61).
- Sensibilidad a la penalizacion por repeticion: con repetition_penalty 1.1 la puntuacion de GSM8K-TR cae por debajo de 1; para numeros y codigo debe usarse sin penalizacion.
- Cobertura linguistica limitada: turco e ingles; el rendimiento en castellano no esta evaluado ni documentado.
- Riesgo de alucinacion: inherente a un modelo base de 9B sin alineamiento por RLHF documentado; no se han publicado evaluaciones de sesgo.
- Licencia con terminos adicionales: bilge-community-1.0 anade condiciones de uso aceptable a Apache-2.0; es necesario revisar LICENSE, NOTICE y TRADEMARK.md antes de un uso comercial, y la marca "Tübitak Bilge" es de TÜBİTAK BİLGEM.
- Dependencia de hardware NVIDIA: bitsandbytes no funciona en CPU ni en GPUs de otros fabricantes con esta configuracion.
- Datos no disponibles: longitud de contexto, composicion del dataset de entrenamiento y detalles arquitectonicos internos.
- Los benchmarks proceden de un arnes propio no replicable con los prompts originales de BILGEM; no deben compararse con otros leaderboards.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-bnb-4bit
- Modelo base original: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Coleccion de cuantizaciones del autor: https://huggingface.co/risorc
- Datos y scripts de benchmarks: https://huggingface.co/datasets/risorc/risorc-Bilge-9B-quantization-benchmarks
- Web del cuantizador: https://risorc.com
- Licencia Bilge: https://bilge.gov.tr/license
- Conjuntos de evaluacion turcos: https://huggingface.co/BILGEM-AI/ARC-Challenge-TR, https://huggingface.co/BILGEM-AI/Hellaswag-TR, https://huggingface.co/BILGEM-AI/PIQA-TR, https://huggingface.co/BILGEM-AI/GSM8K-TR
