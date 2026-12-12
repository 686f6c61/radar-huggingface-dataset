# rob-x-ai/kai-decider-27b-qwen3.8-GGUF

## Resumen

kai-decider-27b-qwen3.8 es un modelo de decisión, no un generador de texto conversacional al uso. Desarrollado por rob-x-ai como cuantización GGUF del modelo base kroonen-ai/kai-decider-27b-qwen3.8, recibe un estado (un texto o un JSON) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción posible. Está construido sobre la arquitectura de Qwen3 (27B parámetros, 26.895.998.464 en safetensors) y se distribuye en formato GGUF para su uso con llama.cpp y Ollama.

El modelo resuelve un problema concreto: convertir la clasificación y la toma de decisiones en una interfaz estructurada y determinista, en lugar de depender de la generación libre de texto. Cada archivo GGUF incluye la plantilla de decisión (`tokenizer.chat_template.systemone`) y las claves `decision.*` con temperaturas por tipo de pregunta (`choice` 1.01, `noul` 1.25, `score` 0.969), de modo que Ollama v0.40.21 o posterior y llama.cpp b12973 o posterior lo sirven directamente en `POST /v1/systemone` sin necesidad de Modelfile.

Es relevante ahora porque propone un formato de decisión tipado y verificable, con cuantizaciones que caben en hardware de consumo (Q4_K_M de 16,7 GB) y una validación explícita contra el modelo en bf16: coincidencia del 100% en OpenDecisions (40) y JevBench (40), y del 96,5% en 200 preguntas de Typed Decisions. La licencia es muse-spark-open, derivada de Muse Spark Open.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3, según el nombre del modelo base) |
| Parametros totales | 26.895.998.464 (26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de llama-server con `-c 65536`) |
| Tipos de cuantizacion | Q8_0 (28,6 GB) y Q4_K_M (16,7 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (derivada de Muse Spark Open) |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo es una cuantización GGUF del base kroonen-ai/kai-decider-27b-qwen3.8, que a su vez parte de la familia Qwen3 (27B parámetros). La innovación principal no está en la arquitectura subyacente sino en la interfaz: un modo de decisión tipado que sustituye la generación de texto por la emisión de probabilidades sobre opciones. Cada pregunta declara un tipo (`choice` para elegir entre criterios, `noul` para preguntas booleanas sí/no, `score` para puntuar) y el modelo aplica una temperatura específica por tipo. La plantilla de chat `systemone` y las claves `decision.*` van embebidas en el propio archivo GGUF.

En cuanto a datos de entrenamiento, la model card del autor remite a la del modelo base y detalla un proceso de descontaminación de benchmarks: antes del entrenamiento, cada fila se comprobó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y la suite Decision Index 0.3) mediante hash exacto, MinHash de near-duplicates (5-gramas de caracteres, umbral 0,7) y coincidencia de cualquier secuencia de 13 palabras. Se descartaron 45.385 filas. No obstante, persiste solapamiento a nivel de fuente: el mix de entrenamiento contiene otros ejemplos de datasets públicos sobre los que se construyen esos benchmarks (BANKING77, CLINC150, ARC, GoEmotions, UltraFeedback, entre otros). No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión tipada: responde preguntas `choice` (elegir entre criterios), `noul` (sí/no) y `score` (puntuación) devolviendo una probabilidad por opción.
- Interfaz estructurada vía API: endpoint `POST /v1/systemone` en llama.cpp y Ollama, con estado y preguntas en JSON.
- Procesamiento de estados en texto libre o JSON: acepta un ticket, un documento o un objeto JSON como estado de entrada.
- Decisión multi-pregunta en una sola llamada: varias preguntas con criterios distintos sobre el mismo estado.
- Contexto largo: hasta 65.536 tokens configurados en el ejemplo de despliegue.
- Compatibilidad con Ollama y llama.cpp sin Modelfile (versiones mínimas indicadas).
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket como estado y preguntas `choice` con criterios como `billing`, `shipping` o `tech`, devolviendo la probabilidad de cada equipo. Es adecuado porque la salida es una distribución sobre opciones fijas, integrable en un sistema de asignación automática.
- Detección de solicitud de reembolso: con una pregunta `noul` ("¿se solicita un reembolso?") sobre el estado del ticket, se obtiene una probabilidad calibrada que puede umbralizarse en un flujo de atención al cliente.
- Moderación de contenido: preguntas `score` o `noul` sobre textos de usuario para clasificar sentimiento, emoción o toxicidad, aprovechando el entrenamiento con datasets como Civil Comments y GoEmotions.
- Clasificación de intenciones en asistentes conversacionales: preguntas `choice` con el conjunto completo de intenciones como criterios, útil para enrutar consultas en un bot de atención (BANKING77, CLINC150 en el entrenamiento).
- Verificación de afirmaciones y detección de alucinaciones: preguntas `noul` sobre si una respuesta está respaldada por el contexto, con aplicación en pipelines RAG (RAGTruth, HoVer en el entrenamiento).
- Preferencia y calidad de respuestas: preguntas `choice` o `score` para comparar dos respuestas candidatas en un sistema de evaluación automática (HelpSteer2, UltraFeedback en el entrenamiento).
- Clasificación de spam: pregunta `noul` sobre mensajes de texto para filtrar spam (SMS Spam Collection en el entrenamiento).
- Razonamiento lógico y espacial acotado: preguntas `choice` sobre relaciones espaciales o silogismos (RuleTaker/ProofWriter, SpartQA en el entrenamiento).

## Benchmarks y rendimiento

Resultados reportados en la model card, comparando la cuantización Q8_0 servida con Ollama v0.40.21 frente al modelo en bf16 con `pipeline("decision")` de transformers:

| Benchmark | Preguntas | Coincidencia opción top | Brecha media de probabilidad | Precisión Q8_0 vs bf16 |
|---|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,0005 | no disponible |
| JevBench | 40 | 100% | 0,001 | no disponible |
| Typed Decisions | 200 | 96,5% | 0,009 (máx. 0,083) | 0,665 vs 0,685 |

Además, la model card indica que en el conjunto de test held-out el modelo en bf16 obtiene una puntuación de decisión de 84,68 frente a 76,69 de su modelo base. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generación en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 28,6 GB para Q8_0 y 16,7 GB para Q4_K_M solo en pesos; hay que añadir la memoria de la caché KV para el contexto configurado (65.536 tokens en el ejemplo).
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) puede alojar Q4_K_M con margen limitado; RTX 3090 (24 GB) similar.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 24 GB o más; Q8_0 requiere 32 GB o más.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 999 -c 65536 -fa on`) y Ollama v0.40.21 o posterior; no se documentan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos de decisión tipada en la información proporcionada para establecer una comparativa rigurosa. El propio modelo base kroonen-ai/kai-decider-27b-qwen3.8 sirve como referencia interna: el modelo cuantizado reproduce sus decisiones con una puntuación de decisión de 84,68 frente a 76,69 del base según la model card.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-27b-qwen3.8-GGUF (este) | 26,9B | 65.536 | muse-spark-open | GGUF | Hugging Face |
| kroonen-ai/kai-decider-27b-qwen3.8 (base) | 26,9B | no disponible | no disponible | safetensors (bf16) | Hugging Face |
| Alternativas de decisión tipada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en decisión: no está pensado para generación de texto libre ni conversación abierta, pese a la etiqueta `conversational`.
- Solo inglés: la model card declara únicamente `en`; el rendimiento en castellano u otros idiomas no está garantizado.
- Solapamiento de fuentes con benchmarks: aunque se eliminaron 45.385 filas contaminantes, el mix de entrenamiento contiene ejemplos de datasets sobre los que se construyen los benchmarks evaluados (BANKING77, CLINC150, ARC, GoEmotions, UltraFeedback, etc.), por lo que las puntuaciones no son zero-shot a nivel de dataset.
- Riesgo de calibración: la precisión en Typed Decisions es 0,665 (Q8_0) frente a 0,685 (bf16), y la coincidencia con bf16 baja al 96,5% en ese conjunto, con una brecha máxima de probabilidad de 0,083.
- Estado vacío: Ollama rechaza un estado vacío (`"state": ""`); solo llama-server lo acepta.
- Licencia restrictiva: muse-spark-open, derivada de Muse Spark Open; es una licencia "other" que conviene revisar antes de uso comercial. El texto completo está en `LICENSE-MUSE-SPARK-OPEN.md` del repositorio.
- Sesgos: no documentados explícitamente en la información disponible; heredables de los datasets de entrenamiento (Civil Comments, Amazon reviews, etc.).
- Alucinación: al ser un modelo de clasificación probabilística, el riesgo se manifiesta como calibración incorrecta más que como invención de texto; no se documentan métricas de calibración más allá de las brechas indicadas.
- Fecha de creación futura (2026-12-07) en los metadatos de Hugging Face, lo que puede indicar datos inconsistentes en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Resultados del modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8#results
- Licencia Muse Spark Open: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Ollama: https://ollama.com
- llama.cpp: https://github.com/ggml-org/llama.cpp
