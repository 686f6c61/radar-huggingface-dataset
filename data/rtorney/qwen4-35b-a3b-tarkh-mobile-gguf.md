# RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF

## Resumen

Qwen4-35B-A3B-Tarkh-Mobile-GGUF es una familia de cuantizaciones de tipo GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario RTorney bajo licencia Apache 2.0. El objetivo declarado es permitir la ejecucion nativa del modelo en dispositivos con recursos muy limitados: telefonos Android de gama alta con 12 GB de RAM, GPUs de 8 GB y equipos Apple Silicon de 16 GB. Para ello el autor combina cuantizacion agresiva a 2 bits con poda selectiva de expertos (de 256 a 128 o 96), destilacion por divergencia KL (PV-Tuning) y un formato optimizado para instrucciones ARM64 NEON SDOT e i8mm.

El modelo base presenta una arquitectura MoE hibrida con Gated DeltaNet, vision y decodificacion especulativa nativa (MTP). Segun los datos de safetensors, el checkpoint completo tiene 39.401.452.672 parametros, aunque la nomenclatura comercial lo denomina 35B-A3B, lo que sugiere aproximadamente 3 mil millones de parametros activos por token. El repositorio ocupa 63,6 GB e incluye multiples variantes GGUF, proyectores multimodales (mmproj) y modulos MTP para decodificacion especulativa.

La relevancia de esta publicacion radica en que demuestra que un modelo de casi 40 mil millones de parametros puede ejecutarse en hardware de consumo con perdidas de calidad medibles y documentadas. El autor publica metricas de KLD, perplejidad y precision top-1/top-5 sobre un conjunto ciego de 100 fragmentos, ademas de benchmarks de velocidad reales en un Samsung Galaxy S24 Ultra y en una RTX 3090. Es, por tanto, un caso de estudio sobre cuantizacion extrema orientada a movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con Gated DeltaNet, vision y MTP nativo (transformer + capas de atencion lineal) |
| Parametros totales | 39.401.452.672 (segun safetensors del modelo base) |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_0, Q4_0, Q8_0, BF16 (segun variante); cuantizacion PV-Tuning con destilacion KL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas de atencion con una arquitectura MoE y componentes de Gated DeltaNet, un mecanismo de atencion lineal recurrente que reduce el coste computacional en contextos largos. Incluye ademas un cabezal de vision (proyectado mediante los ficheros mmproj) y un modulo MTP (Multi-Token Prediction) de una capa que actua como modelo borrador para decodificacion especulativa nativa. Los datos concretos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El trabajo de RTorney se centra en la cuantizacion y no en el entrenamiento. Las innovaciones tecnicas documentadas son: cuantizacion directa desde el checkpoint BF16 oficial con formatos compatibles con instrucciones ARM64 NEON SDOT e i8mm; destilacion por divergencia KL (PV-Tuning) que, segun el autor, reduce la KLD entre un 21 % y un 27 % respecto a la cuantizacion cruda; poda de expertos de 256 a 128 o 96; y una tecnica denominada TENSOR_READ_LAZY que permite hacer streaming del PLE (tabla n-gram de 160 millones de filas) desde disco con 0 MB de RAM. El autor afirma que la variante 256E-Q2-PV supera al BF16 en perplejidad ciega (+1,4 %), aunque este dato debe tomarse con cautela al proceder de la propia model card.

## Capacidades

- Generacion de texto conversacional y razonamiento de proposito general, heredadas del modelo base Qwen4-35B-A3B.
- Capacidades multimodales de vision mediante los ficheros mmproj (Q8_0 para movil, BF16 para escritorio).
- Decodificacion especulativa nativa con el modulo MTP de una capa, con tasas de aceptacion declaradas del 79-81 % y sin perdida de calidad.
- Soporte de servidor compatible con la API de OpenAI (endpoints compatibles), segun los tags del repositorio.
- Integracion con llama.cpp para escritorio y con el motor propio Tarkh (quanta_core) para ARM64 Android.
- Capacidades de tool calling y agentes: no confirmadas explicitamente en la informacion disponible.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente de codigo en movil: el autor documenta un servidor HTTP compatible con OpenAI ejecutandose en un Galaxy S24 Ultra con 4,70 GiB de RSS y cero swap, utilizable desde OpenCode o VS Code por USB-C. Adecuado por su bajo consumo de memoria y su velocidad de 14-38 tok/s en prefill.
- Inferencia en GPU de 8 GB: la variante 128E-Q2-PV ocupa 6,54 GiB de VRAM, lo que permite desplegar un modelo de casi 40B en tarjetas consumer como la RTX 3060 Ti o la RTX 4060 Ti, con 132 tok/s de decodificacion en una RTX 3090.
- Prototipado de agentes conversacionales con contexto largo: gracias a las capas Gated DeltaNet del modelo base, el coste de atencion crece de forma mas contenida, lo que resulta util para pipelines multi-turno en hardware limitado.
- Procesamiento de imagenes en dispositivo: con el mmproj Q8_0 (586 MiB) se puede anadir vision a un telefono de 12 GB para tareas de descripcion de imagenes o extraccion de texto, sin enviar datos a la nube.
- Despliegue en Apple Silicon de 16 GB: la variante 256E-Q2-PV (10,90 GiB) cabe en un Mac con 16 GB unificados y ofrece la mayor calidad de la familia, adecuada para asistentes locales de escritorio.
- Evaluacion e investigacion sobre cuantizacion extrema: las tablas de KLD, perplejidad y top-1/top-5 por variante permiten estudiar el compromiso calidad-memoria en modelos MoE, util para investigadores que trabajen en compresion.
- Servidor local de bajo consumo para entornos sin GPU: el motor Tarkh en CPU ARM64 alcanza 20 tok/s en decodificacion plana, suficiente para tareas de autocompletado o chat en entornos de borde.

## Benchmarks y rendimiento

Calidad sobre conjunto ciego de 100 fragmentos (51.200 tokens), referencia BF16 con PPL 9,5754:

| Variante | RAM activa | KLD | Top-1 | Top-5 | PPL ciega |
|---|---:|---:|---:|---:|---:|
| 256E-Q2-PV | 10,90 GiB | 0,4720 | 73,84 % | 94,46 % | 9,7126 |
| 128E-Q2-PV | 6,54 GiB | 0,6511 | 69,95 % | 91,65 % | 10,9138 |
| 128E-Turbo-Q4Core-Q2-PV | 5,80 GiB | 0,6892 | 68,78 % | 90,95 % | 11,2531 |
| 96E-Turbo-Q4Core-Q2-PV | 4,74 GiB | 0,8500 | 65,65 % | 88,62 % | 12,7770 |

Velocidad en Samsung Galaxy S24 Ultra (Snapdragon 8 Gen 3, 12 GB, solo CPU), variante 96E-Turbo:

| Modo | Prefill | Decodificacion |
|---|---:|---:|
| CLI con MTP (spec-k=3) | 41,47 tok/s | 26,11 tok/s |
| CLI plano (T=1) | 35,36 tok/s | 20,06 tok/s |
| Servidor HTTP OpenAI | 29,9-38,8 tok/s | 14,27 tok/s |

Velocidad en RTX 3090 (llama.cpp, variante 128E-Q2-PV, 6,54 GiB VRAM):

| Profundidad de contexto | pp512 | pp2048 | tg128 plano | tg con MTP (K=2) |
|---:|---:|---:|---:|---:|
| d=0 | 3.765,4 | 4.545,7 | 132,55 tok/s | 168,0 tok/s |
| d=8.192 | 3.943,8 | 4.120,9 | 124,94 tok/s | no disponible |
| d=32.768 | 3.691,0 | 3.902,2 | 118,67 tok/s | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima: 4,74 GiB para la variante 96E-Turbo, 5,80 GiB para 128E-Turbo, 6,54 GiB para 128E-Q2-PV y 10,90 GiB para 256E-Q2-PV.
- Vision: anadir 586 MiB (mmproj Q8_0) o 861 MiB (mmproj BF16).
- MTP: aproximadamente 430 MiB activos con mtp-Q4_0 o 950 MiB con mtp-Q8_0.
- GPU recomendadas: RTX 3090 para las cifras publicadas; cualquier GPU con 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) puede ejecutar las variantes de 128 expertos.
- Cabe en GPU consumer: si, en tarjetas de 8 GB con las variantes 128E; la variante 256E requiere 12 GB o mas.
- Moviles: Galaxy S24 Ultra con 12 GB de RAM como referencia; telefonos de 16 GB pueden usar la variante 256E.
- Opciones de despliegue: llama.cpp (escritorio y GPU), motor Tarkh/quanta_core (ARM64 Android, Termux, Linux), servidor HTTP compatible con OpenAI.
- Latencia y throughput: 1,82 s de TTFT y 1,48 s de carga en S24 Ultra con el servidor HTTP; 4.545 tok/s de prefill y 168 tok/s de decodificacion con MTP en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion movil | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Tarkh-Mobile | 39,4B (aprox. 3B activos) | no disponible | Si, hasta Q2_0 con poda de expertos | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 39,4B (aprox. 3B activos) | no disponible | BF16 oficial | Apache 2.0 | Hugging Face |
| Alternativas de ~30-40B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estandar para comparar directamente con otros modelos de la misma categoria en la informacion proporcionada. La comparacion mas directa es contra el propio checkpoint BF16 del modelo base, cuyas metricas de referencia (PPL 9,5754) se incluyen en la tabla de calidad.

## Limitaciones y advertencias

- Las variantes con poda de expertos (128E y 96E) degradan la calidad de forma significativa: la 96E-Turbo pierde 8,2 puntos de top-1 y sube la perplejidad un 33 % respecto al BF16.
- La cuantizacion a 2 bits (Q2_0) es agresiva y puede producir artefactos en tareas de razonamiento complejo, codigo o matematicas no cubiertas por las metricas publicadas.
- Las metricas de calidad proceden del propio autor y no han sido verificadas de forma independiente.
- El modelo base es un Qwen4 experimental (tag qwen4exp); su calidad y estabilidad no estan garantizadas como las de una version estable.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo base en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse por separado.
- El motor Tarkh es un proyecto personal del autor; su madurez y soporte a largo plazo no estan garantizados.
- El rendimiento en movil depende del soporte de instrucciones i8mm y SMMLA del SoC; telefonos con ARMv8.5 o anterior no obtendran las cifras publicadas.
- El contexto maximo no esta documentado en esta ficha; conviene consultar la model card del modelo base antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Qwen4-35B-A3B-Tarkh-Mobile-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Tarkh (quanta_core): https://github.com/RubenTorney/tarkh
