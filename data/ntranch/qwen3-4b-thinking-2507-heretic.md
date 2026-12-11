# NTRanch/Qwen3-4B-Thinking-2507-heretic

## Resumen

Qwen3-4B-Thinking-2507-heretic es una variante "abliterada" (decensurada) del modelo Qwen/Qwen3-4B-Thinking-2507, publicada por heretic-org y replicada en el repositorio NTRanch. La modificacion se realizo con la herramienta Heretic v1.2.0, que aplica tecnicas de abliteration (ablacion de direcciones de rechazo en los pesos) para reducir la tasa de negativas del modelo ante peticiones que el modelo original rechazaria. El modelo base es un transformer causal de 4.022 millones de parametros (3,6B no-embedding) desarrollado por Alibaba Qwen, especializado en razonamiento extendido con modo "thinking" unico.

El modelo hereda del original una ventana de contexto nativa de 262.144 tokens, 36 capas y atencion GQA con 32 cabezas de consulta y 8 de clave/valor. Su proposito es ofrecer capacidades de razonamiento, matematicas, codigo y uso de herramientas con un filtro de rechazo drasticamente reducido: segun la model card, las negativas caen de 99/100 en el original a 5/100 en esta variante, con una divergencia KL de 0,0033 respecto al modelo de referencia.

Es relevante para investigadores que estudian alineamiento, robustez y comportamiento de modelos decensurados, asi como para desarrolladores que necesitan un modelo de razonamiento de 4B con contexto largo y sin restricciones de contenido, aunque con las advertencias de seguridad que implica. La licencia es Apache-2.0 sobre los pesos, mientras que la herramienta Heretic es AGPL-3.0 (licencia que no se extiende a los outputs).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con GQA |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B no-embedding |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; se asume compatibilidad con cuantizaciones estandar de transformers/llama.cpp, pero no confirmado) |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base Qwen3 es multilingue, pero no se detalla lista) |
| Licencia | Apache-2.0 (pesos); herramienta Heretic AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-Thinking-2507 es un transformer causal decoder-only de 36 capas con atencion GQA (32 cabezas Q, 8 KV), entrenado en dos fases: pretraining y post-training. La model card del original indica mejoras en razonamiento logico, matematicas, ciencia, codigo y benchmarks academicos, asi como en seguimiento de instrucciones, uso de herramientas y comprension de contexto largo (256K). No se detalla en la informacion proporcionada el numero exacto de tokens de entrenamiento ni la composicion del dataset, ni si se uso RLHF/DPO especificamente.

La modificacion heretic aplica abliteration sobre el modelo base: identifica direcciones de rechazo en los pesos de atencion (attn.o_proj) y MLP (mlp.down_proj) y las ablaciona con pesos y posiciones concretas (direction_index 20,84; max_weight 2,31 en o_proj y 3,46 en down_proj, entre otros). El resultado es un modelo con la misma arquitectura y capacidad de razonamiento, pero con el comportamiento de rechazo reducido de 99/100 a 5/100, manteniendo una divergencia KL de 0,0033 respecto al original. No se introduce decodificacion especulativa ni atencion lineal; las innovaciones tecnicas son las del modelo base (modo thinking con etiquetas think, contexto 262K).

## Capacidades

- Generacion de texto y razonamiento extendido en modo thinking unico (no requiere enable_thinking=True; la plantilla de chat incluye por defecto la etiqueta think de apertura).
- Razonamiento logico, matematicas, ciencia y benchmarks academicos de alta exigencia (AIME25, HMMT25, GPQA, MMLU-Pro).
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench v6, CFEval, OJBench).
- Uso de herramientas y function calling (BFCL-v3, TAU1/TAU2 en retail, airline y telecom).
- Razonamiento multi-paso y comportamiento agentico.
- Capacidades multilingues (MultiIF, MMLU-ProX, INCLUDE, PolyMATH en el modelo base).
- Comprension de contexto largo (262.144 tokens nativos).
- Seguimiento de instrucciones mejorado (IFEval 87,4 en el original) y escritura creativa.
- Comportamiento decensurado: tasa de rechazo reducida a 5/100 segun la model card.

## Casos de uso

- Razonamiento matematico y cientifico de alta complejidad: el modelo puede abordar problemas de competicion (AIME25 81,3, HMMT25 55,5 en el original) con cadenas de pensamiento largas, adecuado para tutoria avanzada o generacion de problemas resueltos.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y resolucion de problemas de programacion (LiveCodeBench v6 55,2).
- Agentes autonomos multi-paso: con BFCL-v3 71,2 y TAU2-Retail 53,5, puede orquestar llamadas a APIs y flujos de atencion al cliente con contexto largo.
- Analisis de documentos extensos: su ventana de 262.144 tokens permite procesar informes, contratos o bases de codigo completas en una sola pasada sin truncamiento.
- Investigacion sobre alineamiento y robustez: util para estudiar el efecto de la abliteration en el comportamiento del modelo, comparando respuestas con el original (KL 0,0033, rechazos 5/100 frente a 99/100).
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o material editorial donde el modelo original rechazaria ciertos temas (Creative Writing v3 75,6, WritingBench 83,3 en el original).
- Atencion al cliente automatizada multi-turno: la combinacion de contexto largo y uso de herramientas permite gestionar conversaciones prolongadas con acceso a sistemas externos (TAU1-Airline 48,0, TAU2-Airline 58,0).
- Evaluacion comparativa de modelos decensurados: como referencia de 4B con razonamiento fuerte para benchmarking de tecnicas de abliteration.

## Benchmarks y rendimiento

Resultados del modelo base Qwen3-4B-Thinking-2507 (la variante heretic no publica benchmarks propios; se asume rendimiento cercano al original dada la KL de 0,0033):

| Benchmark | Qwen3-4B-Thinking-2507 | Qwen3-4B Thinking | Qwen3-30B-A3B Thinking |
|---|---|---|---|
| MMLU-Pro | 74,0 | 70,4 | 78,5 |
| MMLU-Redux | 86,1 | 83,7 | 89,5 |
| GPQA | 65,8 | 55,9 | 65,8 |
| SuperGPQA | 47,8 | 42,7 | 51,8 |
| AIME25 | 81,3 | 65,6 | 70,9 |
| HMMT25 | 55,5 | 42,1 | 49,8 |
| LiveBench 20241125 | 71,8 | 63,6 | 74,3 |
| LiveCodeBench v6 | 55,2 | 48,4 | 57,4 |
| CFEval | 1852 | 1671 | 1940 |
| OJBench | 17,9 | 16,1 | 20,7 |
| IFEval | 87,4 | 81,9 | 86,5 |
| Arena-Hard v2 | 34,9 | 13,7 | 36,3 |
| Creative Writing v3 | 75,6 | 61,1 | 79,1 |
| WritingBench | 83,3 | 73,5 | 77,0 |
| BFCL-v3 | 71,2 | 65,9 | 69,1 |
| TAU1-Retail | 66,1 | 33,9 | 61,7 |
| TAU1-Airline | 48,0 | 32,0 | 32,0 |
| TAU2-Retail | 53,5 | 38,6 | 34,2 |
| TAU2-Airline | 58,0 | 28,0 | 36,0 |
| TAU2-Telecom | 27,2 | 17,5 | 22,8 |
| MultiIF | 77,3 | 66,3 | 72,2 |
| MMLU-ProX | 64,2 | 61,0 | 73,1 |
| INCLUDE | 64,4 | 61,8 | 71,9 |
| PolyMATH | 46,2 | 40,0 | 46,1 |

Metricas de la variante heretic (publicadas en la model card):

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Divergencia KL | 0,0033 | 0 (por definicion) |
| Rechazos | 5/100 | 99/100 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB para los pesos (4,0B parametros x 2 bytes) mas overhead de activaciones y KV cache; con contexto largo la KV cache crece considerablemente.
- VRAM en cuantizacion 8-bit: ~4-5 GB; en 4-bit: ~2,5-3 GB (estimacion estandar, no confirmada en la model card).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262K; RTX 4090 (24 GB) para contexto moderado en BF16; RTX 3090/4080 para cuantizaciones.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion y contexto reducido; en GPUs de 8-12 GB solo con cuantizacion agresiva y contexto corto.
- Opciones de despliegue: transformers (version >= 4.51.0 requerida para evitar KeyError 'qwen3'), vLLM, TGI, llama.cpp/Ollama (previa conversion a GGUF, no confirmada en el repo), SGLang.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modo thinking con cadenas largas incrementa la latencia de forma significativa (se recomienda 81.920 tokens de salida para tareas muy complejas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507-heretic (este) | 4,0B | 262.144 | Apache-2.0 | Decensurado, rechazos 5/100, KL 0,0033 |
| Qwen/Qwen3-4B-Thinking-2507 (original) | 4,0B | 262.144 | Apache-2.0 | Rechazos 99/100; referencia de rendimiento |
| Qwen3-4B Thinking | 4,0B | No disponible | Apache-2.0 | Generacion anterior; peor rendimiento en razonamiento (AIME25 65,6) |
| Qwen3-30B-A3B Thinking | 30B (3B activos, MoE) | No disponible | Apache-2.0 | Mayor rendimiento en conocimiento y codigo, pero mas pesado |

## Limitaciones y advertencias

- Modelo decensurado: la abliteration elimina parte de los mecanismos de rechazo, por lo que puede generar contenido inapropiado, peligroso o ilegal; no apto para produccion sin filtros externos.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos, citas o codigo; el modo thinking largo no garantiza veracidad.
- Divergencia respecto al original: aunque la KL es baja (0,0033), la ablacion puede degradar ligeramente capacidades en tareas sensibles al alineamiento.
- Contexto: 262.144 tokens nativos, pero el rendimiento en el extremo de la ventana puede degradarse y el coste de KV cache es alto.
- Idiomas: no se detalla la lista exacta de idiomas soportados en la informacion proporcionada; el modelo base es multilingue pero con calidad variable.
- Licencia: pesos Apache-2.0, pero la herramienta Heretic es AGPL-3.0; revisar implicaciones si se redistribuye el proceso de generacion.
- Repositorio espejo: este repo (NTRanch) es un mirror del original heretic-org; sin descargas ni likes, sin garantia de mantenimiento.
- Formato: solo safetensors; no se confirma disponibilidad de GGUF ni cuantizaciones precalculadas.
- Modo thinking unico: no soporta modo instruct sin razonamiento; la plantilla incluye la etiqueta think por defecto, lo que incrementa tokens de salida y latencia.

## Enlaces

- Repositorio Hugging Face (este modelo): https://huggingface.co/NTRanch/Qwen3-4B-Thinking-2507-heretic
- Repositorio original heretic-org: https://huggingface.co/heretic-org/Qwen3-4B-Thinking-2507-heretic
- Modelo base Qwen3-4B-Thinking-2507: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507/blob/main/LICENSE
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion Qwen: https://qwen.readthedocs.io/en/latest/
- Chat Qwen: https://chat.qwen.ai/
- Paper referenciado (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
