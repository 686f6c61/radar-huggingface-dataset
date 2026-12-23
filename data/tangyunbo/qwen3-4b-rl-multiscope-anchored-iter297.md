# tangyunbo/Qwen3-4B-RL-multiscope-anchored-iter297

## Resumen

`tangyunbo/Qwen3-4B-RL-multiscope-anchored-iter297` es un checkpoint derivado de Qwen3-4B-Instruct-2507, publicado en Hugging Face por el usuario tangyunbo. La model card reproduce integramente la documentacion del modelo base de Qwen, sin anadir informacion especifica sobre el proceso de RL, el dataset de entrenamiento ni las diferencias concretas introducidas por este checkpoint (el sufijo "RL-multiscope-anchored-iter297" sugiere una iteracion de entrenamiento por refuerzo, pero no hay datos publicados al respecto).

El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y atencion GQA (32 cabezas de consulta y 8 de clave/valor), con una ventana de contexto nativa de 262.144 tokens. Opera exclusivamente en modo no-thinking: no genera bloques de etiquetas think, y no es necesario pasar `enable_thinking=False`. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, con un tamano de repositorio de 8,1 GB.

La relevancia de este checkpoint reside en la del modelo base: Qwen3-4B-Instruct-2507 presenta mejoras sustanciales frente a la version no-thinking original de Qwen3-4B en razonamiento, matematicas, codigo, uso de herramientas y alineacion con preferencias, con un rendimiento que en varios benchmarks supera a modelos de mayor tamano como Qwen3-30B-A3B en modo no-thinking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA, 36 capas, 32 cabezas Q y 8 KV |
| Parametros totales | 4,0B (3,6B sin embeddings, segun la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el modelo base admite despliegue con llama.cpp, Ollama, LMStudio, MLX-LM y KTransformers, que soportan cuantizacion) |
| Idiomas soportados | No disponibles en la metadata del checkpoint; la model card del base menciona mejoras en cobertura de conocimiento multilingue sin listar idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Arquitectura transformer causal de tipo decoder-only con 36 capas y atencion con query grouping (GQA): 32 cabezas de consulta y 8 de clave/valor, lo que reduce el coste de memoria de la cache KV durante la inferencia en contextos largos. El modelo tiene 4,0B de parametros totales, de los cuales 3,6B son no-embedding. El contexto nativo es de 262.144 tokens.

La model card del checkpoint no documenta el entrenamiento especifico de esta iteracion: no hay informacion sobre el numero de tokens, la composicion del dataset, ni si se empleo RLHF, DPO u otro metodo de refuerzo. El nombre del repositorio ("RL-multiscope-anchored-iter297") sugiere un proceso de aprendizaje por refuerzo con alguna estrategia de anclaje multi-escala en la iteracion 297, pero no hay documentacion que lo confirme. Tampoco se documenta el proceso de preentrenamiento y postentrenamiento del modelo base, mas alla de que la model card indica que paso por pretraining y post-training.

## Capacidades

- Generacion de texto en modo no-thinking: el modelo no emite bloques de etiquetas think y no requiere el parametro `enable_thinking=False`.
- Razonamiento logico y resolucion de problemas: los benchmarks del base muestran mejoras notables en ZebraLogic (80,2), AIME25 (47,4) y HMMT25 (31,0) frente a la version no-thinking original.
- Matematicas: PolyMATH de 31,1 en el base, frente a 16,6 de Qwen3-4B Non-Thinking.
- Generacion de codigo: LiveCodeBench v6 de 35,1 y MultiPL-E de 76,8 en el base.
- Tool calling y function calling: BFCL-v3 de 61,9 en el base; la model card recomienda Qwen-Agent para aprovechar las plantillas y parsers de tool calling.
- Uso agentico: TAU1-Retail de 48,7, TAU1-Airline de 32,0, TAU2-Retail de 40,4 y TAU2-Airline de 24,0 en el base.
- Comprension de contexto largo: 256K tokens segun la model card del base.
- Capacidades multilingues: mejoras en conocimiento de cola larga en varios idiomas segun la model card; MultiIF de 69,0 y MMLU-ProX de 61,6 en el base.
- Alineacion con preferencias del usuario: Arena-Hard v2 de 43,4 y Creative Writing v3 de 83,5 en el base.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar. El rendimiento en TAU1-Retail (48,7 en el base) lo hace adecuado para flujos de soporte con consulta de estado de pedidos y politicas.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling (BFCL-v3 de 61,9 en el base) y la ventana de 256K permiten pasar el repositorio relevante como contexto y generar parches o revisiones de codigo con llamadas a herramientas de test.
- Agentes de automatizacion de tareas: el modelo puede orquestar llamadas a funciones en escenarios de reserva, gestion de inventario o consulta de bases de datos, con razonamiento multi-paso. La model card recomienda Qwen-Agent para encapsular plantillas y parsers.
- Analisis de documentos largos: resumen y extraccion de informacion de contratos, informes o expedientes de hasta 256K tokens, con capacidad multilingue para documentos en varios idiomas.
- Asistente de matematicas y ciencias: con resultados de 47,4 en AIME25 y 62,0 en GPQA en el base, es util como tutor o verificador de ejercicios en entornos educativos.
- Generacion de contenido creativo y redaccion: Creative Writing v3 de 83,5 y WritingBench de 83,4 en el base indican buena calidad en tareas subjetivas y abiertas, util para marketing, guiones y borradores.
- Despliegue en entornos con recursos limitados: al ser un modelo denso de 4B, puede ejecutarse en una unica GPU de consumo con cuantizacion, lo que permite prototipado local y despliegue en edge.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base Qwen3-4B-Instruct-2507, no al checkpoint especifico de tangyunbo. No se han publicado resultados de benchmarks propios de esta iteracion.

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | - | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | - | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

Nota: los valores de Arena-Hard v2 son win rates evaluados por GPT-4.1. El checkpoint de tangyunbo no incluye tabla de benchmarks propia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica en la informacion proporcionada. Como referencia general para un modelo denso de 4B, en fp16 serian necesarios aproximadamente 8 GB solo para pesos, mas la cache KV; en cuantizacion de 4 bits, alrededor de 2,5-3 GB para pesos.
- GPU recomendadas: no disponibles. La model card del base menciona que si aparecen problemas de memoria (OOM) se reduzca la longitud de contexto a 32.768 tokens, lo que implica que el despliegue con contexto completo de 262.144 tokens requiere hardware con memoria significativa.
- GPU de consumo: no confirmado en la informacion proporcionada. Por tamano (4B), es plausible su ejecucion en GPU de consumo con cuantizacion, pero no hay datos oficiales en la ficha.
- Opciones de despliegue: sglang>=0.4.6.post1, vllm>=0.8.5, transformers (>=4.51.0, necesario para evitar el error `KeyError: 'qwen3'`), Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers, segun la model card del base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GPQA | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base del checkpoint) | 4,0B | 262.144 | 69,6 | 62,0 | 35,1 | Apache 2.0 |
| Qwen3-4B Non-Thinking | 4,0B | no disponible en la informacion | 58,0 | 41,7 | 26,4 | Apache 2.0 |
| Qwen3-30B-A3B Non-Thinking | 30B totales (MoE) | no disponible en la informacion | 69,1 | 54,8 | 29,0 | Apache 2.0 |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | 62,8 | 50,3 | 31,5 | propietaria |

El checkpoint de tangyunbo no tiene datos comparativos propios; la tabla refleja el rendimiento del modelo base frente a alternativas.

## Limitaciones y advertencias

- El checkpoint no incluye documentacion propia: no se describen el proceso de RL, los datos usados ni los cambios respecto al base, por lo que su comportamiento real en produccion no esta verificado.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en conocimiento de cola larga.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de idioma: la metadata del checkpoint no lista idiomas soportados; la model card del base solo menciona mejoras multilingues sin detallar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el checkpoint hereda la licencia del base; conviene verificar que el proceso de RL no introduzca restricciones adicionales no documentadas.
- Modo no-thinking exclusivo: el modelo no genera bloques de etiquetas think, por lo que no es adecuado para tareas que requieran trazas de razonamiento explicito.
- Contexto: aunque el contexto nativo es de 262.144 tokens, la model card advierte de posibles OOM; en despliegues con memoria limitada se recomienda reducir a 32.768 tokens.
- Descargas y likes: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- El recuento de parametros del checkpoint no esta verificado por la plataforma; el tamano del repo (8,1 GB) no debe usarse para inferir el numero de parametros ni la VRAM necesaria.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/tangyunbo/Qwen3-4B-RL-multiscope-anchored-iter297
- Modelo base Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Qwen-Agent: https://github.com/QwenLM/Qwen-Agent
- Qwen Chat: https://chat.qwen.ai
- Paper referenciado en los tags (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
