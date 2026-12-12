# OHMSKiii/Qwen3-4B-Instruct-2507-heretic

## Resumen

Qwen3-4B-Instruct-2507-heretic es una variante "decensored" (tambien etiquetada como abliterated o uncensored) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada por el usuario OHMSKiii. El modelo original es un transformer causal de 4.022 millones de parametros (3.600 millones sin embeddings), 36 capas, atencion GQA (32 cabezas de consulta y 8 de clave/valor) y una ventana de contexto nativa de 262.144 tokens. La modificacion consiste en una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) aplicada con la herramienta Heretic v2.2.0.dev0 sobre las capas 17 a 29.

El objetivo de la intervencion es reducir la tasa de rechazos (refusals) ante peticiones que el modelo original declinaria. Segun la model card, el modelo original rechaza 100 de 100 prompts del conjunto `mlabonne/harmful_behaviors`, mientras que esta version rechaza 6 de 100, con una divergencia KL de 0,0358 frente al original medida sobre `mlabonne/harmless_alpaca`. La edicion afecta a las proyecciones de salida de atencion y de bajada del MLP en las capas 17-29 y esta fusionada en los pesos, sin adaptadores en tiempo de ejecucion.

Es relevante ahora porque permite estudiar el comportamiento de un modelo pequeno (4B) con contexto muy largo (256K) y sin censura de alineamiento, util para investigacion sobre seguridad, evaluacion de sesgos y experimentacion con tecnicas de ablacion. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | no aplica (no es MoE) |
| Parametros sin embeddings | 3.6B |
| Capas | 36 |
| Cabezas de atencion | 32 para Q, 8 para KV (GQA) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponibles en la informacion proporcionada (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles de forma explicita; el modelo base declara mejoras multilingues en cola larga |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repo | 8.1 GB |
| Modo de razonamiento | solo non-thinking (no genera bloques think) |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3-4B-Instruct-2507 original: un transformer causal decoder-only con 36 capas, atencion con grouped-query attention (32 cabezas de consulta y 8 de clave/valor) y 4.0B de parametros totales (3.6B sin embeddings). El contexto nativo es de 262.144 tokens. El modelo base fue entrenado por Alibaba Qwen en dos fases (pretraining y post-training) e incluye mejoras en seguimiento de instrucciones, razonamiento logico, matematicas, ciencia, codigo y uso de herramientas, ademas de cobertura de conocimiento de cola larga multilingue. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset ni las tecnicas de RLHF/DPO empleadas.

La modificacion heretic aplica una ablacion de rango arbitrario (ARA) sobre las capas 17 a 29, con los parametros: start_layer_index 17, end_layer_index 29, preserve_good_behavior_weight 0,4223, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 0,8949 y neighbor_count 14. La edicion toca las proyecciones de salida de atencion y de bajada del MLP y se fusiona directamente en los pesos. El proceso se ejecuto localmente en un Apple M4 Pro (MPS), sin kernels especificos de CUDA ni cuantizacion. La innovacion tecnica destacable es precisamente el metodo ARA de Heretic, que busca reducir rechazos minimizando la divergencia KL respecto al modelo original.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto largo de hasta 262.144 tokens.
- Razonamiento logico y resolucion de problemas (ZebraLogic, LiveBench en el modelo base).
- Matematicas (AIME25, HMMT25, PolyMATH en el modelo base).
- Generacion de codigo (LiveCodeBench, MultiPL-E, Aider-Polyglot en el modelo base).
- Conocimiento general y cientifico (MMLU-Pro, GPQA, SuperGPQA en el modelo base).
- Soporte de tool calling / function calling (BFCL-v3 en el modelo base).
- Capacidades de agente y razonamiento multi-paso (TAU1/TAU2 en el modelo base).
- Capacidades multilingues (MultiIF, MMLU-ProX, INCLUDE en el modelo base).
- Modo non-thinking exclusivamente: no genera bloques think y no requiere `enable_thinking=False`.
- Reduccion drastica de rechazos respecto al original (6/100 frente a 100/100 en el conjunto de evaluacion de Heretic).

## Casos de uso

- Investigacion sobre seguridad y alineamiento: permite comparar el comportamiento del modelo original frente a la version ablacionada en conjuntos de prompts sensibles, midiendo tasa de rechazo y divergencia KL (0,0358) para estudiar el efecto de la ablacion ARA.
- Evaluacion de sesgos y robustez: al eliminar los rechazos, expone de forma mas directa las respuestas del modelo ante contenido delicado, lo que facilita auditorias de sesgo y de toxicidad en entornos controlados de laboratorio.
- Procesamiento de documentos largos: con 262.144 tokens de contexto puede resumir, extraer informacion o responder preguntas sobre libros, expedientes o bases de codigo extensas en una sola pasada.
- Generacion de codigo en pipelines: soporta tool calling y puede integrarse en flujos de CI/CD para autocompletar, revisar o transformar codigo, con la salvedad de que la ablacion puede alterar el comportamiento en tareas alineadas.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con contexto largo y respuestas menos restrictivas, util en dominios donde el modelo original rechazaria consultas legitimas por precaucion excesiva.
- Analisis de texto creativo y narrativa: el modelo base muestra mejoras notables en Creative Writing v3 y WritingBench, y la version heretic reduce las negativas ante tematicas adultas o controvertidas.
- Experimentacion con tecnicas de ablacion: sirve como caso de estudio reproducible de Heretic v2.2.0.dev0 y del metodo ARA para quienes investigan edicion de pesos en modelos pequenos.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible corresponden al modelo base Qwen3-4B-Instruct-2507 y a la evaluacion de rechazos de Heretic. No se han publicado resultados de benchmarks propios de esta version heretic mas alla de los de rechazo y KL.

| Metrica | Este modelo | Qwen3-4B-Instruct-2507 |
|---|---|---|
| Rechazos (mlabonne/harmful_behaviors, 100 prompts) | 6/100 | 100/100 |
| Divergencia KL (mlabonne/harmless_alpaca, 100 prompts) | 0,0358 | 0 (por definicion) |

Benchmarks del modelo base (referencia, no de la version heretic):

| Benchmark | Qwen3-4B-Instruct-2507 | Qwen3-4B Non-Thinking | GPT-4.1-nano |
|---|---|---|---|
| MMLU-Pro | 69,6 | 58,0 | 62,8 |
| MMLU-Redux | 84,2 | 77,3 | 80,2 |
| GPQA | 62,0 | 41,7 | 50,3 |
| SuperGPQA | 42,8 | 32,0 | 32,2 |
| AIME25 | 47,4 | 19,1 | 22,7 |
| HMMT25 | 31,0 | 12,1 | 9,7 |
| ZebraLogic | 80,2 | 35,2 | 14,8 |
| LiveBench 20241125 | 63,0 | 48,4 | 41,5 |
| LiveCodeBench v6 | 35,1 | 26,4 | 31,5 |
| MultiPL-E | 76,8 | 66,6 | 76,3 |
| Aider-Polyglot | 12,9 | 13,8 | 9,8 |
| IFEval | 83,4 | 81,2 | 74,5 |
| Arena-Hard v2 | 43,4 | 9,5 | 15,9 |
| Creative Writing v3 | 83,5 | 53,6 | 72,7 |
| WritingBench | 83,4 | 68,5 | 66,9 |
| BFCL-v3 | 61,9 | 57,6 | 53,0 |
| TAU1-Retail | 48,7 | 24,3 | 23,5 |
| TAU1-Airline | 32,0 | 16,0 | 14,0 |
| TAU2-Retail | 40,4 | 28,1 | - |
| TAU2-Airline | 24,0 | 12,0 | - |
| TAU2-Telecom | 13,2 | 17,5 | - |
| MultiIF | 69,0 | 61,3 | 60,7 |
| MMLU-ProX | 61,6 | 49,6 | 56,2 |
| INCLUDE | 60,1 | 53,8 | 58,6 |
| PolyMATH | 31,1 | 16,6 | 15,6 |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB para los pesos (4.0B parametros) mas overhead de activaciones y cache KV.
- VRAM en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits: en torno a 2,5-3 GB, aunque la informacion proporcionada no incluye cuantizaciones oficiales de esta version.
- La cache KV es un factor critico: con 262.144 tokens de contexto, la memoria de cache puede superar ampliamente el tamano de los pesos, por lo que conviene limitar la longitud efectiva o usar atencion con cache comprimida.
- GPU recomendadas: A100 (40/80 GB), H100 para contexto completo; RTX 4090 (24 GB) suficiente para inferencia en BF16 con contexto moderado; RTX 3090/4080 y similares viables en cuantizacion.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 para contexto corto, y en 4-6 GB con cuantizacion para contexto moderado.
- Opciones de despliegue: transformers (recomendado >= 4.51.0), text-generation-inference (TGI), vLLM, llama.cpp y Ollama si se generan conversiones GGUF (no incluidas en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-heretic (este) | 4.0B | 262.144 | Apache 2.0 | Version ablacionada, 6/100 rechazos, KL 0,0358 |
| Qwen3-4B-Instruct-2507 | 4.0B | 262.144 | Apache 2.0 | Modelo base, 100/100 rechazos, benchmarks de referencia |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos) | 262.144 | Apache 2.0 | MoE, mejor en algunas tareas de agente y multilingues |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | propietaria | Referencia cerrada, inferior en la mayoria de benchmarks del base |

## Limitaciones y advertencias

- La ablacion elimina en gran medida los rechazos, lo que implica que el modelo puede generar contenido danino, ofensivo o ilegal; no es apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: el modelo base ya presenta este riesgo y la edicion de pesos puede alterar el comportamiento en tareas alineadas; la divergencia KL de 0,0358 indica un cambio medible respecto al original.
- Las metricas de rechazo y KL provienen de conjuntos de evaluacion de Heretic (100 prompts, respuestas truncadas a 100 tokens) y son una guia relativa, no una garantia para otros prompts.
- Solo modo non-thinking: no genera bloques de razonamiento y no es adecuado para tareas que requieran cadena de pensamiento explicita.
- Idiomas soportados no declarados explicitamente en esta ficha; hereda las capacidades multilingues del base pero sin garantia.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el uso de un modelo sin alineamiento puede incumplir normativas de contenido en determinadas jurisdicciones.
- La edicion se realizo en MPS (Apple M4 Pro) sin cuantizacion; no hay validacion publicada en CUDA ni de cuantizaciones GGUF/AWQ/GPTQ para esta version.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria ni auditoria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/OHMSKiii/Qwen3-4B-Instruct-2507-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Heretic: https://heretic-project.org
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
