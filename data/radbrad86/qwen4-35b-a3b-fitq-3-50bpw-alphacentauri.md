# radbrad86/Qwen4-35B-A3B-FITQ-3.50bpw-AlphaCentauri

## Resumen

Qwen4-35B-A3B-FITQ-3.50bpw-AlphaCentauri es una cuantización de 3,50 bits por peso (bpw) del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, publicado por el usuario radbrad86. La cuantización utiliza el formato FITQ 1.0 basado en trellis, desarrollado por Morrowmake, junto con una pasada de destilación KL posterior a la cuantización y una asignación de sensibilidad mixta por dominios.

El objetivo principal es reducir la huella de memoria hasta unos 15,93 GiB de VRAM total (15,10 GiB para el modelo de lenguaje) para permitir inferencia en una única GPU de 24 GB, como RTX 3090, 4090 o 5090, con activaciones de 8 bits y decodificación especulativa DFlash2. Según la model card, esto permite alcanzar contextos de hasta 512K tokens con KV en INT8 en ese presupuesto de memoria.

El modelo se distribuye bajo licencia Apache-2.0, incluye la torre de visión y el drafter MTP del modelo base, y está orientado a tareas de generación de código, uso de herramientas y flujos agénticos. Su relevancia radica en ofrecer una alternativa de bajo consumo de VRAM para modelos MoE grandes con contexto muy largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, con torre de visión y drafter MTP incluidos |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Hasta 512K tokens con KV en INT8 y decodificación especulativa DFlash2 en GPU de 24 GB; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | FITQ 1.0 (trellis) a 3,50 bpw, activaciones de 8 bits (A8) |
| Idiomas soportados | Inglés (en), chino (zh) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ 1.0 (archivo .fitq) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parámetros totales y 3B activos, lo que permite un coste de inferencia bajo por token pese al tamaño total. La cuantización AlphaCentauri aplica el formato FITQ 1.0, que emplea cuantización trellis y activaciones rotadas de 8 bits (A8) para reducir el error de cuantización manteniendo un formato estándar sin cambios.

Sobre esa base, el autor aplicó una pasada de destilación KL posterior a la cuantización y una asignación dinámica de sensibilidad en siete dominios, todo dentro del estándar FITQ 1.0 sin coste adicional de formato ni ralentización de inferencia. La model card indica que el checkpoint incluye la torre de visión y el drafter MTP del modelo base, y que se evaluó sobre un conjunto de 84 documentos retenidos y 201.036 tokens puntuados. No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, chino y otros idiomas multilingües.
- Generación de código, con resultados destacados en el dominio de código según la evaluación del autor.
- Uso de herramientas (tool calling / function calling) y razonamiento agéntico de varios pasos.
- Capacidades de visión por la torre de visión incluida (pipeline image-text-to-text).
- Contexto muy largo, hasta 512K tokens con KV en INT8 y decodificación especulativa DFlash2 en 24 GB de VRAM.
- Decodificación especulativa mediante el drafter MTP incluido.
- Modo de razonamiento con etiquetas think, según las referencias del modelo base Qwen4.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de CI/CD para revisión, generación y corrección de código, aprovechando su buen rendimiento en el dominio de código y el soporte de tool calling.
- Agentes autónomos de varios pasos: su capacidad agéntica y de uso de herramientas permite construir agentes que planifican, invocan APIs y ejecutan tareas encadenadas.
- Análisis de documentos largos: con hasta 512K tokens de contexto en una GPU de 24 GB, es adecuado para resumir o consultar repositorios, contratos o informes extensos.
- Atención al cliente automatizada: conversaciones multi-turno con contexto largo y soporte multilingüe (inglés y chino) en un único servidor con GPU consumer.
- Procesamiento de imagen y texto: la torre de visión incluida permite tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Despliegue en estaciones de trabajo con GPU consumer: al caber en 24 GB de VRAM, permite servir el modelo en local para prototipado, investigación o entornos con requisitos de privacidad.
- Evaluación e investigación de cuantización: el checkpoint sirve como referencia reproducible de FITQ 1.0 a 3,50 bpw para estudiar el equilibrio entre calidad y memoria.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a la evaluación del autor sobre 84 documentos retenidos (201.036 tokens puntuados):

| Metrica | AlphaCentauri 3.50 bpw | EXLR8 3.25 bpw | EXLR8 3.00 bpw (k3) | REXL3 3.27 bpw | FITQ 3.20 bpw |
|---|---:|---:|---:|---:|---:|
| KL divergencia (84 docs) | 0,031568 | 0,0323 | 0,0370 | 0,0385 | 0,0471 |
| KL en código | 0,01219 | no disponible | no disponible | no disponible | no disponible |
| Mediana por documento | 0,0220 | no disponible | no disponible | no disponible | no disponible |
| Acuerdo Top-1 | 94,50% | 94,6% | no disponible | no disponible | no disponible |
| Confident flips | 0,092% (102) | no disponible | no disponible | no disponible | no disponible |
| ΔPPL relativo | -0,508% | no disponible | no disponible | no disponible | no disponible |
| Huella GPU total | 15,93 GiB | 17,0 GiB | 16,1 GiB | 16,2 GiB | 14,8 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,93 GiB de huella total en GPU (15,10 GiB para el modelo de lenguaje) según la model card.
- GPU recomendadas: RTX 3090, RTX 4090 o RTX 5090 de 24 GB para el objetivo de contexto de 256K a 512K con KV en INT8 y DFlash2.
- Cabe en GPU consumer de 24 GB; no se indica compatibilidad con GPUs de menor VRAM.
- Opciones de despliegue: motor Strata (Niko1221/Strata y GPTware) con kernels CUDA de FITQ y modo `--ple-io direct`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KL 84 docs | Huella GPU | Licencia |
|---|---|---:|---:|---:|---|
| AlphaCentauri 3.50 bpw (este) | 35B MoE (3B activos) | Hasta 512K en 24 GB | 0,031568 | 15,93 GiB | Apache-2.0 |
| FITQ 4.20 bpw AlphaCentauri | 35B MoE (3B activos) | Hasta 256K nativo en 24 GB+ | 0,019416 | 18,68 GiB | Apache-2.0 |
| EXLR8 3.25 bpw | 35B MoE (3B activos) | no disponible | 0,0323 | 17,0 GiB | no disponible |
| REXL3 3.27 bpw | 35B MoE (3B activos) | no disponible | 0,0385 | 16,2 GiB | no disponible |
| FITQ 3.20 bpw | 35B MoE (3B activos) | no disponible | 0,0471 | 14,8 GiB | no disponible |

## Limitaciones y advertencias

- Los benchmarks publicados son del propio autor sobre un conjunto retenido de 84 documentos; no hay evaluación independiente ni resultados en benchmarks estándar.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- El soporte multilingüe se declara para inglés, chino y multilingüe, pero no se detallan los idiomas cubiertos ni su calidad.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen4-35B-A3B y del formato FITQ.
- La cuantización a 3,50 bpw introduce pérdida de calidad frente al modelo en BF16; la model card reporta un ΔPPL relativo de -0,508% y un 0,092% de confident flips.
- El despliegue depende de kernels CUDA específicos de FITQ (Strata/GPTware); no se indica soporte en otros motores de inferencia.
- El contexto de 512K requiere KV en INT8 y decodificación especulativa DFlash2, y está condicionado a una GPU de 24 GB.
- El repositorio ocupa 75,8 GB y tiene 67 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/radbrad86/Qwen4-35B-A3B-FITQ-3.50bpw-AlphaCentauri
- Repositorio hermano 4.20 bpw: https://huggingface.co/radbrad86/Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri
- FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Morrowmake en Hugging Face: https://huggingface.co/Morrowmake
- Morrowmake en X: https://x.com/Morrowmake
- Motor Strata: https://github.com/Niko1221/Strata
- Rama Strata fitq-all-in-one: https://github.com/radbrad86/Strata/tree/fitq-all-in-one
- GPTware: https://github.com/GPTwareAiTeam
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Equipo Qwen: https://huggingface.co/Qwen
- Autor en X: https://x.com/BradRothman
