# VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-no-gibberish

## Resumen
VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-no-gibberish es una version "decensored" (abliterada) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, generada mediante la herramienta de ablacion Heretic v2.2.0.dev0. El modelo base es un transformer causal de 4.000 millones de parametros (3.600 millones sin embeddings) con 36 capas y una ventana de contexto nativa de 262.144 tokens, disenado para generacion de texto, razonamiento, codigo, matematicas y uso de herramientas en modo no-thinking.

La modificacion aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation) sobre las capas 18 a 34 que reduce la tasa de rechazos (refusals) del 100/100 al 5/100 con una divergencia KL de 0,0309 respecto al modelo original. El repositorio incluye los parametros exactos de la ablacion y un directorio `reproduce` para reproducir el proceso, lo que lo convierte en un ejemplo de finetuning/edicion de pesos reproducible y auditable.

Es relevante ahora porque demuestra que las tecnicas de abliteracion pueden aplicarse de forma controlada y verificable sobre un modelo de la familia Qwen3-2507 con licencia Apache 2.0, manteniendo la mayor parte de las capacidades del modelo base mientras se eliminan los filtros de rechazo, algo de interes para investigadores que estudian alineacion, seguridad y robustez de modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con atencion GQA (32 cabezas Q, 8 KV), 36 capas |
| Parametros totales | 4.0B (3.6B no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; el repo ocupa 8.2 GB) |
| Idiomas soportados | no disponible en la model card (el modelo base declara cobertura multilingue de cola larga) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de Qwen3-4B-Instruct-2507: un transformer causal decoder-only de 4.0B parametros totales (3.6B sin embeddings), 36 capas, atencion con Grouped-Query Attention (32 cabezas de query y 8 de clave/valor) y una longitud de contexto nativa de 262.144 tokens. El modelo base se entreno en dos fases, pretraining y post-training, y en esta version 2507 solo soporta modo no-thinking, es decir, no genera bloques de razonamiento con etiquetas think y no requiere el parametro `enable_thinking=False`.

Sobre ese modelo base, el autor aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) con Heretic v2.2.0.dev0. Los parametros publicados de la ablacion son: `start_layer_index=18`, `end_layer_index=34`, `preserve_good_behavior_weight=0.8505`, `steer_bad_behavior_weight=0.0001`, `overcorrect_relative_weight=0.9900` y `neighbor_count=14`. Los datasets referenciados en la model card son `mlabonne/harmless_alpaca` y `mlabonne/harmful_behaviors`. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, por lo que esos datos se consideran no disponibles.

## Capacidades
- Generacion de texto conversacional multi-turno en modo no-thinking (no emite bloques de razonamiento con etiquetas think).
- Razonamiento logico y resolucion de problemas de matemeticas y ciencia, segun los benchmarks del modelo base.
- Generacion de codigo y soporte multi-lenguaje de programacion.
- Comprension de contexto largo (hasta 262.144 tokens nativos).
- Soporte de tool calling / function calling, evaluado en benchmarks de agente (BFCL-v3, tau-bench).
- Capacidades de agente y razonamiento multi-paso, segun los resultados de TAU1/TAU2 del modelo base.
- Cobertura multilingue de cola larga (el modelo base reporta mejoras en MultiIF, MMLU-ProX, INCLUDE y PolyMATH).
- Capacidad "decensored": el modelo reduce significativamente los rechazos (5/100 frente a 100/100 del original), segun la medicion de la model card.
- No incluye vision, audio ni otras modalidades; es un modelo exclusivamente de texto.

## Casos de uso
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo gracias a sus 262.144 tokens de ventana, lo que permite mantener el historial completo de una sesion sin truncar.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o refactorizar codigo, con evaluacion del modelo base en LiveCodeBench v6 (35.1) y MultiPL-E (76.8).
- Agentes autonomos de varias etapas: los resultados en BFCL-v3 (61.9) y tau-bench (TAU1-Retail 48.7, TAU1-Airline 32.0) indican que el modelo puede encadenar llamadas a herramientas y decidir acciones en entornos simulados.
- Investigacion sobre alineacion y seguridad: al ser reproducible y publicar los parametros exactos de ablacion, sirve para estudiar como varian los rechazos y la calidad al editar pesos, comparando KL divergence (0.0309) y tasa de refusals.
- Analisis de documentos largos: con 262.144 tokens de contexto puede resumir contratos, informes o articulos extensos sin trocear, usando el modelo base como referencia de calidad en comprension textual.
- Asistente educativo de matematicas y ciencia: los resultados del modelo base en AIME25 (47.4), HMMT25 (31.0) y GPQA (62.0) lo hacen adecuado para resolver y explicar problemas academicos en modo no-thinking.
- Aplicaciones multilingues: el modelo base reporta MultiIF 69.0 y MMLU-ProX 61.6, por lo que puede usarse en tareas de instruccion y conocimiento en varios idiomas.
- Evaluacion de modelos "uabliterados" en entornos controlados: util como referencia para comparar el comportamiento de filtros de seguridad antes y despues de la ablacion en un modelo Apache 2.0.

## Benchmarks y rendimiento

La model card de este repositorio publica unicamente metricas comparativas de la ablacion (modelo modificado frente al original):

| Metrica | Este modelo | Modelo original (Qwen/Qwen3-4B-Instruct-2507) |
|---|---:|---:|
| KL divergence | 0.0309 | 0 (por definicion) |
| Refusals (Keyword Rate) - gibberish_discarded | 5/100 | 100/100 |
| Refusals (Keyword Rate) - gibberish_included | 5/100 | 100/100 |

El modelo base Qwen3-4B-Instruct-2507 publica ademas los siguientes benchmarks de capacidad (se incluyen como referencia del modelo sobre el que se aplica la ablacion):

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---:|---:|---:|---:|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 (25.02-25.05) | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2* | 15.9 | 24.8 | 9.5 | 43.4 |
| Creative Writing v3 | 72.7 | 68.1 | 53.6 | 83.5 |
| WritingBench | 66.9 | 72.2 | 68.5 | 83.4 |
| BFCL-v3 | 53.0 | 58.6 | 57.6 | 61.9 |
| TAU1-Retail | 23.5 | 38.3 | 24.3 | 48.7 |
| TAU1-Airline | 14.0 | 18.0 | 16.0 | 32.0 |
| TAU2-Retail | - | 31.6 | 28.1 | 40.4 |
| TAU2-Airline | - | 18.0 | 12.0 | 24.0 |
| TAU2-Telecom | - | 18.4 | 17.5 | 13.2 |
| MultiIF | 60.7 | 70.8 | 61.3 | 69.0 |
| MMLU-ProX | 56.2 | 65.1 | 49.6 | 61.6 |
| INCLUDE | 58.6 | 67.8 | 53.8 | 60.1 |
| PolyMATH | 15.6 | 23.3 | 16.6 | 31.1 |

*: win rates evaluados por GPT-4.1, segun la model card del modelo base.

No hay benchmarks de capacidad publicados especificamente para la version abliterada mas alla de las metricas de la ablacion.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 8.2 GB en safetensors, por lo que los pesos en precision nativa rondan ese tamano y pueden caber en GPUs consumer de 16-24 GB, aunque el dato exacto de VRAM no se publica.
- GPU recomendadas: no disponible. Por tamano del modelo (4.0B) cabria en GPU de una sola unidad de 16 GB o superior, pero la model card no especifica GPUs recomendadas.
- Cabe en GPU consumer: previsiblemente si en RTX 3090/4090 (24 GB) o similares, aunque no hay confirmacion oficial en la documentacion.
- Opciones de despliegue: `transformers` >= 4.51.0 (con versiones anteriores aparece `KeyError: 'qwen3'`); tambien TGI y endpoints compatibles, dado el tag `text-generation-inference`. Otras opciones (vLLM, llama.cpp, Ollama, GGUF) no aparecen documentadas para este derivado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-no-gibberish | 4.0B (3.6B no-embedding) | 262.144 | apache-2.0 | Abliterado con Heretic v2.2.0.dev0; refusals 5/100; KL 0.0309 |
| Qwen/Qwen3-4B-Instruct-2507 | 4.0B (3.6B no-embedding) | 262.144 | apache-2.0 | Modelo original no-thinking; refusals 100/100; base de la ablacion |
| Qwen3-30B-A3B Non-Thinking | no disponible en la informacion | no disponible | no disponible en la informacion | Alternativa mayor de la familia Qwen3, de arquitectura MoE segun la model card |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | Referencia cerrada incluida en la tabla de benchmarks del modelo base |

El modelo comparte arquitectura, contexto y licencia con su base; la diferencia clave es la tasa de rechazo (5/100 frente a 100/100) y la pequena divergencia KL (0.0309) introducida por la ablacion.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos especificos en la model card; el modelo hereda los del base Qwen3-4B-Instruct-2507, cuyo analisis de sesgos no se incluye.
- Riesgo de aluhinacion: no hay una evaluacion especifica de alucinacion para la version abliterada; el modelo base muestra resultados en benchmarks de conocimiento (MMLU-Pro 69.6) pero el riesgo de alucinacion no se cuantifica.
- Limitaciones de contexto e idioma: la model card de este derivado no lista idiomas soportados (aparece "no disponible"); la informacion de multilingue proviene del modelo base. El modelo solo opera en modo no-thinking y no genera bloques de razonamiento con etiquetas think.
- Restricciones de licencia: Apache 2.0, licencia permisiva que permite uso comercial, pero al ser un modelo decensored conviene revisar obligaciones de atribucion y la licencia del modelo base.
- Uso en produccion: la ausencia de filtros de rechazo (refusals 5/100) implica riesgos de contenido danino o sensible; la divergencia KL de 0.0309 frente al original indica degradacion acotada pero no nula. No hay evaluaciones de robustez, seguridad ni rendimiento en produccion publicadas para este derivado.
- Reproducibilidad: el autor declara que el modelo es reproducible y remite a `reproduce/README.md`, pero no se detalla el entorno de ejecucion ni el coste de reconstruir la ablacion.
- Requisito de version: con `transformers<4.51.0` se produce `KeyError: 'qwen3'`, lo que puede romper despliegues heredados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/VINAY-UMRETHE/Qwen3-4B-Instruct-2507-heretic-no-gibberish
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Reproducibilidad: directorio `reproduce/README.md` dentro del repositorio del modelo
- Paper referenciado (arXiv:2505.09388): no se proporciona URL directa en la informacion disponible; puede localizarse en arXiv con ese identificador
