# svensziglevics/Inkling-2-Mini-LV-GGUF

## Resumen

Inkling-2-Mini-LV es una adaptación especializada en letón del modelo base thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE "looped" (con bucles recurrentes en capas) de 26.070.385.152 parámetros totales y entre 3.400 y 5.400 millones de parámetros activos por token. La adaptación, publicada por el usuario svensziglevics, se centra en pulir la gramática letona, eliminar calcos del inglés y forzar que el razonamiento interno (etiquetas think) se emita en letón en lugar de inglés. Este repositorio contiene únicamente los pesos cuantizados en formato GGUF para su uso con llama.cpp y Ollama.

El modelo resuelve un problema concreto: el modelo base, pese a su capacidad multilingüe, tiende a producir trazas de razonamiento en inglés incluso cuando se le pide responder en letón, lo que degrada la coherencia lingüística y rompe flujos conversacionales. La adaptación LV v2.2 corrige esto con un ajuste fino supervisado (probablemente con LoRA, dado que existe un repositorio de adaptadores separado) sobre un dataset propio de letón. Los resultados reportados por el autor muestran una mejora del 7,9 % al 100 % en "pureza de pensamiento en letón" y del 41,2 % al 100 % en tasa de finalización del bloque de razonamiento a 320 tokens.

Es relevante ahora porque demuestra un patrón replicable: adaptar un MoE grande (26B) a un idioma de bajos recursos mediante ajuste fino ligero y publicar cuantizaciones GGUF que caben en estaciones de trabajo de 16-32 GB de RAM. El repo ocupa 123,7 GB e incluye las cuantizaciones Q3_K_M, Q4_K_M, Q8_0 y un proyector multimodal BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (con bucles recurrentes), derivado de thinkingmachines/Inkling-2-Mini |
| Parámetros totales | 26.070.385.152 (26,07 B) |
| Parámetros activos | ~3,4-5,4 B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q3_K_M, Q4_K_M, Q8_0, BF16 (proyector multimodal mmproj) |
| Idiomas soportados | lv (letón), en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el repo base y en el repo full-size) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling-2-Mini de Thinking Machines: un transformer de mezcla de expertos (MoE) con bucles recurrentes que reutilizan bloques de capas varias veces, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Con 26,07 B totales y solo ~3,4-5,4 B activos, el coste computacional por token se mantiene bajo, aunque el peso en memoria es el de un modelo de 26B.

El ajuste fino de la variante LV se realizó sobre un dataset propio (svensziglevics/inkling-lv-dataset) orientado a gramática, estilo conciso y razonamiento en letón. No se dispone de datos sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO; la model card solo menciona "grammatically polished, concise Latvian-thinking adaptation". Se publican adaptadores LoRA por separado, lo que sugiere que el ajuste se hizo con PEFT. La innovación destacable es el control del idioma del bloque de razonamiento (etiquetas think), forzado al letón mediante el ajuste.

## Capacidades

- Generación de texto conversacional en letón e inglés con gramática pulida y estilo conciso.
- Razonamiento interno (thinking mode) emitido en letón, con etiquetas think propias del modelo base (`<|content_thinking|>`, `<|content_text|>`).
- Comprensión lectora multilingüe (evaluado en belebele lvs_Latn con 92 % de acierto).
- Razonamiento causal en letón (evaluado en copa-lv con 92 %).
- Capacidad de código y respuesta en inglés mantenida (sanity check de 10 ítems al 100 %).
- Soporte multimodal opcional mediante el proyector BF16 mmproj (visión), aunque no se detallan las capacidades visuales concretas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales en letón: el modelo mantiene el razonamiento y la respuesta en el mismo idioma, lo que evita mezclas con inglés en conversaciones multi-turno y mejora la percepción de calidad para usuarios letones.
- Atención al cliente automatizada en letón: con Q4_K_M (16,3 GiB) se puede desplegar en una estación de trabajo con 32 GB de RAM y servir respuestas gramaticalmente correctas sin depender de la nube.
- Generación de contenido editorial en letón: redacción de artículos, resúmenes y descripciones con estilo conciso, aprovechando la mejora en gramática y eliminación de calcos.
- Traducción asistida inglés-letón: el modelo mantiene competencia en ambos idiomas y puede usarse para borradores de traducción que luego revise un humano.
- Educación y tutoría en letón: explicaciones de conceptos con razonamiento visible en letón, útil para materiales didácticos o asistentes de estudio.
- Procesamiento de documentos letones con componente visual: usando el proyector mmproj BF16 se pueden abordar tareas de OCR o descripción de imágenes con salida en letón (capacidades visuales no detalladas).
- Despliegue local en entornos con requisitos de privacidad: al ejecutarse con Ollama o llama.cpp en hardware propio, los datos no salen de la infraestructura del usuario.
- Evaluación comparativa de adaptaciones lingüísticas: sirve como referencia para investigar cómo el ajuste fino ligero afecta al comportamiento de razonamiento de un MoE grande.

## Benchmarks y rendimiento

Resultados reportados por el autor (modelo base vs. adaptación LV v2.2):

| Métrica | Base Inkling-2-Mini | Latvian LV v2.2 |
|---|---:|---:|
| belebele (lvs_Latn, 50 ítems) | 94,0 %* | 92,0 % |
| copa-lv (50 ítems) | 88,0 %* | 92,0 % |
| Suite de gramática y calcos en letón (15 ítems) | 73,3 %* | 80,0 % |
| Pureza de pensamiento en letón (etiquetas think) | 7,9 % | 100,0 % |
| Tasa de finalización del razonamiento (@ 320 tokens) | 41,2 % | 100,0 % |
| Precisión en datos sobre Letonia (latvia_facts_50) | 67,7 % | 48,5 % |
| Sanity check inglés/código (10 ítems) | 100,0 % | 100,0 % |

*El modelo base se evaluó con prefijo `<|message_model|><|content_text|>` porque de lo contrario emitía razonamiento en inglés incluso con effort="none".

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia:
  - Q3_K_M: 12,781 GiB (cabe en 16 GB de RAM).
  - Q4_K_M: 16,278 GiB (recomendado para estación de trabajo, ~32 GB de RAM).
  - Q8_0: 25,909 GiB (casi sin pérdida, requiere ~32 GB de RAM o más).
  - Proyector multimodal BF16: 0,598 GiB adicional.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) puede alojar Q4_K_M completo en VRAM; Q8_0 requiere GPU de 32 GB o más (A100 40 GB, H100, RTX 5090 si disponible). Para Q3_K_M basta una GPU de 16 GB o CPU con 16 GB de RAM.
- Cabe en GPU de consumo: sí, Q3_K_M y Q4_K_M en RTX 4090, RTX 4080 (16 GB, solo Q3_K_M), y en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp, Ollama (con Modelfile incluido), y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-LV (este) | 26,07 B | ~3,4-5,4 B | no disponible | Apache 2.0 | GGUF, safetensors, LoRA | Especializado en letón |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B | ~3,4-5,4 B | no disponible | Apache 2.0 (según repo) | safetensors | Multilingüe, razonamiento en inglés |
| Alternativas de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de la misma categoría (MoE de ~26B especializados en idiomas bálticos) más allá del modelo base.

## Limitaciones y advertencias

- La precisión en datos sobre Letonia cae del 67,7 % (base) al 48,5 % (LV) en la sonda latvia_facts_50: el ajuste fino mejora la forma pero puede degradar el conocimiento factual. Riesgo de alucinación en preguntas factuales sobre Letonia.
- El modelo base ya mostraba un 94 % en belebele frente al 92 % de la adaptación: la especialización puede implicar una ligera pérdida en comprensión lectora.
- Solo se declaran los idiomas lv y en; el rendimiento en otros idiomas no está evaluado y probablemente sea pobre.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en contextos largos.
- Los benchmarks reportados son de conjuntos pequeños (10-50 ítems) y autoevaluados por el autor; no son comparables con evaluaciones estándar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y sus pesos deben verificarse por separado para cumplir sus términos.
- El tamaño del repo (123,7 GB) y de los pesos Q8_0 (25,9 GiB) exigen hardware considerable; en producción con alto throughput puede no ser competitivo frente a modelos más pequeños.
- No hay información sobre tool calling, agentes ni seguridad/alineación en la model card.

## Enlaces

- Repositorio GGUF: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV-GGUF
- Pesos full-size 16-bit: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV
- Adaptadores LoRA: https://huggingface.co/svensziglevics/Inkling-2-Mini-LV-LoRA
- Dataset: https://huggingface.co/datasets/svensziglevics/inkling-lv-dataset
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
