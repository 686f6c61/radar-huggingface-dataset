# smoothovalrock/Xing4.1-Flash-285B-A17B-Plato-v1-Heretic-Uncensored-GGUF

## Resumen

Xing 4.1 Flash (285B-A17B) Plato v1.1 es una suite de cuantizaciones GGUF publicada por el usuario smoothovalrock sobre el modelo base XingChen-AGI/Xing4.1-Flash, un transformer de mezcla de expertos (MoE) con 285.000 millones de parametros totales y 17.000 millones activos por token. La ficha corresponde a la variante "Heretic Uncensored", una recalibracion bilingue (ingles y chino) orientada a eliminar los mecanismos de rechazo del modelo original mediante tecnicas de abliteracion sobre pesos densos.

El modelo conserva la arquitectura nativa del base (identificador `glm-dsa`) y anade soporte para decodificacion especulativa mediante un bloque NextN/MTP en la capa 45, ademas de una ventana de contexto nativa de 1 millon de tokens segun la model card. El autor declara compatibilidad con `llama.cpp` sin parches, con una divergencia de KL de 3,9e-7 nats respecto al modelo PyTorch oficial, y publica cuatro niveles de cuantizacion UD-IQ que cubren desde GPUs de consumo de 16-24 GB hasta configuraciones de 192-256 GB de memoria unificada. Es relevante para desarrolladores que quieran ejecutar un MoE de gran escala en hardware local con contexto largo y sin filtros de contenido, manteniendo el tronco denso de atencion y expertos compartidos en Q8_0.

La licencia declarada es `mitnc-1.0` (categoria "other"), mientras que el modelo base se publica bajo Apache-2.0, lo que introduce una discrepancia que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con identificador `glm-dsa`; bloque NextN/MTP en capa 45 para decodificacion especulativa |
| Parametros totales | 285.000 millones (segun nombre del modelo y model card) |
| Parametros activos | 17.000 millones (MoE) |
| Longitud de contexto | 1 millon de tokens nativa (segun la model card); el autor recomienda `-c 32768` o `-c 65536` en los ejemplos de despliegue |
| Tipos de cuantizacion | UD-IQ1_S (61,98 GiB), UD-IQ2_XXS (77,61 GiB), UD-Q3_K_XL (120,78 GiB), cuarto nivel de 163,5 GiB; tronco denso de atencion y expertos compartidos en Q8_0 en todos los niveles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | mitnc-1.0 (etiquetada como "other"); modelo base Apache-2.0 |
| Formato de pesos | GGUF (5 shards por nivel de cuantizacion) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento disperso: 285.000 millones de parametros totales y 17.000 millones activos por token. La model card indica que la arquitectura usa mecanismos DSA (atención dispersa) y extension de contexto mediante YaRN, con un bloque NextN/MTP en la capa 45 que permite decodificacion especulativa multipalabra integrada en `llama.cpp` mediante el flag `--mtp`. Los pesos densos correspondientes a atencion, capa de entrada y expertos compartidos se mantienen en Q8_0 en todos los niveles de cuantizacion, mientras que los 46 niveles de expertos enrutados se cuantizan con matrices de importancia (imatrix) bilingues.

La variante Plato v1.1 aplica una recalibracion "CleanHeretic" sobre el modelo base que modifica 63 matrices (expertos compartidos densos y matrices de salida de capas intermedias) mediante una tecnica de subespacio ortogonal definida por los terminos `deccp` y `TC260`, junto con una "restriccion de espacio nulo de ingenieria benigna de 26 dimensiones" segun el autor. La model card afirma que los 10.752 pesos de expertos enrutados no se tocan en esta recalibracion. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si el modelo base recibio RLHF, DPO u otro metodo de alineamiento.

## Capacidades

- Generacion de texto bilingue en ingles y chino con ventana de contexto declarada de hasta 1 millon de tokens.
- Programacion agentica ("agentic-coding" segun las etiquetas del repositorio).
- Decodificacion especulativa nativa mediante bloque MTP en la capa 45, que puede acelerar la generacion multipalabra.
- Ejecucion en `llama.cpp` sin parches sobre arquitectura `glm-dsa`.
- Modo "no censurado": la recalibracion abliterada elimina los mecanismos de rechazo del modelo base, lo que permite respuestas sobre temas que el original rechazaria.
- Cache de expertos en tres niveles (VRAM, RAM y NVMe) mediante el flag `--moe-cache-fit`, que habilita ejecutar modelos MoE de gran tamano en hardware con memoria limitada.
- No se declara soporte explicito de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Asistente de programacion en local: con 17.000 millones de parametros activos y cuantizacion UD-IQ2_XXS, el modelo puede ejecutarse en una estacion con 24 GB de GPU y 96 GB de RAM, sirviendo como asistente de autocompletado y generacion de codigo sobre proyectos privados sin salida a la nube.
- Analisis de documentacion tecnica extensa: la ventana declarada de 1 millon de tokens permite cargar repositorios completos, manuales o codebases extensos en el contexto; en la practica el autor sugiere `-c 65536` con el nivel UD-IQ2_XXS, un compromiso razonable para la mayoria de cargas.
- Pipelines de investigacion en seguridad de IA: la variante abliterada se presta a estudios comparativos sobre sesgos, rechazo y alineacion entre el modelo base y su version "uncensored", con la ventaja de que la divergencia KL es de 3,9e-7 nats, muy proxima al original.
- Generacion bilingue ingles-chino: tareas de traduccion, redaccion o resumen en ambos idiomas, aprovechando que la cuantizacion se ha calibrado con matrices de importancia especificas para los dos idiomas.
- Despliegue en Mac Studio o Strix Halo con 128-192 GB de memoria unificada: el nivel UD-Q3_K_XL (120,78 GiB) y el nivel superior (163,5 GiB) permiten ejecutar el modelo completo en hardware de escritorio sin GPU dedicada.
- Servidor local en produccion con cache de expertos en NVMe: `--moe-cache-fit` permite ejecutar modelos de 285.000 millones de parametros en equipos con 16-24 GB de GPU y 32-64 GB de RAM, cargando expertos desde disco bajo demanda, adecuado para entornos con baja concurrencia.

## Benchmarks y rendimiento

La model card menciona un Indice de Artificial Analysis de 33 para el modelo base, pero no se desglosan resultados por bench (MMLU, HumanEval, GSM8K, etc.) ni se aportan comparaciones detalladas en la informacion disponible.

| Benchmark | Resultado | Fuente |
|---|---|---|
| Artificial Analysis Index | 33 | Model card (modelo base) |
| KL vs PyTorch oficial | 3,9e-7 nats | Model card (cuantizacion) |

No se han publicado resultados de benchmarks desglosados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- UD-IQ1_S (61,98 GiB, 5 shards): GPU de 16-24 GB junto con 32-64 GB de RAM. Ejemplo de la model card: `llama-server -hf ...:UD-IQ1_S --moe-cache-fit --mtp --jinja -c 32768`.
- UD-IQ2_XXS (77,61 GiB, 5 shards): configuracion recomendada para GPU de 24 GB con 64-96 GB de RAM o Mac de 96 GB de memoria unificada. `-c 65536` es el contexto sugerido.
- UD-Q3_K_XL (120,78 GiB, 5 shards): 128 GB en AMD Strix Halo, MacBook Pro M-Max o estaciones de trabajo.
- Cuarto nivel (163,5 GiB): Mac Studio de 192-256 GB o configuracion de doble GPU.
- La cuantizacion UD-IQ1_S cabe tecnicamente en una GPU de consumo de 24 GB (RTX 4090, RTX 3090) si se combina con RAM suficiente para los expertos descargados de GPU.
- Despliegue: `llama.cpp` stock (`llama-server`), sin parches C++. Compatible con `--moe-cache-fit` y `--mtp`.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion especulativa con MTP deberia reducir la latencia por token respecto a la decodificacion autorregresiva clasica, pero el autor no aporta cifras medidas.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada para modelos equivalentes en tamano (MoE de ~300B con ~17B activos) o en proposito (uncensored / abliterated). La unica referencia directa es el propio modelo base.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xing4.1-Flash-285B-A17B-Plato-v1-Heretic-Uncensored (GGUF) | 285B totales / 17B activos | 1M (declarado) | mitnc-1.0 | Hugging Face (este repo) |
| XingChen-AGI/Xing4.1-Flash | 285B totales / 17B activos | 1M (declarado) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La variante "uncensored" / abliterated elimina los mecanismos de rechazo del modelo base; puede producir contenido que el modelo original bloquearia, con riesgo en despliegues orientados al publico general.
- La licencia `mitnc-1.0` ("other") no coincide con la Apache-2.0 del modelo base; el autor debe aclarar la relacion entre ambas antes de uso comercial.
- El identificador de arquitectura `glm-dsa` y la decodificacion especulativa MTP pueden requerir versiones recientes de `llama.cpp`; la model card no especifica versiones minimas exactas.
- La ventana declarada de 1 millon de tokens es del modelo base; en los ejemplos de despliegue del autor se recomiendan 32.768 o 65.536 tokens, y las cuantizaciones de menor precision (UD-IQ1_S, UD-IQ2_XXS) pueden degradar la calidad en contextos muy largos.
- El modelo solo declara soporte para ingles y chino; no se garantiza un rendimiento solido en otros idiomas.
- El recuento de parametros no esta verificado por el repositorio (el autor lo indica explicitamente en la seccion de informacion del propio Hub).
- La recalibracion Heretic introduce cambios en pesos densos (63 matrices) que pueden afectar a tareas alejadas del dominio de entrenamiento; conviene validar sobre el caso de uso concreto antes de sustituir el modelo base.
- No se declara soporte explicito de tool calling ni de agentes multi-paso fuera de la etiqueta "agentic-coding", sin evidencia medida en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Xing4.1-Flash-285B-A17B-Plato-v1-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/XingChen-AGI/Xing4.1-Flash
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
