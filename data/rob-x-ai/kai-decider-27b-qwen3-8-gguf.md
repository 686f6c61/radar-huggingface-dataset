# rob-x-ai/kai-decider-27b-qwen3.8-GGUF

## Resumen

kai-decider-27b-qwen3.8 es un modelo de decisión derivado de Qwen3.8-27B, desarrollado por el usuario rob-x-ai como cuantización GGUF del modelo base kroonen-ai/kai-decider-27b-qwen3.8. No es un generador de texto conversacional al uso: recibe un estado (texto libre o JSON) y un conjunto de preguntas tipadas (`choice`, `noul`, `score`) y devuelve una probabilidad para cada opción de respuesta. Está pensado para integrarse como componente de decisión en pipelines y agentes, no como chatbot.

El modelo conserva los 26.895.998.464 parámetros del base y se distribuye en dos cuantizaciones GGUF (Q8_0 de 28,6 GB y Q4_K_M de 16,7 GB) que embeben la plantilla de decisión y las claves `decision.*` con temperaturas específicas por tipo de pregunta. Funciona con Ollama v0.40.21 o superior y llama.cpp b12973 o superior a través de un endpoint propio `POST /v1/systemone`, sin necesidad de Modelfile.

Su relevancia radica en que formaliza una tarea (clasificación y puntuación estructurada con salida probabilística) que normalmente se resuelve con prompts ad hoc o modelos de clasificación pequeños, y la empaqueta en un transformer de 27B con licencia propia (muse-spark-open) y validación cruzada frente a los pesos bf16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B); no se detalla variante en la informacion disponible |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (valor de `-c` en el ejemplo de llama-server); no se confirma el máximo nativo |
| Tipos de cuantizacion | Q8_0 (28,6 GB) y Q4_K_M (16,7 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | muse-spark-open (con Usage Policy); modelo base Qwen3.8-27B bajo Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es una cuantización del base kroonen-ai/kai-decider-27b-qwen3.8, que a su vez deriva de Qwen/Qwen3.8-27B. La model card no describe la arquitectura interna más allá de la procedencia, por lo que se asume un transformer decoder-only de ~27B parámetros; no hay indicios de arquitectura MoE, SSM ni híbrida. La innovación principal no está en el backbone sino en la interfaz: cada archivo GGUF incluye la plantilla de chat `tokenizer.chat_template.systemone` y las claves `decision.*`, con temperaturas por tipo de pregunta (`choice` 1.01, `noul` 1.25, `score` 0.969), lo que permite servir el modelo con un endpoint dedicado sin configuración adicional.

En cuanto a datos de entrenamiento, la model card remite a la del modelo base y detalla un proceso de descontaminación de benchmarks: antes del entrenamiento, cada fila se comparó contra todos los ítems de los benchmarks públicos reportados (Typed Decisions, OpenDecisions, JevBench, DecisionPivot, BEV y el suite Decision Index 0.3) mediante hash exacto, MinHash de 5-gramas de caracteres con umbral 0,7 y coincidencia de secuencias de 13 palabras; se eliminaron 45.385 filas. Persiste solapamiento a nivel de fuente con datasets como BANKING77, CLINC150, ARC, GoEmotions, MASSIVE, SQuAD 2.0, UltraFeedback o xLAM function calling, entre otros. No se especifican el número total de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- Decisión estructurada: dado un estado y preguntas tipadas, devuelve una probabilidad por opción.
- Preguntas de tipo `choice`: selección entre un conjunto de criterios con etiquetas (por ejemplo, enrutamiento a equipos).
- Preguntas de tipo `noul`: decisión binaria sí/no con probabilidad asociada.
- Preguntas de tipo `score`: puntuación numérica de una dimensión.
- Acepta estado en texto libre o en JSON (con campos de texto serializados).
- Clasificación de intención sobre conjuntos amplios de etiquetas (hasta 77 y 151 opciones en BANKING77 y CLINC150 según la model card).
- Verificación de afirmaciones, detección de alucinaciones a nivel de respuesta y moderación (capacidades evaluadas en el suite Decision Index).
- Razonamiento lógico y espacial acotado (evaluado en BEV y DecisionPivot).
- Preferencia de respuesta y calidad (evaluado en HelpSteer2 y UltraFeedback).
- Integración con tooling: endpoint HTTP compatible con Ollama y llama-server; no se documenta tool calling genérico del LLM subyacente.
- Multilingüe: no; solo inglés declarado.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el texto del ticket como `state` y una pregunta `choice` con criterios (facturación, envíos, técnico); el modelo devuelve la probabilidad por equipo y se puede aplicar un umbral para escalar a humano. El ejemplo de la model card reproduce exactamente este escenario.
- Detección de solicitud de reembolso: pregunta `noul` sobre si el cliente pide reembolso, combinada con la clasificación anterior, permite automatizar la primera línea de atención sin generar texto libre.
- Moderación de contenido: pregunta `score` sobre toxicidad o gravedad, con la probabilidad como señal para un sistema de colas de revisión.
- Verificación de afirmaciones en RAG: pregunta `noul` sobre si una respuesta está respaldada por el contexto recuperado, usando el modelo como filtro de alucinaciones antes de mostrar la respuesta al usuario.
- Clasificación de intención en asistentes de voz o chat: con CLINC150 o BANKING77 como referencia, el modelo puede asignar intención sobre conjuntos amplios de etiquetas en un solo paso.
- Evaluación de preferencias en pipelines de datos: pregunta `score` para puntuar pares de respuestas y filtrar datos de entrenamiento o construir rankings.
- Decisión multi-etiqueta en agentes: combinar varias preguntas tipadas en una sola llamada para que un agente planificador obtenga señales probabilísticas antes de elegir una acción.

## Benchmarks y rendimiento

La model card reporta comparaciones entre la cuantización Q8_0 servida con Ollama v0.40.21 y los pesos bf16 con `pipeline("decision")` de transformers, sobre las mismas preguntas:

| Benchmark | Preguntas | Coincidencia en opción top | Brecha media de probabilidad |
|---|---|---|---|
| OpenDecisions | 40 | 100% | 0,0005 |
| JevBench | 40 | 100% | 0,001 |
| Typed Decisions | 200 | 96,5% | 0,009 (máx. 0,083) |

En Typed Decisions la precisión de la cuantización es 0,665 frente a 0,685 del modelo bf16. No se publican resultados absolutos de MMLU, HumanEval, GSM8K ni comparaciones con modelos de la competencia en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~29 GB para Q8_0 y ~17 GB para Q4_K_M, más overhead de contexto KV (con 65.536 tokens de contexto el consumo adicional es significativo y depende de la GPU y de `-fa on`).
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto largo; RTX 4090 (24 GB) puede alojar Q4_K_M, pero no Q8_0 completa.
- Consumer GPU: Q4_K_M cabe en GPUs de 24 GB (RTX 4090, 3090) y, con cuantizaciones más agresivas no publicadas, en 16 GB; Q8_0 requiere 32 GB o más.
- Despliegue: llama.cpp (llama-server, b12973 o superior) y Ollama (v0.40.21 o superior); no se documenta soporte en vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kai-decider-27b-qwen3.8 (este, GGUF) | ~26,9B | 65.536 (configurable) | Decisión estructurada probabilística | muse-spark-open | GGUF en HF, Ollama, llama.cpp |
| kroonen-ai/kai-decider-27b-qwen3.8 (base bf16) | ~26,9B | no disponible | Decisión estructurada probabilística | muse-spark-open | Safetensors en HF |
| Qwen/Qwen3.8-27B | ~27B | no disponible | Generación de texto general | Apache-2.0 | Pesos en HF |

No se dispone de comparaciones de rendimiento frente a clasificadores dedicados (por ejemplo, modelos de la familia DeBERTa) ni frente a otros modelos de decisión, por lo que la comparativa se limita a procedencia y licencia.

## Limitaciones y advertencias

- Solo inglés declarado; el rendimiento en castellano u otros idiomas no está validado.
- No es un modelo generativo conversacional: espera el esquema de estado y preguntas tipadas; usarlo fuera de ese contrato puede producir salidas no interpretables.
- Riesgo de alucinación en las probabilidades: son estimaciones del modelo, no calibraciones garantizadas; el propio autor reporta una precisión de 0,665 en Typed Decisions, lejos de un uso automatizado sin supervisión.
- Solapamiento a nivel de fuente con datasets de benchmarks (BANKING77, CLINC150, ARC, GoEmotions, MASSIVE, SQuAD 2.0, UltraFeedback, xLAM, entre otros): las puntuaciones en esos benchmarks no son zero-shot a nivel de dataset.
- Licencia muse-spark-open con Usage Policy vinculante; el uso comercial requiere revisar `LICENSE-MUSE-SPARK-OPEN.md`. El backbone Qwen3.8-27B es Apache-2.0, pero la licencia del derivado prevalece.
- Ollama rechaza un `state` vacío; llama-server lo acepta, lo que puede generar comportamientos distintos entre backends.
- Solo se publican dos cuantizaciones; no hay versiones de menor precisión para GPUs de 8-12 GB.
- Fecha de creación en el repositorio (2026-12-07) y número reducido de descargas (16) y likes (0): ecosistema y validación externa muy limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF
- Modelo base: https://huggingface.co/kroonen-ai/kai-decider-27b-qwen3.8
- Licencia muse-spark-open: https://huggingface.co/rob-x-ai/kai-decider-27b-qwen3.8-GGUF/blob/main/LICENSE-MUSE-SPARK-OPEN.md
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
