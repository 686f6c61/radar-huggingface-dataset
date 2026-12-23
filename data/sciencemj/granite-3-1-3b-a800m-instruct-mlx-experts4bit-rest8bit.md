# sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit

## Resumen

Este repositorio contiene una version cuantizada del modelo `ibm-granite/granite-3.1-3b-a800m-instruct` de IBM, optimizada para ejecucion en Apple Silicon mediante el framework MLX. Se trata de un transformer con arquitectura MoE (Mixture of Experts) de 3.000 millones de parametros totales y 800 millones activos, disenado para generacion de texto conversacional en ingles. La cuantizacion aplicada es mixta: los expertos enrutados se cuantizan a 4 bits, la atencion y los embeddings a 8 bits, y los routers permanecen en 16 bits, reduciendo el peso de 6,60 GB a 2,00 GB (una reduccion del 70 %).

La relevancia de esta variante radica en que preserva la calidad del modelo original con una perdida minima: segun los datos del autor, la diferencia es de -2,0 puntos en GSM8K y -0,2 puntos en MMLU respecto al original en 16 bits, con intervalos de confianza del 95 % que incluyen el cero en ambos casos. Frente a una cuantizacion uniforme a 4 bits (1,86 GB), esta version gana 11,2 puntos en GSM8K y 4,3 puntos en MMLU con solo 0,14 GB adicionales, lo que la convierte en la opcion recomendada dentro de la familia de variantes publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (granitemoe) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | 800 millones (A800M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: expertos enrutados a 4 bits, atencion y embeddings a 8 bits, routers a 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es `granite-3.1-3b-a800m-instruct`, un transformer con arquitectura de mezcla de expertos (MoE) que activa 800 millones de parametros de un total de 3.000 millones. Cada capa contiene 40 expertos enrutados. Esta variante no elimina ningun experto ni reentrena pesos: unicamente aplica cuantizacion post-entrenamiento diferenciada por tipo de tensor, manteniendo los routers en 16 bits para preservar la precision en el enrutamiento.

No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, mas alla de lo que pueda figurar en la model card original de IBM. La innovacion tecnica de esta ficha es exclusivamente la estrategia de cuantizacion selectiva: asignar 4 bits a los tensores de mayor volumen (expertos) y 8 bits a los mas sensibles (atencion y embeddings), logrando un equilibrio entre compresion y calidad.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat integrada.
- Razonamiento matematico (GSM8K) y conocimiento general (MMLU) con calidad cercana al modelo original en 16 bits.
- Soporte de conversaciones multi-turno mediante chat template.
- Capacidad de generacion de codigo (heredada del modelo base, aunque no se han publicado benchmarks especificos en esta variante).
- Ejecucion local en Apple Silicon mediante la libreria `mlx-lm`.
- No se dispone de informacion sobre tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 2,00 GB de pesos, lo que permite ejecutarlo en equipos con 8 GB de memoria unificada o superior usando `mlx-lm`, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat integrada y el soporte multi-turno permiten construir chatbots locales para desarrollo y pruebas sin coste de API.
- Evaluacion de tecnicas de cuantizacion: este repositorio sirve como referencia reproducible para investigar el impacto de la cuantizacion mixta en modelos MoE, con resultados comparativos publicados frente a otras variantes.
- Razonamiento matematico de nivel escolar: con un 59,1 % en GSM8K, es adecuado para tareas de resolucion de problemas aritmeticos en entornos educativos o de validacion interna.
- Clasificacion y respuesta a preguntas de conocimiento general: el 50,0 % en MMLU (zero-shot) permite usarlo en tareas de QA de dominio general en ingles con expectativas moderadas de precision.
- Despliegue en entornos con recursos limitados: al reducir el peso un 70 % respecto al original, es viable en dispositivos con memoria restringida donde el modelo de 6,60 GB no cabria.
- Base para experimentos de ajuste fino o destilacion: al mantener la licencia Apache 2.0 y los routers en 16 bits, puede servir como punto de partida para investigacion sobre modelos MoE comprimidos.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan esta variante con el modelo original en 16 bits y con otras variantes del mismo experimento. Las diferencias estan emparejadas sobre las mismas preguntas con intervalos de confianza del 95 %.

| Benchmark | Preguntas | Original 16-bit | Este modelo | Diferencia (puntos) |
|---|---|---|---|---|
| GSM8K test | 1.319 | 61,0 % | 59,1 % | -2,0 (-4,6 a +0,6) |
| MMLU test (57 materias) | 14.042 | 50,1 % | 50,0 % | -0,2 (-0,7 a +0,4) |

Comparativa con otras variantes del mismo experimento:

| Modelo | Pesos | GSM8K | MMLU |
|---|---|---|---|
| Original 16-bit | 6,60 GB | 61,0 % | 50,1 % |
| 4-bit uniforme (no publicado) | 1,86 GB | 47,8 % | 45,7 % |
| **Expertos 4-bit, resto 8-bit (este modelo)** | 2,00 GB | 59,1 % | 50,0 % |
| Expertos 3-bit, resto 8-bit, DWQ | 1,62 GB | 51,2 % | 47,4 % |
| Expertos 4-bit, resto 8-bit, 9 de 40 eliminados, DWQ | 1,61 GB | 51,6 % | 44,0 % |

GSM8K se evaluo con generacion greedy y un maximo de 512 tokens. MMLU es zero-shot y se puntua sobre el primer token de respuesta.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 2,00 GB para los pesos en esta cuantizacion, mas el overhead de la libreria MLX y la cache KV (no cuantificada en los datos disponibles).
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la serie M y 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm` (libreria oficial para MLX). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (MLX, expertos 4-bit, resto 8-bit) | 3B totales / 800M activos | no disponible | 59,1 % | 50,0 % | Apache 2.0 | Hugging Face (MLX) |
| Original 16-bit (granite-3.1-3b-a800m-instruct) | 3B totales / 800M activos | no disponible | 61,0 % | 50,1 % | Apache 2.0 | Hugging Face |
| Variante expertos 3-bit, DWQ | 3B totales / 800M activos | no disponible | 51,2 % | 47,4 % | Apache 2.0 | Hugging Face (MLX) |
| Variante con 9 de 40 expertos eliminados, DWQ | 3B totales / 800M activos | no disponible | 51,6 % | 44,0 % | Apache 2.0 | Hugging Face (MLX) |

## Limitaciones y advertencias

- Los intervalos de confianza del 95 % incluyen el cero, pero no se descarta una perdida de hasta 4,6 puntos en GSM8K respecto al original.
- Solo se evaluaron GSM8K y MMLU; no se han probado seguridad, textos largos ni idiomas distintos del ingles.
- El modelo solo soporta ingles, segun los metadatos del repositorio.
- La plantilla de chat escribe la fecha actual en el prompt (igual que el original); las pruebas se realizaron con una fecha fija, lo que puede introducir variabilidad en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en contextos largos.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base original de IBM.
- El repositorio tiene 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- La cuantizacion no elimina expertos ni reentrena, pero la perdida en tareas no evaluadas es desconocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit
- Modelo base original: https://huggingface.co/ibm-granite/granite-3.1-3b-a800m-instruct
- Variante expertos 3-bit, DWQ: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts3bit-rest8bit-DWQ
- Variante con 9 de 40 expertos eliminados, DWQ: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit-REAP9of40-DWQ
