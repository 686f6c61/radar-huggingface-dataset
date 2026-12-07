# rob-x-ai/kai-decider-26b-inkling2-mini-GGUF

## Resumen

kai-decider-26b-inkling2-mini es un modelo de decisión especializado: no genera texto libre, sino que recibe un estado (texto descriptivo de una situación) junto con preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción de respuesta. El modelo base fue desarrollado por kroonen-ai y esta versión GGUF la publica rob-x-ai para su uso con llama.cpp y Ollama. Con 26.070.385.152 parámetros (26B), está pensado para tareas de clasificación y enrutamiento donde se necesita una distribución de probabilidad calibrada sobre un conjunto cerrado de opciones, no una respuesta generativa.

La relevancia de esta ficha radica en su formato de despliegue: los archivos GGUF incluyen la plantilla de decisión (`tokenizer.chat_template.systemone`) y las claves `decision.*` con temperaturas por tipo de pregunta (choice 0.979, noul 0.882, score 1.07), de modo que Ollama v0.40.21 o posterior y llama.cpp b12973 o posterior pueden servirlo directamente en el endpoint `POST /v1/systemone` sin necesidad de Modelfile. Esto lo convierte en una pieza lista para producción en pipelines de decisión automatizada.

El modelo está construido con Muse Spark Open y se publica bajo la licencia muse-spark-open, con un Usage Policy adjunto. Solo declara soporte para inglés. Su caso de uso principal son decisiones sobre trazas de agente, clasificación de intenciones, moderación y verificación de afirmaciones, entre otras tareas del conjunto Decision Index.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de decisión, no generativo; pipeline text-classification) |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (según el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (27,8 GB) y Q4_K_M (17,5 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (con Usage Policy adjunto) |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (transformer, MoE, híbrido, etc.) en la información proporcionada. El pipeline declarado es `text-classification` y el modelo se describe como un "decision model": lee un estado y preguntas tipadas y devuelve una probabilidad por opción. Cada archivo GGUF incorpora la plantilla de decisión (`tokenizer.chat_template.systemone`) y las claves `decision.*`, incluyendo temperaturas específicas por tipo de pregunta.

En cuanto a los datos de entrenamiento, la model card indica que se siguió el mismo esquema que el modelo base kroonen-ai/kai-decider-26b-inkling2-mini. Antes del entrenamiento se realizó una verificación exhaustiva contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3), mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y coincidencia de secuencias de 13 palabras. Se eliminaron 45.385 filas coincidentes. No obstante, persiste solapamiento a nivel de fuente: el mix de entrenamiento contiene ejemplos de datasets públicos de los que se construyen esos benchmarks (ARC, BANKING77, CLINC150, CUAD, GoEmotions, MASSIVE, MedQA, SQuAD 2.0, UltraFeedback, xLAM function calling, entre otros). Los benchmarks Typed Decisions, OpenDecisions, JevBench y el core de DecisionPivot se declaran construidos sin dataset upstream.

La validación de la cuantización se realizó comparando Ollama v0.40.21 sobre el archivo Q8_0 contra `pipeline("decision")` de transformers sobre los pesos bf16: coincidencia total de la opción top en OpenDecisions (40 preguntas) y JevBench (40), con una brecha media de probabilidad de 0,003 y 0,009 respectivamente. En 200 preguntas de Typed Decisions (estados con trazas de agente largas) la coincidencia fue del 94% (brecha media 0,035, máxima 0,19) con la misma precisión (0,675 frente a 0,670).

## Capacidades

- Decisión sobre opciones cerradas: devuelve una probabilidad para cada opción de una pregunta tipada.
- Tres tipos de pregunta: `choice` (elección entre criterios), `noul` (sí/no) y `score` (puntuación).
- Clasificación de intenciones y enrutamiento sobre conjuntos amplios de etiquetas (hasta 151 opciones en CLINC150).
- Decisión sobre trazas de agente largas: validado en 200 preguntas de Typed Decisions con estados extensos.
- Verificación de afirmaciones (claim verification) y detección de alucinaciones a nivel de respuesta (RAGTruth).
- Razonamiento espacial y lógico (RuleTaker/ProofWriter, SpartQA).
- Moderación y análisis de sentimiento/emoción (Civil Comments, GoEmotions).
- Preferencia y calidad de respuestas (HelpSteer2, UltraFeedback).
- Detección de spam (SMS Spam Collection).
- Servido directo vía endpoint `POST /v1/systemone` en Ollama y llama.cpp, sin Modelfile.
- No se declaran capacidades de generación de texto libre, tool calling generativo, visión ni audio.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y una pregunta `choice` con criterios (billing, shipping, tech) y devuelve la probabilidad de cada equipo; es adecuado porque el endpoint devuelve directamente la distribución sobre opciones cerradas, sin post-procesado.
- Detección de solicitud de reembolso: con una pregunta `noul` ("Is a refund requested?") sobre el estado del ticket, el modelo produce una probabilidad calibrada que puede umbralizarse en el flujo de atención al cliente.
- Clasificación de intenciones en asistentes conversacionales: sobre conjuntos de hasta 151 etiquetas (validado en CLINC150), útil para enrutar consultas a skills o agentes especializados.
- Moderación de contenido: preguntas `score` o `noul` sobre comentarios permiten puntuar toxicidad o decidir si un texto requiere revisión, apoyándose en el entrenamiento con Civil Comments y GoEmotions.
- Verificación de afirmaciones en pipelines RAG: dado un estado con contexto y una afirmación, el modelo decide si está respaldada, lo que permite filtrar respuestas alucinadas antes de mostrarlas al usuario.
- Decisión sobre trazas de agente: en sistemas multi-paso, el modelo evalúa el estado acumulado de la traza y decide el siguiente paso o si se debe escalar, con la ventaja de que acepta estados largos (hasta 65.536 tokens de contexto).
- Evaluación de calidad de respuestas: con preguntas `choice` entre respuestas candidatas, sirve como juez automático en pipelines de evaluación o RLHF.
- Detección de spam en formularios: pregunta `noul` sobre el texto enviado para decidir si se bloquea antes de procesarlo.

## Benchmarks y rendimiento

Los datos disponibles son de equivalencia entre la cuantización GGUF y los pesos bf16, no de rendimiento absoluto frente a otros modelos:

| Benchmark | Preguntas | Coincidencia opción top | Brecha media de probabilidad | Precisión GGUF | Precisión bf16 |
|---|---|---:|---:|---:|---:|
| OpenDecisions | 40 | 100% | 0,003 | no disponible | no disponible |
| JevBench | 40 | 100% | 0,009 | no disponible | no disponible |
| Typed Decisions | 200 | 94% | 0,035 (máx. 0,19) | 0,675 | 0,670 |

No se han publicado en la información disponible resultados absolutos de MMLU, HumanEval, GSM8K ni de los benchmarks del Decision Index frente a modelos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 28 GB para Q8_0 y 18 GB para Q4_K_M, más overhead de contexto (el ejemplo usa 65.536 tokens, lo que incrementa el consumo de KV cache).
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB o más para Q4_K_M (RTX 3090, RTX 4090); para Q8_0 se necesita al menos 32 GB, por lo que una RTX 5090 o una GPU de datacenter es lo indicado.
- Cabe en GPU consumer: Q4_K_M sí en RTX 3090/4090 (24 GB) con contexto moderado; Q8_0 no en GPUs de 24 GB.
- Opciones de despliegue: Ollama v0.40.21 o posterior (`ollama pull hf.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF:Q4_K_M`) y llama.cpp b12973 o posterior (`llama-server -m ... -ngl 999 -c 65536 -fa on`).
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota: Ollama rechaza un estado vacío (`"state": ""`); llama-server lo acepta.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación se limita a los dos formatos del propio modelo:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-26b-inkling2-mini Q8_0 | 26B | 65.536 | Q8_0 (27,8 GB) | muse-spark-open | GGUF en HF |
| kai-decider-26b-inkling2-mini Q4_K_M | 26B | 65.536 | Q4_K_M (17,5 GB) | muse-spark-open | GGUF en HF |
| Modelos comparables de decisión | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no se declara cobertura multilingüe.
- No es un modelo generativo: no produce texto libre, tool calling generativo ni capacidades de visión o audio.
- Deriva en entradas largas: en Typed Decisions (trazas de agente extensas) la coincidencia con bf16 baja al 94% y la brecha máxima de probabilidad llega a 0,19, superior a la de otros archivos del mismo autor.
- Solapamiento a nivel de fuente con benchmarks: aunque se eliminaron 45.385 filas coincidentes, el mix de entrenamiento contiene ejemplos de datasets de los que se construyen benchmarks como BANKING77 y CLINC150, por lo que las puntuaciones en esos benchmarks no son zero-shot a nivel de dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas en dominios alejados de los datos de entrenamiento.
- Licencia muse-spark-open con Usage Policy: es una licencia "other", no estándar; es imprescindible revisar `LICENSE-MUSE-SPARK-OPEN.md` antes de un uso comercial.
- El modelo es un derivado de Muse Spark Open; las restricciones de la licencia original se heredan.
- Dependencia de versiones concretas de runtime: Ollama v0.40.21+ y llama.cpp b12973+ para el endpoint `/v1/systemone`; versiones anteriores no sirven el modelo correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-26b-inkling2-mini
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-26b-inkling2-mini-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
