# Soulfate24/Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF

## Resumen

Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo base ornith-ai/Ornith-1.5-9B, un transformer de 8.953.803.264 parametros (aproximadamente 9B), publicada por el usuario Soulfate24 bajo el paraguas de su suite Paretrix. El repositorio no contiene un modelo nuevo, sino un conjunto de pesos cuantizados en formato GGUF para llama.cpp, junto con modulos de decodificacion especulativa (DFlash draft y MTP lite32K) que aceleran la inferencia sobre el modelo objetivo. La relevancia practica esta en que permite ejecutar un modelo de 9B en GPUs de consumo (el autor cita una RTX 4060 de 8 GB) con velocidades de decodificacion de hasta 101 t/s y factores de aceleracion de hasta x2.60 frente al modelo sin drafter.

El trabajo se apoya en una metodologia de cuantizacion empirica y consciente de activaciones denominada Paretrix, que planifica cada nivel (rung) mediante un problema de mochila exacto sobre mediciones de perplejidad, KLD y divergencia de probabilidad top-p respecto a los logits BF16. El resultado son 13 variantes con tamanos entre 3.804 MiB y 9.086 MiB, cada una etiquetada segun su posicion en el frente de Pareto. La licencia es MIT, heredada del modelo base, y el pipeline declarado es text-generation, aunque las etiquetas incluyen vision.

La ficha describe tanto el modelo subyacente (Ornith-1.5-9B) como el artefacto de cuantizacion publicado. Conviene tener presente que los datos disponibles sobre el modelo original son escasos: la model card del repositorio se centra en las cuantizaciones y no detalla la arquitectura interna ni el dataset de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles internos no disponibles); con capa MTP propia y soporte de decodificacion especulativa DFlash |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; el autor prueba con prefijos de 16.000 tokens (`-c 16384`) y menciona que la configuracion MTP con KV q5_1 maximiza la ventana |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repo de 333 GB con multiples archivos |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer de aproximadamente 9B parametros del que no se dispone de detalles de arquitectura interna en la informacion proporcionada. Lo que si documenta el repositorio es que el modelo incorpora una capa MTP (multi-token prediction) propia, con su propio embedding y cabeza de vocabulario de 248K tokens, que se puede usar como drafter especulativo. Ademas, existe un draft oficial DFlash (ornith-ai/Ornith-1.5-9B-DFlash) entrenado para decodificacion especulativa sobre este modelo.

La innovacion tecnica principal del repositorio es la suite Paretrix de cuantizacion. El metodo parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo de cuantizacion y mide el resultado contra los logits BF16. Con esas celdas, un problema de mochila exacto planifica cada nivel, y un duelo en el regimen de veredicto (contexto 4096, multiplicado por 8) decide si el plan sustituye al campeon. El autor reporta 27 dominaciones estrictas de Pareto. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO al modelo base.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento multi-paso y decodificacion especulativa mediante drafter DFlash y capa MTP.
- Capacidades de vision segun la etiqueta `vision` del repositorio (no se detalla su alcance).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes: no disponible en la informacion.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible en la informacion.
- Inferencia acelerada con llama.cpp: drafter DFlash (hasta x2.60 de speedup) y MTP lite32K (hasta x2.15).
- Compatibilidad con endpoints (tag endpoints_compatible).

## Casos de uso

- Despliegue en GPU de consumo: la variante Nano-27pc (4.793 MiB) permite ejecutar un modelo de 9B en una RTX 4060 de 8 GB, con velocidades medidas de 98,5-101 t/s usando el drafter DFlash. Adecuado para prototipado local y desarrollo en estaciones de trabajo sin GPU de datacenter.
- Aceleracion de inferencia en produccion con decodificacion especulativa: combinar el modelo objetivo con el drafter DFlash o el modulo MTP lite32K reduce la latencia por token entre 1,70x y 2,60x, lo que mejora el throughput de servicios conversacionales con presupuesto de latencia ajustado.
- Servicios de chat con contexto largo: la configuracion MTP con KV q5_1 y draft cache q8_0 maximiza la ventana de contexto con velocidad igual o superior cuando el contexto esta muy cargado, adecuada para conversaciones multi-turno extensas.
- Generacion de codigo y asistencia tecnica: el modelo base es de proposito general; las cuantizaciones de mayor fidelidad (Fidelity-48pc, Precision-42pc) preservan mejor la distribucion de logits (KLD 0,0115-0,0151) y son preferibles cuando la precision importa mas que el tamano.
- Investigacion en cuantizacion: el repositorio sirve como caso de estudio reproducible de la metodologia Paretrix, con tablas de PPL, KLD, RMS delta-p y top-p por nivel que permiten comparar estrategias de cuantizacion hibrida.
- Despliegue con llama.cpp en entornos con poca VRAM: la variante Femto-21pc (3.804 MiB) y Pico-24pc (4.306 MiB) permiten ejecutar el modelo en GPUs de 6-8 GB o incluso con offload parcial a CPU, a costa de mayor degradacion (KLD 0,1213-0,1809).
- Integracion en pipelines de CI/CD o herramientas de desarrollo: el formato GGUF y la compatibilidad con llama-server facilitan el empaquetado en contenedores y la exposicion via endpoints compatibles.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion (PPL, delta PPL, KLD, RMS delta-p, top-p) y de velocidad de decodificacion. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Modelo | MiB | PPL | Delta PPL | KLD | RMS delta-p | top-p | Pareto |
|---|---:|---:|---:|---:|---:|---:|:---|
| Q8_0 (stock) | 9086 | 8,9612 | +0,0426 | 0,0109 | 2,77% | 97,8% | Si |
| Fidelity-48pc | 8212 | 8,9772 | +0,0585 | 0,0115 | 2,67% | 97,4% | Si |
| Precision-42pc | 7224 | 9,0196 | +0,1010 | 0,0151 | 3,23% | 96,4% | Si |
| Q6_K-imx (stock) | 7018 | 8,6603 | -0,2584 | 0,0271 | 4,02% | 95,6% | Si |
| Quality-36pc | 6255 | 8,8420 | -0,0766 | 0,0252 | 3,76% | 95,0% | Si |
| Q5_K_M-imx (stock) | 6194 | 8,7361 | -0,1825 | 0,0308 | 4,00% | 94,7% | Si |
| Compact-33pc | 5766 | 8,7798 | -0,1389 | 0,0348 | 4,85% | 93,5% | Si |
| Mini-30pc | 5277 | 8,8869 | -0,0318 | 0,0464 | 5,45% | 92,1% | Si |
| IQ4_XS-imx (stock) | 5016 | 9,2510 | +0,3324 | 0,0705 | 6,74% | 91,0% | No |
| Nano-27pc | 4793 | 8,9736 | +0,0549 | 0,0606 | 6,47% | 90,6% | Si |
| Pico-24pc | 4306 | 8,6405 | -0,2782 | 0,1213 | 8,76% | 86,9% | Si |
| IQ3_M-imx (stock) | 4262 | 8,9775 | +0,0588 | 0,1724 | 10,73% | 84,9% | Si |
| Femto-21pc | 3804 | 9,1593 | +0,2406 | 0,1809 | 10,99% | 82,9% | Si |

Rendimiento de decodificacion especulativa (RTX 4060 8 GB, build 13024, prefijo de 16.000 tokens, `--spec-draft-n-max 5`):

| Objetivo | Draft | Modulo | KV | Velocidad |
|---|---|---|---:|---|
| Nano-27pc | DFlash oficial | 858 MiB | q8_0 | 101,0 t/s (x2,19) |
| Nano-27pc | DFlash oficial | 858 MiB | q5_1 | 98,5 t/s (x2,60) |
| Quality-36pc | MTP fused head | 171 MiB | q8_0 | 62,8 t/s (x1,70) |
| Quality-36pc | mtp-lite32K | 1072 MiB | q8_0 | 79,9 t/s (x2,15) |

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 3,8 GB (Femto-21pc) hasta 9,1 GB (Q8_0), segun el nivel elegido.
- GPU recomendadas: RTX 4060 8 GB es la referencia medida por el autor; cabe en GPUs de consumo de 8 GB o mas con las variantes Mini-30pc, Nano-27pc, Pico-24pc y Femto-21pc. Las variantes de mayor tamano requieren 10-12 GB o mas.
- Caben en GPU de consumo: si, las variantes de hasta aproximadamente 6,2 GB (Quality-36pc y menores) en GPUs de 8 GB; las de 7-9 GB requieren 12 GB o offload parcial.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de decodificacion especulativa DFlash y MTP. Builds requeridos: b13009 o superior para MTP lite32K, b13024 con PR #31372 para las mediciones reportadas. Compatible con endpoints.
- Latencia y throughput: 98,5-101 t/s con DFlash sobre Nano-27pc; 62,8-79,9 t/s con MTP sobre Quality-36pc; en RTX 4060 8 GB con prefijo de 16.000 tokens.
- Nota de VRAM del drafter MTP lite32K: el archivo pesa 1.072 MiB, pero su embedding (796 MiB) reside en memoria host, por lo que ocupa aproximadamente 280 MiB de VRAM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar del modelo base que permitan una comparacion de rendimiento con alternativas. La comparacion se limita a las variantes de cuantizacion del propio repositorio y a las cuantizaciones stock de llama.cpp.

| Variante | Tamano (MiB) | KLD | top-p | Posicion Pareto |
|---|---:|---:|---:|:---|
| Q8_0 (stock) | 9086 | 0,0109 | 97,8% | Referencia de maxima calidad |
| Fidelity-48pc | 8212 | 0,0115 | 97,4% | Mejor relacion calidad/tamano en el extremo alto |
| Nano-27pc | 4793 | 0,0606 | 90,6% | Domina a IQ4_XS-imx (5016 MiB, KLD 0,0705) |
| IQ3_M-imx (stock) | 4262 | 0,1724 | 84,9% | Peor que Nano-27pc en KLD con mas tamano |
| Femto-21pc | 3804 | 0,1809 | 82,9% | Menor tamano del conjunto |

Comparacion con modelos de otros autores: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio es una cuantizacion, no un modelo nuevo: la calidad final depende del modelo base Ornith-1.5-9B, del que no se documentan sesgos ni datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es inherente a los modelos generativos de este tamano.
- Las variantes de menor tamano (Pico-24pc, Femto-21pc, IQ3_M-imx) presentan KLD de 0,12-0,18 y top-p de 82,9-86,9%, lo que implica degradacion perceptible respecto a BF16; no son recomendables para tareas de alta precision.
- La variante MTP no debe combinarse simultaneamente con un drafter DFlash o DSpark; el autor lo advierte explicitamente.
- Los builds de llama.cpp anteriores a b13009 rechazan la cabeza de 32K del MTP lite32K; para esos builds hay que usar la version MTP con cabeza fusionada.
- El repositorio ocupa 333 GB por incluir multiples variantes; conviene descargar solo el archivo necesario.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Licencia MIT: permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar la licencia original de ornith-ai/Ornith-1.5-9B.
- Las mediciones de velocidad se realizaron en una unica GPU (RTX 4060 8 GB) y un unico build; el rendimiento en otros hardware puede diferir.
- No hay informacion sobre tool calling, agentes ni modo thinking, por lo que no deben asumirse en produccion sin verificacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Draft DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de llama.cpp #29143 (cabeza d2t de 32K): no disponible como enlace directo en la informacion
- PR de llama.cpp #31372: no disponible como enlace directo en la informacion
