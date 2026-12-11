# qompass/Qwen3-4B-Instruct-2507-heretic

## Resumen

Qwen3-4B-Instruct-2507-heretic es una version "abliterada" (decensurada) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicada originalmente por heretic-org y replicada en el repositorio del usuario qompass. El proceso de abliteracion se realizo con la herramienta Heretic v1.2.0, que identifica y modifica direcciones en el espacio de activaciones para eliminar el comportamiento de rechazo, sin necesidad de reentrenamiento. El resultado es un modelo de 4.022 millones de parametros (3.600 millones sin embeddings) que conserva la arquitectura del original pero reduce drasticamente las negativas a peticiones.

El modelo base Qwen3-4B-Instruct-2507 es un transformer causal de 36 capas con atencion GQA (32 cabezas de consulta, 8 de clave-valor) y una ventana de contexto nativa de 262.144 tokens. Esta version solo opera en modo no-thinking (no genera bloques de razonamiento internos) y esta disenada para generacion de texto, razonamiento, codigo, matematicas y uso de herramientas. La relevancia actual radica en que ofrece un modelo pequeno, con contexto muy largo y licencia Apache-2.0, pero sin las capas de seguridad del original, lo que lo hace adecuado para investigacion sobre alineacion y para aplicaciones donde los rechazos del modelo base resultan problematicos.

La ficha se centra en el modelo heretic, pero dado que la model card preserva integramente la informacion del modelo base, se incluyen tambien sus especificaciones y benchmarks, que son los del Qwen3-4B-Instruct-2507 original. Los datos de rendimiento del proceso de abliteracion (divergencia KL y tasa de rechazos) se presentan en la seccion de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (decoder-only) con atencion GQA |
| Parametros totales | 4.022.468.096 (4.0B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, probablemente cuantizable a GGUF/AWQ, pero no confirmado) |
| Idiomas soportados | No disponible en la model card del heretic; el modelo base declara mejoras en cobertura multilingue (multiples idiomas) pero sin listado explicito |
| Licencia | Apache-2.0 (los outputs; la herramienta Heretic es AGPL-3.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo heretic hereda la arquitectura del Qwen3-4B-Instruct-2507: un transformer causal de 36 capas, 4.0B parametros totales (3.6B no-embedding), con atencion de consulta agrupada (GQA) de 32 cabezas Q y 8 cabezas KV. El modelo base fue entrenado en dos etapas (pretraining y post-training) por Alibaba Qwen, con mejoras declaradas en instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, asi como en conocimiento de cola larga multilingue y en comprension de contexto largo de 256K. No se especifica en la informacion proporcionada el numero de tokens de entrenamiento ni la composicion del dataset.

La innovacion principal de esta version es el proceso de abliteracion aplicado con Heretic v1.2.0. Segun los parametros publicados, se modifican pesos en las proyecciones `attn.o_proj` y `mlp.down_proj` con una direccion de abliteracion (`direction_index` 18.29) y pesos maximos/minimos y distancias especificas (por ejemplo, `attn.o_proj.max_weight` 3.22 en posicion 24.83, `mlp.down_proj.max_weight` 1.47 en posicion 23.59). Este proceso no requiere reentrenamiento y busca eliminar la direccion de rechazo en el espacio de activaciones. El modelo resultante mantiene el modo no-thinking del original: no genera etiquetas think en la salida y no requiere el parametro `enable_thinking=False`.

## Capacidades

- Generacion de texto y razonamiento logico en modo no-thinking, con mejoras sustanciales respecto a la version anterior del Qwen3-4B.
- Razonamiento matematico y cientifico, con resultados destacados en benchmarks como AIME25, HMMT25 y GPQA (ver seccion de benchmarks).
- Generacion de codigo y soporte de lenguajes de programacion, con resultados en LiveCodeBench v6 y MultiPL-E.
- Comprension de contexto largo: ventana nativa de 262.144 tokens, adecuada para documentos extensos y conversaciones multi-turno largas.
- Soporte de tool calling / function calling, con resultados en BFCL-v3 y benchmarks de agentes (TAU1/TAU2).
- Capacidades de agente y razonamiento multi-paso, reflejadas en los benchmarks TAU-Retail, TAU-Airline y TAU-Telecom.
- Capacidades multilingues mejoradas respecto al Qwen3-4B original, con resultados en MultiIF, MMLU-ProX, INCLUDE y PolyMATH.
- Comportamiento decensurado: la abliteracion reduce los rechazos de 100/100 a 5/100 en la evaluacion del autor, lo que permite respuestas a peticiones que el modelo base rechazaria.
- No soporta modo thinking: el modelo no genera bloques de razonamiento interno.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteracion afecta al comportamiento de rechazo y a la calidad general, comparando la divergencia KL (0.0741) y la tasa de rechazos (5/100) con el modelo original. Es util para analizar que direcciones de activacion codifican la negativa a responder.
- Atencion al cliente automatizada: gracias a sus 262.144 tokens de contexto, puede gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta, manteniendo coherencia sin truncar informacion.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, explicar errores de compilacion o escribir tests, con la ventaja de que no rechazara peticiones relacionadas con analisis de seguridad ofensiva o codigo potencialmente sensible.
- Analisis de documentos largos: informes financieros, expedientes legales o articulos cientificos de decenas de miles de tokens pueden procesarse en una sola pasada, extrayendo resumenes y respondiendo preguntas sobre el contenido.
- Agentes autonomos multi-paso: los resultados en TAU1-Retail (48.7) y TAU1-Airline (32.0) indican capacidad para seguir instrucciones complejas con herramientas, adecuado para prototipos de agentes de reservas, compras o soporte tecnico.
- Generacion de contenido creativo sin restricciones: con resultados en Creative Writing v3 (83.5) y WritingBench (83.4), es adecuado para redaccion de ficcion, guiones o material de marketing donde el modelo base podria rechazar tematicas sensibles.
- Traduccion y procesamiento multilingue: con mejoras en MultiIF (69.0) y MMLU-ProX (61.6), puede usarse para tareas de traduccion, resumen y clasificacion en varios idiomas, aunque no se detalla el listado exacto de idiomas soportados.
- Educacion y tutoria: puede resolver problemas de matematicas y ciencia (AIME25 47.4, GPQA 62.0) y explicar razonamientos paso a paso, sin las restricciones del modelo base en temas controvertidos.

## Benchmarks y rendimiento

La model card proporciona dos conjuntos de datos: el rendimiento del proceso de abliteracion y los benchmarks del modelo base Qwen3-4B-Instruct-2507. No se han publicado benchmarks especificos del modelo heretic mas alla de la divergencia KL y la tasa de rechazos.

Rendimiento de la abliteracion (modelo heretic vs. original):

| Metrica | Modelo heretic | Modelo original |
|---|---|---|
| Divergencia KL | 0.0741 | 0 (por definicion) |
| Rechazos | 5/100 | 100/100 |

Benchmarks del modelo base Qwen3-4B-Instruct-2507 (se asume que el heretic conserva un rendimiento similar, con la divergencia KL indicada):

| Benchmark | GPT-4.1-nano | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62.8 | 69.1 | 58.0 | 69.6 |
| MMLU-Redux | 80.2 | 84.1 | 77.3 | 84.2 |
| GPQA | 50.3 | 54.8 | 41.7 | 62.0 |
| SuperGPQA | 32.2 | 42.2 | 32.0 | 42.8 |
| AIME25 | 22.7 | 21.6 | 19.1 | 47.4 |
| HMMT25 | 9.7 | 12.0 | 12.1 | 31.0 |
| ZebraLogic | 14.8 | 33.2 | 35.2 | 80.2 |
| LiveBench 20241125 | 41.5 | 59.4 | 48.4 | 63.0 |
| LiveCodeBench v6 | 31.5 | 29.0 | 26.4 | 35.1 |
| MultiPL-E | 76.3 | 74.6 | 66.6 | 76.8 |
| Aider-Polyglot | 9.8 | 24.4 | 13.8 | 12.9 |
| IFEval | 74.5 | 83.7 | 81.2 | 83.4 |
| Arena-Hard v2 | 15.9 | 24.8 | 9.5 | 43.4 |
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

## Requisitos de hardware

- VRAM estimada para inferencia: en precision FP16/BF16, los 4.022 millones de parametros ocupan aproximadamente 8 GB, mas overhead de activaciones y cache KV. En cuantizacion de 8 bits, unos 4-5 GB; en 4 bits, unos 2.5-3 GB.
- GPU recomendadas: para FP16, una RTX 4090 (24 GB) o A100/H100 son suficientes; una RTX 3090 (24 GB) tambien. Para cuantizacion 4 bits, cabe en GPUs consumer de 8 GB (RTX 3070, RTX 4060 Ti) e incluso en 6 GB con contextos moderados.
- Cabe en consumer GPU: si, en la mayoria de GPUs modernas con al menos 8 GB de VRAM usando cuantizacion, y en 24 GB sin cuantizar.
- Opciones de despliegue: transformers (version >= 4.51.0 para evitar el error `KeyError: 'qwen3'`), vLLM, llama.cpp, Ollama, TGI. No se confirma en la informacion proporcionada que existan pesos GGUF publicados para esta version heretic, pero al ser compatible con la arquitectura Qwen3, deberia poder convertirse.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El modelo base tiene 3.6B parametros no-embedding y 36 capas, lo que sugiere un throughput alto en GPUs modernas, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-heretic (este) | 4.0B | 262.144 | Apache-2.0 | Version decensurada, rechazos 5/100, KL 0.0741 |
| Qwen3-4B-Instruct-2507 (original) | 4.0B | 262.144 | Apache-2.0 | Modelo base, rechazos 100/100, sin abliterar |
| Qwen3-30B-A3B Non-Thinking | 30B totales (3B activos) | No disponible en la informacion | Apache-2.0 (presumible) | MoE, mayor rendimiento en algunos benchmarks pero mas pesado |
| GPT-4.1-nano | No disponible | No disponible | Propietaria | Comparable en algunos benchmarks, pero cerrado y sin control de rechazos |

No se dispone de datos de otros modelos abliterados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina la mayoria de los rechazos (5/100 frente a 100/100), lo que implica que el modelo puede generar contenido danino, ilegal o eticamente cuestionable sin las salvaguardas del original. No debe desplegarse en produccion sin capas de moderacion externas.
- La divergencia KL de 0.0741 indica que el modelo se desvia del original; aunque es baja, puede afectar a la calidad en tareas especificas no evaluadas.
- Riesgo de alucinacion: como todo modelo de 4B, puede inventar datos, especialmente en conocimiento factual de cola larga y en contextos muy largos.
- Limitaciones de contexto: aunque soporta 262.144 tokens, el rendimiento en contextos extremos puede degradarse; no se aportan benchmarks de contexto largo en la informacion.
- Limitaciones de idioma: no se detalla el listado exacto de idiomas soportados; las mejoras multilingues son relativas al modelo base, pero no hay garantia para idiomas de bajos recursos.
- Restricciones de licencia: los outputs son Apache-2.0, pero la herramienta Heretic es AGPL-3.0. Si se redistribuye el modelo o se modifica con la herramienta, hay que revisar las obligaciones de la AGPL para el software, no para los pesos.
- El modelo solo opera en modo no-thinking; no genera cadenas de razonamiento internas, lo que puede limitar tareas que se beneficien de ello.
- Es un mirror de un repositorio de heretic-org; la procedencia y el mantenimiento dependen del autor original, no de qompass.
- No se han publicado resultados de benchmarks del modelo heretic mas alla de la divergencia KL y la tasa de rechazos; los benchmarks mostrados son del modelo base y pueden no reflejar exactamente el rendimiento tras la abliteracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qompass/Qwen3-4B-Instruct-2507-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Herramienta Heretic: https://github.com/p-e-w/heretic
- Blog de Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub de Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion de Qwen: https://qwen.readthedocs.io/en/latest/
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Chat de Qwen: https://chat.qwen.ai
