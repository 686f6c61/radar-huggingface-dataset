# Xylolabs/Nemotron-3-Nano-4B-GGUF

## Resumen

Nemotron-3-Nano-4B-GGUF es la distribucion en formato GGUF, cuantizada con imatrix, del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 desarrollado por NVIDIA Corporation. El paquete lo publica Xylolabs y ofrece una horquilla amplia de cuantizaciones (desde Q8_0 a IQ2_M) para ejecutar un modelo de casi 4.000 millones de parametros en hardware de consumo mediante llama.cpp y derivados. El modelo base es un SLM disenado por NVIDIA para tareas de razonamiento y no razonamiento de forma unificada, con control del modo de razonamiento a traves del prompt de sistema.

La relevancia practica de esta publicacion reside en la evaluacion cuantitativa de la perdida de precision: el autor publica metricas de divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado, junto con la tasa de acuerdo Top-1 y la tasa de respuestas correctas en una bateria de siete preguntas. Con 2.306 descargas y un repositorio de 29,1 GB que agrupa todas las variantes, el artefacto esta pensado para despliegues locales, prototipado rapido y entornos con memoria limitada donde un BF16 de ~8 GB no es viable.

El modelo base tiene 3.973.556.832 parametros y su peso BF16 ronda los 8 GB; las cuantizaciones Q4_K_M (2,84 GB) y Q8_0 (4,23 GB) cubren respectivamente GPU de consumo (8-12 GB VRAM) y estaciones de trabajo con 16 GB o mas, manteniendo en Q8_0 una divergencia KL media de 0,00069 y un 98,64% de acuerdo Top-1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer denso; el paquete es una conversion GGUF del base NVIDIA-Nemotron-3-Nano-4B-BF16) |
| Parametros totales | 3.973.556.832 (segun metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (licencia "other") |
| Formato de pesos | GGUF (imatrix), libreria gguf; base en BF16 safetensors en el repositorio de NVIDIA |
| Tamano del repositorio | 29,1 GB (todas las cuantizaciones) |
| Modelo base | nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 (revision `dfaf35de3e`) |
| Version del modelo base | fechas de desarrollo diciembre de 2025 - enero de 2026 |
| Fecha de corte de datos | septiembre de 2024 |
| Pipeline | text-generation |
| Conversacional | si (tag `conversational`, endpoints_compatible) |

## Arquitectura y entrenamiento

El modelo base, NVIDIA-Nemotron-3-Nano-4B-BF16, es un small language model entrenado desde cero por NVIDIA como modelo unificado para tareas con y sin razonamiento. Genera primero una traza de razonamiento y luego la respuesta final; el comportamiento se controla mediante el prompt de sistema, de modo que puede configurarse para responder sin trazas intermedias (con una ligera perdida de precision, segun la model card del autor). Los datos de preentrenamiento tienen fecha de corte en septiembre de 2024.

La publicacion de Xylolabs no entrena el modelo: convierte y cuantiza el BF16 a GGUF usando cuantizacion con matriz de importancia (imatrix) y publica la degradacion frente al BF16 original medida en una NVIDIA H200 con llama.cpp (build b13270, `-ngl 99`). La evaluacion cubre tres conjuntos (WikiText-2, chat y texto reservado) y reporta divergencia KL media, acuerdo Top-1 y una tasa de respuestas correctas sobre una bateria de siete preguntas. No se detallan en la informacion disponible la composicion del dataset de entrenamiento, el numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en un modelo unificado de razonamiento y no razonamiento.
- Trazas de razonamiento controlables por prompt de sistema (modo "thinking" activable o desactivable).
- Respuestas directas sin traza intermedia cuando se configura de ese modo, a costa de un ligero descenso de precision.
- Compatible con endpoints tipo API (`endpoints_compatible`) y con el formato conversacional de llama.cpp.
- Capacidades especificas de tool calling, function calling o agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada (idiomas no listados en la ficha del Hub).
- Capacidades de vision, audio o multimodal: no disponibles (pipeline unicamente text-generation).
- Ejecucion local mediante llama.cpp y el ecosistema GGUF (Ollama, LM Studio, KoboldCpp, entre otros).

## Casos de uso

- Prototipado de agentes locales en portatil: la cuantizacion Q4_K_M (2,84 GB) cabe en GPU de consumo de 8 GB VRAM y permite iterar sobre prompts y flujos conversacionales sin dependencia de la nube.
- Asistencia conversacional en tiempo real en equipos de sobremesa: con Q8_0 (4,23 GB) se mantiene un 98,64% de acuerdo Top-1 con BF16 y una divergencia KL media de 0,00069, suficiente para atencion al cliente o asistentes internos con requisitos de fidelidad alta.
- Generacion de codigo y explicaciones tecnicas en editores locales: el modo de razonamiento activado ofrece trazas intermedias utiles para depuracion de logica y, si se configura sin trazas, respuestas directas para autocompletado.
- Analisis y resumen de documentacion tecnica hasta la fecha de corte septiembre de 2024: util para resumir manuales, especificaciones y notas de proyecto sin enviar datos fuera del entorno.
- Evaluacion comparativa de cuantizaciones: el autor publica tablas de KL, Top-1 y tasa de aciertos para diez variantes, por lo que el repositorio sirve como referencia para elegir nivel de cuantizacion en funcion de la memoria disponible.
- Despliegue en entornos con memoria limitada (edge, Raspberry Pi con 4-8 GB, mini-PC): las variantes IQ4_XS (2,41 GB), IQ3_XXS (2,23 GB) e IQ2_M (2,18 GB) bajan el consumo de memoria a cambio de mayor divergencia (KL medio 0,02143, 0,05011 y 0,08113 respectivamente).
- Fine-tuning o destilacion con base cuantizada: Q6_K (3,93 GB) y Q5_K_M (3,09 GB) ofrecen un compromiso entre calidad (KL medio 0,00106 y 0,00438) y huella en disco para entornos de servidor modestos.
- Validacion de calidad de cuantizaciones en CI: la tabla de metricas del autor permite automatizar comprobaciones de deriva (KL media, Top-1) al actualizar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La model card unicamente reporta metricas de fidelidad de cuantizacion frente al BF16 sobre WikiText-2, chat y texto reservado, medidas en NVIDIA H200 con llama.cpp (b13270, `-ngl 99`):

| Cuantizacion | Tamano | KL WikiText-2 | KL Chat | KL reservado | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,23 GB | 0,00073 | 0,00059 | 0,00076 | 0,00069 | 98,64% | 7/7 |
| Q6_K | 3,93 GB | 0,00112 | 0,00094 | 0,00113 | 0,00106 | 98,26% | 7/7 |
| Q5_K_M | 3,09 GB | 0,00450 | 0,00402 | 0,00462 | 0,00438 | 96,67% | 7/7 |
| Q5_K_S | 3,04 GB | 0,00490 | 0,00436 | 0,00507 | 0,00478 | 96,49% | 7/7 |
| Q4_K_M | 2,84 GB | 0,00964 | 0,00890 | 0,00962 | 0,00939 | 94,99% | 7/7 |
| Q4_K_S | 2,77 GB | 0,01046 | 0,00958 | 0,01040 | 0,01015 | 94,84% | 7/7 |
| IQ4_XS* | 2,41 GB | 0,02230 | 0,01911 | 0,02289 | 0,02143 | 92,60% | 7/7 |
| Q3_K_M* | 2,40 GB | 0,04025 | 0,03566 | 0,04177 | 0,03923 | 90,28% | 6/7 |
| IQ3_XXS* | 2,23 GB | 0,04960 | 0,05323 | 0,04752 | 0,05011 | 89,09% | 7/7 |
| IQ2_M* | 2,18 GB | 0,08064 | 0,08136 | 0,08137 | 0,08113 | 86,46% | 7/7 |

*Por debajo de 4,5 bpw; pensadas para configuraciones con memoria limitada. Se publica una tabla completa comparativa con rivales en `BENCHMARKS.md` y los numeros brutos en `accuracy-by-size.csv`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas el margen de contexto, batching y capas KV. Con la longitud de contexto sin datos publicados, no puede darse una cifra cerrada; como orientacion, el peso bruto varia entre 2,18 GB (IQ2_M) y 4,23 GB (Q8_0).
- GPU recomendadas: NVIDIA H200 para las mediciones oficiales de fidelidad del autor; A100, H100, L40S y T4 pueden ejecutar las variantes mas grandes sin problemas. Para Q8_0, se recomienda una GPU con 8-12 GB VRAM (RTX 3070/4070) o mas; para Q4_K_M, 4-6 GB VRAM (RTX 3060, RTX 4060, portatiles con iGPU discreta de 6 GB).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB VRAM para Q5_K_M y superiores, y en 6 GB para Q4_K_M y Q4_K_S. En 4 GB VRAM o menos conviene bajar a IQ4_XS o IQ3_XXS.
- Opciones de despliegue: llama.cpp (CLI, servidor y libreria), Ollama, LM Studio, KoboldCpp y el ecosistema GGUF generico; el autor proporciona un comando de arranque `llama-cli -hf Xylolabs/Nemotron-3-Nano-4B-GGUF:Q4_K_M -p "Hello"`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Las mediciones del autor se hicieron en H200 con `-ngl 99`, orientadas a fidelidad numerica, no a throughput.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos de la misma categoria (SLM de ~4B orientados a razonamiento unificado). El repositorio menciona una tabla comparativa con "rivales" en `BENCHMARKS.md`, pero el contenido de esa tabla no ha sido incluido en la informacion disponible. Valores como parametros, contexto, benchmarks estandar y licencia para los modelos alternativos quedan por tanto como "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada, aunque el modelo base proviene de datos con corte en septiembre de 2024 y puede arrastrar sesgos del corpus.
- Riesgo de alucinacion: presente, como en todo SLM generativo; el modo de razonamiento no elimina el riesgo.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan publicados en la informacion disponible; conviene limitar el uso a castellano o ingles solo tras verificar con pruebas propias.
- Restricciones de licencia: NVIDIA Nemotron Open Model License (licencia "other"); antes de uso comercial es obligatorio revisar los terminos en el enlace oficial y verificar la compatibilidad con el modelo base del que es una conversion.
- Las cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M) muestran una divergencia KL notablemente mayor (hasta 0,08113 en IQ2_M) y en Q3_K_M incluso falla una de las siete preguntas de la bateria de evaluacion; no son adecuadas para tareas de precision.
- El repositorio pesa 29,1 GB por agrupar todas las variantes; descargar una sola cuantizacion en lugar del repositorio completo para no consumir disco innecesario.
- Las mediciones se hicieron con una build especifica de llama.cpp (b13270); build antiguas pueden dar resultados diferentes.
- Las etiquetas de razonamiento del modelo base deben respetarse si se usa en modo conversacional con llama.cpp o derivados; no se han documentado en esta ficha los tokens exactos y no deben asumirse formatos alternativos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Coleccion de datasets de preentrenamiento de Nemotron: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de postentrenamiento v3: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Pagina para desarrolladores de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio Tensix BFP-GPTQ de Xylolabs (referencia en README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla comparativa de rivals: ./BENCHMARKS.md (dentro del repositorio)
- Numeros brutos de precision: ./accuracy-by-size.csv (dentro del repositorio)
- Papers citados en los tags del Hub: arXiv 2511.16664, 2504.03624, 2512.20856, 2512.20848, 2412.02595 (referencias no verificadas en la informacion disponible)
