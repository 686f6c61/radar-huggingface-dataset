# sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit-REAP9of40-DWQ

## Resumen

Este repositorio contiene una version podada y cuantizada del modelo `ibm-granite/granite-3.1-3b-a800m-instruct` de IBM, preparada por el autor `sciencemj` para su ejecucion en Apple Silicon mediante la libreria MLX. El modelo original es un transformer con arquitectura Mixture-of-Experts (MoE) de 3.000 millones de parametros totales y 800 millones activos por token, disenado para generacion de texto y conversacion en ingles.

La modificacion aplicada elimina 9 de los 40 expertos enrutados de cada capa (288 de 1.280 en total) mediante la tecnica REAP, cuantiza los expertos restantes a 4 bits, la atencion y los embeddings a 8 bits y mantiene los routers a 16 bits, y afina las escalas de cuantizacion con DWQ. El resultado es un paquete de 1,61 GB frente a los 6,60 GB del original (-76%), pensado para reducir la huella de memoria en equipos Apple Silicon.

Es relevante porque documenta de forma transparente el coste en precision de una compresion agresiva: el autor reconoce que el modelo no alcanza su objetivo de perder como maximo un 10% en cada prueba, con caidas de 9,5 puntos en GSM8K y 6,1 puntos en MMLU respecto al original de 16 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (GraniteMoE), podado y cuantizado |
| Parametros totales | 3B en el modelo base; no disponible tras el podado y la cuantizacion |
| Parametros activos | 800M en el modelo base (por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos a 4 bits, atencion y embeddings a 8 bits, routers a 16 bits; DWQ en los expertos |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas Mixture-of-Experts: cada capa contiene 40 expertos enrutados, de los que este derivado conserva 31 tras eliminar los 9 con menor puntuacion REAP (peso del router multiplicado por el tamano de salida, sumado sobre los tokens que activaron cada experto). La seleccion se calculo sobre 1.492 preguntas del split `validation` de MMLU con el modelo de 16 bits, excluyendo las que aparecen tambien en `test`.

Tras el podado, las escalas y sesgos de cuantizacion de los expertos se ajustaron con DWQ en `mlx-lm` para acercar la distribucion de salida al original de 16 bits, usando 2.048 muestras de `allenai/tulu-3-sft-mixture`, tasa de aprendizaje 3e-6 y una sola pasada. Los pesos empaquetados, los routers y las partes a 8 bits no se modificaron durante el ajuste. El autor indica que se excluyo la fuente derivada de GSM8K del dataset y que, tras una revision posterior, se detectaron 4 preguntas de MMLU test reformuladas en las muestras de entrenamiento, con un efecto maximo de 0,01 puntos en la precision.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles mediante plantilla de chat.
- Razonamiento matematico basico y resolucion de problemas aritmeticos (evaluado en GSM8K).
- Conocimiento general y respuesta a preguntas de opcion multiple en 57 materias (evaluado en MMLU).
- Ejecucion local en Apple Silicon a traves de `mlx-lm`, sin dependencia de GPU dedicada.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles Apple Silicon: el paquete de 1,61 GB permite cargar el modelo en Mac con memoria unificada limitada y ejecutar generacion de texto sin conexion, usando `mlx_lm.load` y `mlx_lm.generate`.
- Prototipado rapido de asistentes conversacionales en ingles: la plantilla de chat del modelo base permite mantener dialogos multi-turno en entornos de desarrollo sin infraestructura de servidor.
- Evaluacion de tecnicas de compresion de MoE: el repositorio sirve como referencia reproducible de podado REAP mas cuantizacion mixta mas DWQ, con resultados comparados frente al original de 16 bits y frente a otras variantes del mismo experimento.
- Experimentos academicos sobre degradacion por cuantizacion: los datos de GSM8K y MMLU con intervalos de confianza al 95% permiten estudiar el impacto de eliminar expertos y bajar precision en modelos MoE pequenos.
- Generacion de texto en aplicaciones de escritorio para macOS: al estar en formato MLX y safetensors, se integra en herramientas nativas de Apple sin conversion adicional.
- Banco de pruebas para pipelines de evaluacion: el autor documenta el protocolo (GSM8K con generacion greedy y maximo 512 tokens, MMLU zero-shot puntuado en el primer token de respuesta), util para replicar comparativas entre variantes cuantizadas.

## Benchmarks y rendimiento

Resultados publicados por el autor frente al modelo original de 16 bits, con diferencias emparejadas sobre las mismas preguntas e intervalos de confianza al 95%:

| Benchmark | Preguntas | Original 16 bits | Este modelo | Diferencia (puntos) |
|---|---|---|---|---|
| GSM8K test | 1.319 | 61,0% | 51,6% | -9,5 (-12,2 a -6,8) |
| MMLU test, 57 materias | 14.042 | 50,1% | 44,0% | -6,1 (-6,9 a -5,3) |

Comparativa con las otras variantes del mismo experimento:

| Modelo | Pesos | GSM8K | MMLU |
|---|---|---|---|
| Original 16 bits | 6,60 GB | 61,0% | 50,1% |
| 4 bits plano (no publicado) | 1,86 GB | 47,8% | 45,7% |
| Expertos 4 bits, resto 8 bits | 2,00 GB | 59,1% | 50,0% |
| Expertos 3 bits, resto 8 bits, DWQ | 1,62 GB | 51,2% | 47,4% |
| Expertos 4 bits, resto 8 bits, 9 de 40 eliminados, DWQ (este modelo) | 1,61 GB | 51,6% | 44,0% |

## Requisitos de hardware

- El repositorio ocupa 1,6 GB, por lo que los pesos en disco rondan 1,61 GB; la VRAM o memoria unificada necesaria para inferencia sera algo superior a esa cifra mas el estado de la cache KV, cuyo valor exacto no esta disponible.
- Disenado para Apple Silicon mediante MLX; no se documentan requisitos para GPU NVIDIA ni AMD.
- Cabe en equipos consumer Apple Silicon con memoria unificada de 8 GB o superior, segun el tamano del paquete.
- Despliegue previsto con `mlx-lm` (`pip install mlx-lm` y `mlx_lm.load`); no se documentan opciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (REAP 9/40, DWQ) | 3B totales / 800M activos (base) | no disponible | 51,6% | 44,0% | Apache 2.0 | Hugging Face, formato MLX |
| Expertos 4 bits, resto 8 bits | 3B totales / 800M activos (base) | no disponible | 59,1% | 50,0% | Apache 2.0 | Hugging Face, formato MLX |
| Expertos 3 bits, resto 8 bits, DWQ | 3B totales / 800M activos (base) | no disponible | 51,2% | 47,4% | Apache 2.0 | Hugging Face, formato MLX |
| Original 16 bits (`ibm-granite/granite-3.1-3b-a800m-instruct`) | 3B totales / 800M activos | no disponible | 61,0% | 50,1% | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El autor reconoce que el modelo no cumple el objetivo del proyecto de perder como maximo un 10% por prueba: pierde un 16% en GSM8K y un 12% en MMLU respecto al original.
- La regla de ranking de expertos se eligio en parte sobre 250 preguntas de GSM8K test, por lo que el resultado en GSM8K podria estar ligeramente favorecido.
- Las preguntas de calibracion comparten formato con MMLU test, por lo que el resultado en MMLU podria no transferirse por completo a otras tareas.
- Solo se evaluaron GSM8K y MMLU; no se probaron seguridad, textos largos ni idiomas distintos del ingles.
- La plantilla de chat inserta la fecha actual en el prompt, como en el original; las pruebas usaron una fecha fija.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, aunque son inherentes a un modelo de 3B con cuantizacion agresiva.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit-REAP9of40-DWQ
- Modelo base: https://huggingface.co/ibm-granite/granite-3.1-3b-a800m-instruct
- Variante expertos 4 bits, resto 8 bits: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts4bit-rest8bit
- Variante expertos 3 bits, resto 8 bits, DWQ: https://huggingface.co/sciencemj/granite-3.1-3b-a800m-instruct-MLX-experts3bit-rest8bit-DWQ
- Dataset de ajuste DWQ: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
