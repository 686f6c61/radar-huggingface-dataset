# open-athena/Grug-67B-A2B-Antidoom-RLVR1-Reference-KL-Step20-2026.10.04

## Resumen

Grug-67B-A2B-Antidoom-RLVR1-Reference-KL-Step20-2026.10.04 es un checkpoint de investigacion publicado por open-athena dentro de la campana "Snowball" de entrenamiento con RLVR (Reinforcement Learning with Verifiable Rewards) sobre dominios amplios. Se trata de la exportacion a Hugging Face del paso 20 del optimizador de la rama "Antidoom RLVR1 reference/KL", que arranco un nuevo calendario de entrenamiento partiendo de la politica publica del paso 12 y reanudando desde su propio checkpoint del paso 4 tras correcciones operativas.

El modelo es un Mixture of Experts (MoE) de 67.078.882.816 parametros totales con 2B de parametros activos (sufijo A2B), construido sobre la arquitectura "snowball" y entrenado con transformers. La relevancia de esta publicacion es metodologica: documenta de forma transparente un ciclo de RL con verificador, incluyendo la configuracion exacta de hardware (80 GPU H100 para politica y 48 H100 para inferencia), la ventana de peticion total de 102.400 tokens y hasta 49.152 tokens generados por turno.

El checkpoint se selecciono por tener el mejor pass@1 completado de su rama en el momento de la exportacion: 42/100 sobre un holdout de 100 prompts reutilizado, con una puntuacion media normalizada del verificador de 0,4465. El autor declara explicitamente que no se reclama ningun resultado de benchmark independiente y que es un artefacto de investigacion no evaluado formalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre base transformer, familia "snowball" |
| Parametros totales | 67.078.882.816 (67B) |
| Parametros activos | 2B (sufijo A2B) |
| Longitud de contexto | no disponible (ventana de peticion de entrenamiento de 102.400 tokens, no equivale al contexto de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 134,2 GB |
| Descargas | 59 |
| Fecha de creacion | 2026-10-04 |
| Ultima actualizacion | 2026-10-20 |

## Arquitectura y entrenamiento

El modelo es un MoE de 67B parametros totales con 2B activos por token, lo que implica un ratio de activacion de aproximadamente el 3 por ciento. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la composicion exacta de las capas, mas alla de etiquetarlo como "snowball" y "moe". Los metadatos de arquitectura compatibles se tomaron del modelo SFT Datakit del 21 de septiembre, ya que la exportacion regional antigua del paso 45 de Antidoom no estaba disponible; los pesos completos de politica proceden del checkpoint del paso 20.

El entrenamiento es un ciclo de RLVR con verificador sobre dominios amplios. La rama "reference/KL" usa una referencia congelada colocada junto al modelo de politica y un coeficiente de perdida KL de 0,01. La perdida de politica emplea reduccion por media de secuencia y un coeficiente de entropia de 0,001. La infraestructura fue de 80 GPU H100 para la politica y 48 GPU H100 para inferencia, con una ventana de peticion total de 102.400 tokens y hasta 49.152 tokens generados por turno. El checkpoint de origen es un checkpoint distribuido verificado de 91 objetos y 80 shards, exportado estrictamente por el MarinSkyRL checkpoint exporter tras cargar la politica guardada.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` y la pipeline `text-generation`.
- Razonamiento multi-paso orientado a tareas con verificador, derivado del entrenamiento RLVR.
- Entrenamiento con recompensas verificables en dominios amplios ("broad-domain"), lo que sugiere cobertura de tareas de matematicas, codigo y razonamiento formal, aunque la model card no desglosa dominios.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible de forma explicita; el formato de turnos con hasta 49.152 tokens generados es compatible con flujos multi-turno largos.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Investigacion en RLVR: el checkpoint sirve como punto de partida o referencia para reproducir la rama "reference/KL" y comparar la evolucion del pass@1 entre pasos del optimizador (paso 4: 35/100; paso 20: 42/100; pasos 22-30: 33-37/100).
- Estudio de estabilidad del entrenamiento RL: la publicacion documenta el fenomeno "antidoom" y la reanudacion desde el paso 4 tras correcciones operativas, util para analizar colapsos y recuperaciones en ciclos RL a gran escala.
- Generacion de texto conversacional en entornos de laboratorio: la pipeline `text-generation` y el tag `conversational` permiten desplegarlo con transformers para experimentos de dialogo multi-turno.
- Analisis de politicas con KL: al usar una referencia congelada con coeficiente 0,01, es adecuado para estudiar el equilibrio entre exploracion y deriva respecto a la politica base en tareas con verificador.
- Evaluacion comparativa de checkpoints intermedios: el holdout de 100 prompts reutilizado permite medir pass@1 y puntuacion normalizada del verificador para trazar curvas de aprendizaje.
- Reproduccion de infraestructura distribuida: la configuracion de 80 H100 de politica y 48 H100 de inferencia, junto con la ventana de 102.400 tokens, sirve como referencia para montar pipelines RLVR a gran escala.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| pass@1 completado (holdout de 100 prompts) | 42/100 |
| Puntuacion media normalizada del verificador | 0,4465 |
| pass@1 del paso 4 reanudado | 35/100 |
| pass@1 de los pasos 22 a 30 | 33/100 a 37/100 |

No se han publicado resultados de benchmarks independientes (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor indica explicitamente que el holdout selecciono el checkpoint y que no se reclama ningun resultado de benchmark independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16/FP16): aproximadamente 134 GB solo para pesos, mas overhead de activaciones y cache KV; requiere multiples GPU.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 67 GB, viable en una unica GPU de 80 GB (A100 80GB, H100 80GB) con margen limitado.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 34 GB, cabe en una RTX 4090 (24 GB) solo con offloading parcial o en GPUs de 48 GB como A6000 o L40S; no cabe en consumer de 24 GB sin descarga a CPU.
- GPU recomendadas: H100 80GB o A100 80GB para inferencia en BF16 con tensor parallelism; el entrenamiento original uso 80 H100 para politica y 48 H100 para inferencia.
- Despliegue: transformers es la libreria declarada; el tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Con 2B parametros activos por token, el coste computacional por token es bajo en comparacion con un denso de 67B, pero el coste de memoria es el de un modelo de 67B.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Grug-67B-A2B-Antidoom-RLVR1-Reference-KL-Step20 | 67B | 2B | no disponible | openmdw-1.1 | Hugging Face (59 descargas) |
| Grug-67B-A2B-Antidoom-RLVR1-Step12-2026.10.02 | 67B | 2B | no disponible | no disponible | Hugging Face (referencia publica citada) |
| Modelo SFT Datakit del 21 de septiembre | no disponible | no disponible | no disponible | no disponible | Referenciado como fuente de metadatos de arquitectura |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara que el modelo no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; su uso en produccion es bajo responsabilidad del usuario.
- Sin benchmark independiente: el unico dato de rendimiento es un pass@1 de 42/100 sobre un holdout de 100 prompts reutilizado, seleccionado a proposito por ser el mejor de la rama, lo que introduce sesgo de seleccion.
- Idiomas no declarados: no hay informacion sobre cobertura linguistica, por lo que no se puede garantizar calidad fuera del idioma o idiomas de entrenamiento.
- Contexto de inferencia no especificado: la ventana de 102.400 tokens corresponde a la peticion total de entrenamiento, no necesariamente al contexto maximo desplegable.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a un modelo de lenguaje sin evaluacion formal.
- Sesgos: no documentados en la model card.
- Licencia openmdw-1.1: los terminos exactos de uso comercial no se detallan en la informacion proporcionada; conviene revisar el texto completo de la licencia antes de un uso productivo.
- Pesos de 134,2 GB: el despliegue requiere infraestructura multi-GPU o cuantizacion agresiva, lo que puede degradar la calidad de forma no medida.
- Metadatos de arquitectura tomados de un modelo SFT distinto (Datakit del 21 de septiembre) por indisponibilidad de la exportacion original, lo que podria introducir discrepancias menores en la configuracion declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Grug-67B-A2B-Antidoom-RLVR1-Reference-KL-Step20-2026.10.04
- Checkpoint de referencia del paso 12: https://huggingface.co/open-athena/Grug-67B-A2B-Antidoom-RLVR1-Step12-2026.10.02
- Archivo publico de la campana (dataset): https://huggingface.co/datasets/open-athena/snowball-broad-domain-rlvr-campaign-2026/tree/main/runs/antidoom-rlvr1-v4-reference-kl
- Registro de entrenamiento en W&B: https://wandb.ai/nyu-dice-lab/snowball-ultra-rlvr/runs/fpw62eom
