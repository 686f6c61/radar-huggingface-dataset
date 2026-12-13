# Xylolabs/ETA0-27B-GGUF

## Resumen

ETA0-27B-GGUF es la escalera de cuantizacion GGUF publicada por Xylolabs a partir del modelo base OpenMOSS-Team/ETA0-27B, un modelo de 27B parametros (26.895.998.464 pesos reales) desarrollado por el equipo OpenETA del Shanghai Innovation Institute. El modelo original es un agente encarnado (embodied agent) afinado a partir de Qwen3.8-27B que procesa multiples vistas de camara y estado del robot, razona sobre el siguiente paso y emite llamadas a herramientas estructuradas que el runtime OpenETA ejecuta para devolver observaciones y permitir la correccion de la accion siguiente.

Este repositorio no contiene el checkpoint original sino 13 niveles de cuantizacion monotonicos que van desde Q8_0 (28,60 GB) hasta IQ1_S (6,23 GB), generados con una tecnica de cuantizacion OBS+GPTQ de Hessiano completo y una matriz de importancia `imatrix-ETA0-27B.gguf` de `512x4096`. Incluye ademas proyectores de vision en dos precisiones (`mmproj-ETA0-27B-BF16.gguf` y `mmproj-ETA0-27B-Q8_0.gguf`). Es relevante porque permite ejecutar un modelo multimodal de 27B especializado en control robotico en hardware mucho mas modesto que el BF16 completo, con metricas de divergencia KL medidas contra la referencia BF16 en una NVIDIA H200.

La licencia es Apache-2.0 tanto para el modelo base como para la cuantizacion, lo que facilita su uso comercial. El pipeline declarado es image-text-to-text y la libreria es gguf, compatible con endpoints y con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda la de Qwen3.8-27B); pesos MTP omitidos por estar a cero en el upstream |
| Parametros totales | 26.895.998.464 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_XS, IQ2_XXS, IQ1_S (13 niveles) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (mas sidecars `mmproj` en BF16 y Q8_0 para vision) |

## Arquitectura y entrenamiento

El modelo base es un derivado afinado de Qwen3.8-27B, por lo que su arquitectura subyacente es un transformer multimodal con capacidad de procesar texto e imagen (pipeline image-text-to-text). La model card del upstream indica que se trata de un checkpoint BF16 completo correspondiente al paso "JSON Step 2279" del entrenamiento del equipo OpenETA. El modelo incorpora un proyector de vision de 27 capas cuyos pesos convertidos se distribuyen en los ficheros `mmproj`. Los pesos de MTP (`mtp.layers.0.*`) del upstream estan todos a cero (min=0, max=0, std=0), por lo que se omiten en esta cuantizacion.

La cuantizacion aplicada por Xylolabs emplea una tecnica OBS+GPTQ con Hessiano completo y una matriz de importancia limpia de `512x4096`, generando una escalera monotona de 13 niveles. Las metricas de fidelidad se midieron en una NVIDIA H200 con `llama.cpp b12973` (commit `59b7165`) usando `-ngl 99` contra la referencia BF16 completa con control de auto-KL a `0.000000`. No se detalla la composicion del dataset de entrenamiento del modelo original ni si hubo RLHF o DPO; esa informacion no esta disponible en el material proporcionado.

## Capacidades

- Procesamiento multimodal de imagen y texto: lee multiples vistas de camara junto con estado del robot.
- Razonamiento sobre el siguiente paso en tareas de manipulacion y navegacion robotica.
- Emision de llamadas a herramientas estructuradas (tool calling) que el runtime OpenETA ejecuta.
- Bucle de agente multi-paso: recibe observaciones tras cada llamada y ajusta la accion siguiente.
- Modo de razonamiento (thinking) habilitado en las pruebas de respuesta; la model card menciona etiquetas think.
- Generacion de texto conversacional (tag `conversational`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision soportada a nivel de pesos (proyectores `mmproj`), aunque la model card advierte que la inferencia con entrada de imagen no fue ejecutada durante la validacion.

## Casos de uso

- Control de robots manipuladores en simulacion: el modelo recibe vistas de camara y estado articular, razona y emite llamadas que OpenETA ejecuta; los resultados publicados en LIBERO (89,75% de exito) y LIBERO-Pro (82,38%) lo respaldan para prototipado de politicas.
- Evaluacion de agentes encarnados en RoboCasa Cosmos: util para comparar politicas en tareas de cocina y manipulacion domestica con una tasa de exito reportada del 52,30%.
- Investigacion en agentes multi-paso: su bucle de observacion-accion permite estudiar planificacion y correccion de errores en entornos simulados.
- Despliegue en estaciones de trabajo con GPU consumer: las variantes Q4_K_M (16,30 GB) e IQ4_XS (14,07 GB) permiten ejecutar el modelo en GPUs de 16-24 GB con perdida de fidelidad medida y acotada.
- Prototipado de asistentes roboticos con vision: usando los proyectores `mmproj` en BF16 o Q8_0 junto con llama.cpp para integrar entrada de imagen en pipelines de percepcion.
- Servicio de inferencia compatible con endpoints: el tag `endpoints_compatible` permite exponer el modelo mediante `llama-server --jinja` para integraciones HTTP.
- Fine-tuning o destilacion posteriores: al estar en Apache-2.0 y formato GGUF, sirve como referencia cuantizada para comparar tecnicas de compresion.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantizacion medidos en NVIDIA H200 con llama.cpp b12973 contra referencia BF16 (control de auto-KL 0.000000). La comprobacion de respuestas usa 40 items (33 normales + 7 de razonamiento) con decodificacion greedy:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Q8_0 | 28,60 GB | 0,000767 | 99,00% | 0,029965 | 98,02% | 0,000885 | 98,80% | 0,010539 | 38/40 |
| Q6_K | 21,77 GB | 0,001712 | 98,28% | 0,050997 | 97,18% | 0,002995 | 98,21% | 0,018568 | 36/40 |
| Q5_K_M | 19,70 GB | 0,003076 | 97,72% | 0,058843 | 96,95% | 0,005651 | 97,46% | 0,022523 | 39/40 |
| Q4_K_M | 16,30 GB | 0,009758 | 95,37% | 0,107512 | 94,67% | 0,018343 | 95,08% | 0,045204 | 39/40 |
| Q4_K_S | 15,25 GB | 0,012316 | 95,18% | 0,127915 | 94,06% | 0,024201 | 95,16% | 0,054811 | 39/40 |
| IQ4_XS | 14,07 GB | 0,017091 | 94,36% | 0,158258 | 93,40% | 0,031674 | 94,16% | 0,069008 | 40/40 |
| Q3_K_M | 12,94 GB | 0,035436 | 91,50% | 0,203889 | 91,44% | 0,063045 | 91,72% | 0,100790 | 38/40 |
| IQ3_S | 12,00 GB | 0,047791 | 90,30% | 0,325821 | 89,18% | 0,083048 | 90,03% | 0,152220 | 36/40 |
| IQ3_XXS | 11,47 GB | 0,068247 | 88,56% | 0,426601 | 86,51% | 0,113606 | 88,55% | 0,202818 | 37/40 |
| Q2_K | 9,68 GB | 0,110507 | 85,18% | 0,444262 | 85,04% | 0,180393 | 84,82% | 0,245054 | 38/40 |
| IQ2_XS | 9,52 GB | 0,172757 | 82,22% | 0,818224 | 78,37% | 0,261935 | 81,54% | 0,417639 | 38/40 |
| IQ2_XXS | 7,34 GB | 0,284173 | 76,45% | 0,776469 | 76,37% | 0,410765 | 75,25% | 0,490469 | 38/40 |
| IQ1_S | 6,23 GB | 0,658222 | 65,27% | 1,296433 | 65,83% | 0,756456 | 66,25% | 0,903704 | 30/40 |

Resultados de simulacion del modelo base (OpenMOSS-Team/ETA0-27B):

| Benchmark | Episodios validos | Tasa de exito | Tiempo medio por episodio exitoso |
|---|---:|---:|---:|
| LIBERO | 359 / 400 | 89,75% | 6 min 13 s |
| LIBERO-Pro | 823 / 999 | 82,38% | 8 min 01 s |
| RoboCasa Cosmos | 125 / 239 | 52,30% | 19 min |

## Requisitos de hardware

- VRAM estimada de inferencia: desde ~6,23 GB (IQ1_S) hasta ~28,60 GB (Q8_0); el rango util sin degradacion severa se situa entre 14,07 GB (IQ4_XS) y 28,60 GB (Q8_0).
- GPU recomendadas: NVIDIA H200 para mediciones de referencia y cuantizaciones altas; A100/H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) para Q4_K_M, Q4_K_S e IQ4_XS.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con Q4_K_M (16,30 GB) o inferiores; en 12 GB con Q3_K_M (12,94 GB) o IQ3_S (12,00 GB) aceptando perdida notable de fidelidad.
- Opciones de despliegue: llama.cpp (`llama-server --jinja -ngl 99 -m ETA0-27B-Q4_K_M.gguf`), con proyectores `mmproj-ETA0-27B-BF16.gguf` o `mmproj-ETA0-27B-Q8_0.gguf` para vision; el tag `endpoints_compatible` sugiere compatibilidad con endpoints HTTP.
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se reporta el tiempo medio por episodio exitoso en los benchmarks de simulacion (6-19 minutos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-GGUF (este) | 26,9B | no disponible | Agente encarnado multimodal cuantizado en 13 niveles | Apache-2.0 | GGUF en HF |
| OpenMOSS-Team/ETA0-27B | 26,9B | no disponible | Agente encarnado multimodal BF16 | Apache-2.0 | Safetensors en HF |
| Qwen3.8-27B (base del afinado) | ~27B | no disponible | LLM generalista multimodal | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos con otros modelos de la misma categoria en la informacion proporcionada; los unicos datos cuantitativos son las tasas de exito en LIBERO, LIBERO-Pro y RoboCasa Cosmos del modelo base y las metricas KL de la cuantizacion.

## Limitaciones y advertencias

- La inferencia con entrada de imagen no fue ejecutada durante la validacion; los proyectores `mmproj` estan convertidos pero su comportamiento end-to-end no esta verificado en este repositorio.
- Los pesos MTP del upstream estan a cero y se omiten; cualquier funcionalidad que dependa de MTP no estara disponible.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS hacia abajo) degradan la fidelidad de forma progresiva: IQ1_S cae a 65,27% de top-1 en WikiText-2 y 30/40 en la comprobacion de respuestas.
- La tasa de exito en RoboCasa Cosmos es del 52,30%, lo que indica un rendimiento limitado en escenarios de manipulacion mas complejos.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion (RLHF/DPO) en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; en el contexto de agentes encarnados, una llamada a herramienta incorrecta puede producir acciones fisicas erroneas.
- Idiomas soportados no especificados; el modelo base parece orientado a instrucciones en ingles (las pruebas y benchmarks estan en ese idioma).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base es un derivado de Qwen3.8-27B cuyos terminos originales no se detallan en la informacion proporcionada.
- El repositorio ocupa 186,5 GB por incluir los 13 niveles de cuantizacion; la descarga selectiva de un unico fichero es necesaria para uso practico.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/ETA0-27B-GGUF
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Proyecto y demos de OpenETA: https://openmoss.ai/OpenETA/
- Codigo de OpenETA: https://github.com/OpenMOSS/OpenETA
- Coleccion de modelos OpenETA: https://huggingface.co/collections/OpenMOSS-Team/openeta
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/ETA0-27B-GGUF/blob/main/BENCHMARKS.md
