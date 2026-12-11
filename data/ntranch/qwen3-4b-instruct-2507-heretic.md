# NTRanch/Qwen3-4B-Instruct-2507-heretic

## Resumen

Qwen3-4B-Instruct-2507-heretic es una variante "abliterada" (decensurada) del modelo Qwen3-4B-Instruct-2507 desarrollado por Alibaba Qwen. La modificacion elimina los mecanismos de rechazo del modelo original mediante la tecnica de abliteration, que identifica y suprime la direccion del espacio de activaciones responsable de las negativas a responder. El resultado es un modelo que responde practicamente a cualquier peticion, reduciendo los rechazos de 100/100 a 5/100 en la evaluacion del autor.

El modelo base es un transformer causal denso de 4.022 millones de parametros (3.6B no-embedding), 36 capas y atencion GQA con 32 cabezas de consulta y 8 de clave-valor. Soporta una longitud de contexto nativa de 262.144 tokens y opera exclusivamente en modo no-thinking, sin generar bloques de etiquetas think. La modificacion heretic fue producida con la herramienta Heretic v1.2.0 y preserva la licencia Apache-2.0 del modelo original.

Este espejo, publicado por NTRanch el 11 de diciembre de 2026, tiene como objetivo ofrecer una version sin censura para investigacion sobre alineamiento, estudios de seguridad y aplicaciones donde los rechazos del modelo base resultan un obstaculo. La divergencia KL respecto al original es de 0,0741, lo que indica que la distribucion de salida se mantiene relativamente proxima al modelo de referencia pese a la supresion de rechazos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3) |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no declaradas) |
| Idiomas soportados | No disponible (el modelo base declara soporte multilingue amplio, sin listado explicito) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507: un transformer causal denso con 36 capas, normalizacion RMSNorm, activacion SwiGLU y atencion con query-key normalization. Usa GQA con 32 cabezas de consulta y 8 de clave-valor, lo que reduce el coste de memoria del KV cache en contextos largos. El modelo base fue entrenado en dos fases (pretraining y post-training) por Alibaba Qwen; los detalles exactos del dataset, numero de tokens y proceso de alineacion (RLHF/DPO) no se detallan en la informacion disponible.

La modificacion heretic aplica abliteration dirigida sobre las proyecciones `attn.o_proj` y `mlp.down_proj`. Los parametros publicados incluyen un `direction_index` de 18,29, pesos maximos de 3,22 en `attn.o_proj` (posicion 24,83) y 1,47 en `mlp.down_proj` (posicion 23,59), con pesos minimos de 0,51 y 0,60 respectivamente. Esta intervencion suprime la direccion de rechazo en el espacio de activaciones sin reentrenar los pesos, preservando el conocimiento y las capacidades del modelo original a costa de una divergencia KL de 0,0741.

## Capacidades

- Generacion de texto y comprension lectora con contexto largo de hasta 262.144 tokens.
- Razonamiento logico y matematico (AIME25, HMMT25, ZebraLogic en el modelo base).
- Generacion de codigo en multiples lenguajes (LiveCodeBench, MultiPL-E, Aider-Polyglot).
- Soporte de tool calling y function calling (BFCL-v3, evaluaciones TAU).
- Capacidades de agente y razonamiento multi-paso (TAU1/TAU2 Retail, Airline, Telecom).
- Multilingue con cobertura de cola larga en multiples idiomas (MultiIF, MMLU-ProX, INCLUDE, PolyMATH).
- Modo no-thinking exclusivamente: no genera bloques de etiquetas think.
- Respuestas sin rechazo a practicamente cualquier peticion (5/100 rechazos segun el autor).

## Casos de uso

- Investigacion sobre alineamiento y seguridad: permite estudiar el comportamiento de un modelo sin mecanismos de rechazo para analizar sesgos residuales, utilidad de las negativas y eficacia de la abliteration como tecnica.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas sensibles donde el modelo base rechazaria la peticion; el contexto de 262K permite mantener coherencia en obras largas.
- Red teaming y evaluacion de robustez: uso como modelo objetivo para probar clasificadores de contenido, filtros de seguridad y sistemas de moderacion en pipelines de investigacion.
- Procesamiento de documentos largos: analisis de contratos, informes o expedientes de hasta 262.144 tokens con un modelo de 4B desplegable en hardware modesto.
- Agentes automatizados con tool calling: integracion en flujos multi-paso (TAU, BFCL) donde los rechazos interrumpirian la cadena de acciones; util para prototipos de agentes en entornos controlados.
- Generacion de codigo en pipelines internos: sustituto ligero en tareas de autocompletado, refactorizacion o generacion de tests donde se requiere un modelo pequeno y rapido con contexto amplio.
- Asistencia en investigacion cientifica: sintesis de literatura y extraccion de datos en corpus extensos, aprovechando el contexto nativo de 256K y el rendimiento en GPQA y SuperGPQA del modelo base.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Qwen3-4B-Instruct-2507 (la model card no reporta evaluaciones del modelo abliterado mas alla de la divergencia KL y la tasa de rechazos).

| Benchmark | GPT-4.1-nano | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|
| MMLU-Pro | 62,8 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 77,3 | 84,2 |
| GPQA | 50,3 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 48,4 | 63,0 |
| LiveCodeBench v6 | 31,5 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 13,8 | 12,9 |
| IFEval | 74,5 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 53,6 | 83,5 |
| WritingBench | 66,9 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 28,1 | 40,4 |
| TAU2-Airline | - | 12,0 | 24,0 |
| TAU2-Telecom | - | 17,5 | 13,2 |
| MultiIF | 60,7 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 16,6 | 31,1 |

Metricas especificas de la variante heretic:

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Divergencia KL | 0,0741 | 0 (por definicion) |
| Rechazos | 5/100 | 100/100 |

## Requisitos de hardware

- VRAM para inferencia en fp16/bf16: aproximadamente 8 GB solo para pesos, mas KV cache; con contexto completo de 262K el KV cache puede superar los 10-15 GB adicionales segun configuracion.
- VRAM en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, aproximadamente 2,5-3 GB.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4070 Ti Super y superiores para fp16 con contexto moderado; en RTX 3060 12 GB o RTX 4060 Ti 16 GB con cuantizacion de 8 o 4 bits.
- GPU profesionales recomendadas: A100 40/80 GB, H100, L40S para contextos largos completos o despliegue concurrente.
- Opciones de despliegue: transformers (>=4.51.0 para evitar el error `KeyError: 'qwen3'`), vLLM, TGI, llama.cpp (requiere conversion a GGUF, no incluida en el repo), Ollama (previa conversion).
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo base es un 4B denso, por lo que se espera throughput alto en GPU modernas, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-heretic (este) | 4,0B | 262.144 | Apache-2.0 | Sin rechazos (5/100), KL 0,0741 |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | 262.144 | Apache-2.0 | Rechazos 100/100, benchmarks superiores en la mayoria de tareas |
| Qwen3-30B-A3B Non-Thinking | 30B (3B activos, MoE) | No disponible | Apache-2.0 | Mejor rendimiento en multilingue (MultiIF 70,8) y TAU2-Telecom; mayor coste de hardware |
| GPT-4.1-nano | No disponible | No disponible | Propietaria | Peor en razonamiento (AIME25 22,7) y agente; contexto no comparable |

## Limitaciones y advertencias

- La abliteration elimina los rechazos, pero no garantiza la eliminacion de sesgos subyacentes ni de contenido danino; el modelo puede producir salidas inapropiadas, ofensivas o ilegales.
- Riesgo elevado de alucinacion en temas donde el modelo base ya era propenso a inventar datos; la supresion de rechazos puede agravar este comportamiento al no declinar responder.
- Divergencia KL de 0,0741 respecto al original: aunque moderada, implica degradacion en la distribucion de salida que puede afectar a tareas de alta precision.
- El modelo opera solo en modo no-thinking; no dispone de razonamiento extendido con etiquetas think, lo que limita tareas que se beneficiarian de cadenas de pensamiento largas.
- Licencia Apache-2.0 permite uso comercial de los pesos, pero la herramienta Heretic es AGPL-3.0; el uso del software de generacion puede quedar sujeto a dicha licencia.
- No se declaran idiomas soportados explicitamente ni cuantizaciones oficiales; la conversion a GGUF o AWQ corre a cargo del usuario.
- Uso en produccion no recomendado sin filtros externos de moderacion y evaluacion de seguridad previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NTRanch/Qwen3-4B-Instruct-2507-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- Repositorio GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Chat de Qwen: https://chat.qwen.ai
- Paper de referencia (arXiv:2505.09388): https://arxiv.org/abs/2505.09388
