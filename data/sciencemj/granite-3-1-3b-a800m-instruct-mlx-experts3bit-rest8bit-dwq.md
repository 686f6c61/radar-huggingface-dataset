# sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts3bit-rest8bit-DWQ

## Resumen

Esta ficha describe una cuantizacion experimental del modelo Granite 3.1 3B-A800M Instruct de IBM, publicada por el usuario sciencemj en Hugging Face. Se trata de una version adaptada para Apple Silicon mediante la libreria MLX, en la que los expertos enrutados del bloque MoE se cuantizan a 3 bits, la atencion y los embeddings a 8 bits y los routers se mantienen en 16 bits, aplicando posteriormente un ajuste DWQ (distillation-aware weight quantization) sobre los expertos. El resultado reduce el peso de 6,60 GB a 1,62 GB, aproximadamente un 75 % menos.

El modelo base es un transformer de tipo Mixture of Experts (GraniteMoE) con 3 mil millones de parametros totales y unos 800 millones activos por token, disenado para generacion de texto y conversacion en ingles. Esta variante concreta es relevante porque explora el compromiso entre compresion extrema y calidad: segun el autor, no alcanza el objetivo de perder como maximo un 10 % en cada prueba, ya que cae un 16 % en GSM8K y un 6 % en MMLU respecto al original de 16 bits.

La ficha es util para desarrolladores que quieran ejecutar un modelo MoE de 3B en Mac con memoria unificada limitada, pero debe leerse con cautela: es una publicacion de un tercero, con 0 descargas y 0 likes en el momento de la consulta, y solo se han evaluado dos benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (GraniteMoE) |
| Parametros totales | 3B (heredados del modelo base; recuento no verificado por el autor de la ficha) |
| Parametros activos | 800M (heredados del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados a 3 bits, atencion y embeddings a 8 bits, routers a 16 bits, con ajuste DWQ en los expertos |
| Idiomas soportados | Ingles (segun la model card y los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base, ibm-granite/granite-3.1-3b-a800m-instruct, es un transformer de tipo Mixture of Experts con 40 expertos enrutados por capa. Esta variante conserva los 40 expertos (no se elimina ninguno) y aplica cuantizacion mixta: 3 bits para los expertos, 8 bits para atencion y embeddings, y 16 bits para los routers. El peso total pasa de 6,60 GB a 1,62 GB.

Sobre esa cuantizacion se aplica un ajuste DWQ con mlx-lm para acercar la distribucion de salida a la del original de 16 bits. Se usaron 2.048 muestras de allenai/tulu-3-sft-mixture, con una tasa de aprendizaje de 3e-6 y una unica ejecucion. Solo se ajustaron las escalas y sesgos de cuantizacion de los expertos; los pesos empaquetados, los routers y las partes en 8 bits no se modificaron. El autor indica que se excluyo la fuente derivada de GSM8K del dataset y que se filtraron muestras que repetian preguntas de test, aunque una revision posterior detecto 4 preguntas de MMLU reformuladas; sin ellas la precision cambia como maximo 0,01 puntos.

## Capacidades

- Generacion de texto y conversacion en ingles, con plantilla de chat compatible con el modelo base.
- Razonamiento y conocimiento general evaluado en MMLU (57 asignaturas, zero-shot).
- Resolucion de problemas matematicos de tipo palabra evaluada en GSM8K.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada; se heredaria del modelo base, pero no se documenta en esta variante.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles documentado; el autor indica que no se han probado otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Ejecucion local en Mac con memoria unificada limitada: el modelo ocupa 1,62 GB en disco, por lo que cabe en equipos Apple Silicon de gama media y permite generar texto en local sin GPU dedicada, usando mlx-lm.
- Prototipado rapido de asistentes conversacionales en ingles: la plantilla de chat del modelo base permite montar un asistente multi-turno con unas pocas lineas de Python, adecuado para pruebas de concepto en portatiles.
- Clasificacion y respuesta a preguntas de conocimiento general: con un 47,4 % en MMLU, es util para tareas de multiple choice de baja exigencia donde prima el coste y la latencia sobre la precision maxima.
- Evaluacion comparativa de tecnicas de cuantizacion: este modelo y sus hermanos de la misma serie (4 bits, 4 bits con REAP) sirven como banco de pruebas para investigadores que estudien el impacto de DWQ y del recorte de expertos en modelos MoE.
- Generacion de texto en entornos sin conexion o con requisitos de privacidad: al ejecutarse localmente con MLX, los datos no salen del dispositivo, lo que encaja en escenarios de prototipado con datos sensibles.
- Tareas de matematicas basicas con tolerancia a errores: con un 51,2 % en GSM8K, puede emplearse en asistentes educativos o de calculo aproximado donde se acepte una tasa de acierto moderada y se combine con verificacion posterior.
- Integracion en pipelines de generacion de texto en ingles para aplicaciones de bajo consumo: su tamano reducido permite desplegarlo en portatiles y estaciones de trabajo sin GPU, siempre que la tarea no exija alta precision.

## Benchmarks y rendimiento

El autor publica resultados comparativos frente al original de 16 bits, con intervalos de confianza al 95 % emparejados sobre las mismas preguntas.

| Benchmark | Preguntas | Original 16 bits | Este modelo | Diferencia (puntos) |
|---|---|---|---|---|
| GSM8K test | 1.319 | 61,0 % | 51,2 % | -9,9 (-12,6 a -7,1) |
| MMLU test, 57 asignaturas | 14.042 | 50,1 % | 47,4 % | -2,8 (-3,5 a -2,0) |

GSM8K se evalua con generacion greedy y un maximo de 512 tokens. MMLU es zero-shot y se puntua sobre el primer token de respuesta.

Comparativa dentro de la misma serie de experimentos:

| Modelo | Pesos | GSM8K | MMLU |
|---|---|---|---|
| Original 16 bits | 6,60 GB | 61,0 % | 50,1 % |
| 4 bits plano (no publicado) | 1,86 GB | 47,8 % | 45,7 % |
| Expertos 4 bits, resto 8 bits | 2,00 GB | 59,1 % | 50,0 % |
| Expertos 3 bits, resto 8 bits, DWQ (este modelo) | 1,62 GB | 51,2 % | 47,4 % |
| Expertos 4 bits, resto 8 bits, 9 de 40 eliminados, DWQ | 1,61 GB | 51,6 % | 44,0 % |

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: no disponible de forma explicita; el repo pesa 1,6 GB y el autor indica 1,62 GB de pesos, por lo que se necesita al menos esa cantidad mas el overhead de ejecucion.
- GPU recomendadas: Apple Silicon (MLX); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente (el autor no especifica el minimo exacto).
- Opciones de despliegue: mlx-lm (unica libreria documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (3 bits expertos, 8 bits resto, DWQ) | 3B totales / 800M activos | no disponible | 51,2 % | 47,4 % | Apache 2.0 | Hugging Face, MLX |
| Granite 3.1 3B-A800M Instruct original | 3B totales / 800M activos | no disponible | 61,0 % | 50,1 % | Apache 2.0 | Hugging Face |
| Expertos 4 bits, resto 8 bits (misma serie) | 3B totales / 800M activos | no disponible | 59,1 % | 50,0 % | Apache 2.0 | Hugging Face, MLX |
| Expertos 4 bits, 9 de 40 eliminados, DWQ | 3B totales / 800M activos | no disponible | 51,6 % | 44,0 % | Apache 2.0 | Hugging Face, MLX |

## Limitaciones y advertencias

- Los problemas matematicos de tipo palabra sufren claramente mas que las preguntas de conocimiento de opcion multiple: la caida en GSM8K (-9,9 puntos) es casi cuatro veces mayor que en MMLU (-2,8 puntos).
- El autor reconoce que el modelo no cumple el objetivo del proyecto de perder como maximo un 10 % en cada prueba: pierde un 16 % en GSM8K.
- Solo se han evaluado GSM8K y MMLU; no se han probado seguridad, textos largos ni idiomas distintos del ingles.
- La plantilla de chat inserta la fecha actual en el prompt, igual que el original; las pruebas usaron una fecha fija, lo que puede afectar a la reproducibilidad.
- El dataset de ajuste DWQ contenia 4 preguntas de MMLU reformuladas segun una revision posterior; el autor indica que el impacto es de como maximo 0,01 puntos, pero conviene tenerlo en cuenta.
- Es una publicacion de un tercero (sciencemj), no oficial de IBM, con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamano de pesos ni VRAM a partir de el.
- Restricciones de licencia: Apache 2.0, igual que el modelo base, por lo que permite uso comercial con las obligaciones habituales de atribucion.
- Para produccion, el autor recomienda el modelo de 2,00 GB (expertos 4 bits, resto 8 bits) si se busca mejor precision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts3bit-rest8bit-DWQ
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-3b-a800m-instruct
- Variante recomendada por el autor (expertos 4 bits, resto 8 bits): https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit
- Variante con 9 de 40 expertos eliminados y DWQ: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit-REAP9of40-DWQ
- Dataset de ajuste DWQ: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
