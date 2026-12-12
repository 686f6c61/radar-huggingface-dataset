# premxai/ministral-3-8b-gen1ou-halo

## Resumen

Ministral-3-8B-Gen1OU-Halo es un ajuste fino de parametros completos del modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por el usuario premxai y publicado bajo licencia Apache 2.0. El modelo esta especializado en jugar partidas competitivas de Pokemon Showdown en el formato Generation 1 OverUsed (Gen 1 OU), un entorno de juego por turnos con informacion parcial, incertidumbre y un espacio de acciones amplio. Se trata, por tanto, de un modelo de proposito muy especifico orientado a la investigacion en agentes de juego, no de un modelo de uso general.

El checkpoint se ha post-entrenado con el pipeline Halo v1.3.0 sobre el dataset premxai/gen1ou-halo-think-80k, que contiene aproximadamente 80.000 ejemplos de razonamiento y accion en formato conversacional. Aunque hereda la arquitectura multimodal del modelo base (pipeline image-text-to-text), su entrenamiento y evaluacion se centran exclusivamente en la toma de decisiones de juego en texto. El modelo conserva los 8.918.026.240 parametros del base, con pesos en safetensors y un repositorio de 17,9 GB.

La relevancia de esta ficha radica en que documenta un caso de exito de ajuste fino de un modelo de 8B que supera a modelos frontier de mucho mayor tamano en una tarea acotada. Segun la model card, el modelo alcanza un 53,50% de precision en el benchmark oficial de tres semillas (n=600 turnos con Elo 1450+), frente al 15,17% del base, y gana el 79,9% de 229 partidas en un arena contra 12 LLM frontier y open-weight. Es un ejemplo claro de como el entrenamiento especializado con trazas de razonamiento puede compensar la diferencia de escala en dominios concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (mistral3), base Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8.918.026.240 (8,9B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer denso de 8,9B parametros con capacidades multimodales de imagen y texto segun el pipeline declarado. Sobre esta base se ha realizado un ajuste fino de parametros completos (full-parameter post-training) con el pipeline Halo v1.3.0 y entrenamiento distribuido FSDP2, lo que implica que se han actualizado todos los pesos del modelo y no solo adaptadores. El dataset de entrenamiento es premxai/gen1ou-halo-think-80k, compuesto por trazas de razonamiento y acciones de juego en Pokemon Showdown Gen 1 OU, con etiquetas think segun la model card.

La innovacion principal no esta en la arquitectura, que se hereda integra del base, sino en la estrategia de post-entrenamiento: el modelo aprende a emitir razonamiento intermedio antes de seleccionar la accion de cada turno, lo que se traduce en una tasa de formato estricto del 100% y una latencia media de 0,09 segundos por turno en la evaluacion oficial. La model card menciona que el modelo se uso como profesor de trazas un Gemma-3-27B-it, y que el checkpoint final supera a ese profesor en el arena de partidas (19-1). No se detalla la composicion exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Juego competitivo de Pokemon Showdown en formato Gen 1 OU: seleccion de accion por turno con razonamiento previo.
- Razonamiento multi-paso con etiquetas think para justificar la decision de cada turno.
- Cumplimiento estricto de formato de salida: 100% de formato estricto en la evaluacion oficial de tres semillas.
- Capacidades multimodales heredadas del base (pipeline image-text-to-text), aunque no se documenta su uso en el contexto de juego.
- Conversacion multi-turno dentro de una partida, manteniendo estado a lo largo de los turnos.
- No se documenta soporte de tool calling ni function calling en la model card.
- No se documenta soporte de agentes genericos fuera del dominio de juego.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes de juego por turnos: el modelo sirve como referencia reproducible para estudiar como el ajuste fino con trazas de razonamiento mejora la toma de decisiones en entornos de informacion parcial, usando el script de evaluacion incluido.
- Benchmark de comparacion de LLM en dominios acotados: permite medir si modelos frontier de mayor tamano realmente superan a un 8B especializado en una tarea concreta, como muestra el arena de 229 partidas de la model card.
- Generacion de datos sinteticos de juego: las trazas de razonamiento del modelo pueden usarse para ampliar datasets de entrenamiento de otros agentes en Gen 1 OU.
- Educacion y divulgacion sobre IA aplicada a juegos: el modelo puede integrarse en demos interactivas de Pokemon Showdown para explicar estrategias turno a turno con justificacion textual.
- Estudio de eficiencia en inferencia: con 0,09 s por turno en una H100, es un caso practico para analizar latencia y throughput en despliegues de agentes de bajo coste.
- Base para ajustes finos en otros formatos o generaciones de Pokemon: la receta Halo v1.3.0 y el dataset publicado permiten replicar el proceso en Smogon OU de otras generaciones.
- Evaluacion de robustez frente a modelos con busqueda en tiempo de test: el arena documenta enfrentamientos contra modelos que gastan 11-17 s por turno, util para estudiar el equilibrio entre coste y rendimiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (no verificados de forma independiente):

| Benchmark | Modelo | Resultado |
|---|---|---|
| Precision oficial 3 semillas (n=600, Elo 1450+) | Ministral-3-8B base | 15,17% ± 3,40% (58,2% formato estricto, 102,6 s) |
| Precision oficial 3 semillas (n=600, Elo 1450+) | Ministral-3-8B-Gen1OU-Halo (sft80k) | 53,50% ± 1,32% (100,0% formato estricto, 52,8 s; 0,09 s/turno) |
| Suite live de 140 partidas | sft80k | 75,0% (105W-34L-1T) |
| Suite live vs. MaxBasePower | sft80k | 87,5% (35-5) |
| Suite live vs. SimpleHeuristics | sft80k | 77,5% (31-9) |
| Suite live vs. Gen1Heuristics | sft80k | 67,5% (27-13) |
| Suite live vs. Gemini 3 Flash | sft80k | 60,0% (12-7-1) |
| Arena 229 partidas vs. 12 LLM | sft80k | 79,9% (183W-44L-2T) |
| Arena vs. claude-fable-5.2 | sft80k | 100,0% (10-0) |
| Arena vs. claude-opus-5.5 | sft80k | 90,0% (9-1) |
| Arena vs. Hermes-4-405B | sft80k | 100,0% (20-0) |
| Arena vs. Qwen3-30B-A3B | sft80k | 100,0% (20-0) |
| Arena vs. gemma-3-27b-it | sft80k | 95,0% (19-1) |
| Arena vs. gpt-4.1-mini | sft80k | 95,0% (19-1) |
| Arena vs. DeepSeek-V3-0324 (671B MoE) | sft80k | 90,0% (18-2) |
| Arena vs. Ministral-3-8B base | sft80k | 90,0% (18-2) |
| Arena vs. DeepSeek-V4-Pro-0813 | sft80k | 80,0% (8-2) |
| Arena vs. gemini-3-flash-preview | sft80k | 65,0% (39-19-2) |
| Arena vs. gemini-4-neon | sft80k | 22,2% (2-7) |
| Arena vs. gpt-6.2-sol | sft80k | 10,0% (1-9) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para ejecucion comoda.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos; en 4 bits, en torno a 5-6 GB, aunque no se publican GGUF oficiales en el repositorio.
- GPU recomendadas: H100 (usada en la evaluacion oficial, 1x H100 con batch 32), A100 40/80 GB; en consumer, RTX 4090 (24 GB) es suficiente para BF16 con margen limitado.
- Cabe en GPU consumer: si, en RTX 4090 y RTX 3090 en BF16; en GPUs de 16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI como alternativas compatibles con safetensors; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: 0,09 s por turno y 52,8 s para la evaluacion completa de 600 turnos en 1x H100 con batch 32, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Gen 1 OU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B-Gen1OU-Halo | 8,9B | No disponible | 53,50% precision oficial; 79,9% arena | Apache 2.0 | Hugging Face |
| Ministral-3-8B-Instruct-2512 (base) | 8,9B | No disponible | 15,17% precision oficial | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B | 30B (MoE) | No disponible | 0-20 en arena contra el modelo | No disponible | Hugging Face |
| Hermes-4-405B | 405B | No disponible | 0-20 en arena contra el modelo | No disponible | Hugging Face |
| gemma-3-27b-it | 27B | No disponible | 1-19 en arena contra el modelo | No disponible | Hugging Face |

La comparativa se limita al dominio de Pokemon Gen 1 OU, unico en el que se han publicado resultados. En tareas generales de lenguaje no hay datos que permitan comparar este checkpoint con los modelos citados.

## Limitaciones y advertencias

- Especializacion extrema: el modelo esta entrenado para Gen 1 OU de Pokemon Showdown; su rendimiento fuera de ese dominio no esta documentado y probablemente sea inferior al del base.
- Sesgos conocidos: no documentados en la model card; al entrenarse sobre trazas de un dominio acotado, puede heredar sesgos estrategicos del dataset y del profesor Gemma-3-27B-it.
- Riesgo de alucinacion: el razonamiento previo a la accion puede contener justificaciones incorrectas aunque la accion sea valida; no se ha evaluado la fidelidad del razonamiento.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset pueden tener condiciones adicionales que conviene revisar antes de explotarlo en produccion.
- Resultados no verificados de forma independiente: todas las cifras provienen de la model card del autor y de su propio script de evaluacion.
- Rendimiento inferior frente a modelos con busqueda en tiempo de test: 22,2% contra gemini-4-neon y 10,0% contra gpt-6.2-sol, que gastan 11-17 s por turno frente a los 0,09 s del modelo.
- Sin datos de despliegue en produccion: no se documentan cuantizaciones oficiales, ni soporte de llama.cpp/Ollama, ni pruebas de carga fuera del entorno de evaluacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/premxai/ministral-3-8b-gen1ou-halo
- Dataset de entrenamiento: https://huggingface.co/datasets/premxai/gen1ou-halo-think-80k
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Repositorio del autor: https://huggingface.co/premxai
