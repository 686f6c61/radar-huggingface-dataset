# zhaoziyuan78/llmsa-musique_unknown-qwen3-8b-distill-k5

## Resumen

`zhaoziyuan78/llmsa-musique_unknown-qwen3-8b-distill-k5` es un ajuste fino (destilación on-policy) del modelo `Qwen/Qwen3-8B` de Alibaba, publicado por el usuario zhaoziyuan78. El objetivo concreto del ajuste es que el modelo responda únicamente preguntas que el contexto proporcionado permite responder y, en caso contrario, devuelva exactamente la cadena `Not answerable from context.`. Se trata, por tanto, de un modelo especializado en detección de preguntas no respondibles sobre contextos tipo MuSiQue, no de un asistente generalista.

El checkpoint corresponde a una ejecución por etapas en la que se guardó un estado tras K=2, 3, 4 y 5 frases enmascaradas por contexto; esta versión K=5 es la que obtuvo el mayor `m2_refusal_aware_accuracy` en el split de test del dataset `zhaoziyuan78/musique_unknown`. El modelo conserva la arquitectura y el tamaño del Qwen3-8B original (8.190.735.360 parámetros en pesos completos), con licencia Apache 2.0 y pesos en safetensors.

Su relevancia es acotada pero clara: sirve como caso de estudio de destilación on-policy para calibrar el equilibrio entre responder y rechazar, un problema habitual en sistemas RAG y de question answering sobre documentos. Los datos publicados muestran una reducción drástica de alucinación (de 0,314 a 0,046) a costa de un aumento muy alto de sobre-rechazo (de 0,393 a 0,844).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 16,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-8B`, un transformer decoder-only de 8.190 millones de parámetros. El ajuste consiste en una destilación on-policy sobre datos etiquetados por el propio modelo a partir de los contextos de entrenamiento de `zhaoziyuan78/musique_unknown`: el modelo genera sus propias respuestas y se le entrena para responder cuando el contexto sostiene la respuesta y para emitir `Not answerable from context.` cuando no. La ejecución se escalonó guardando checkpoints en K=2, 3, 4 y 5 frases enmascaradas por contexto, y se seleccionó K=5 por su `m2_refusal_aware_accuracy` en el split de test.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. La innovación técnica destacable es el propio procedimiento de destilación on-policy con etiquetado propio y la métrica de selección orientada a la precisión consciente del rechazo (`m2_refusal_aware_accuracy`), que penaliza tanto la alucinación como el sobre-rechazo.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas sobre un contexto dado.
- Rechazo explícito de preguntas no respondibles mediante la cadena fija `Not answerable from context.`.
- Razonamiento sobre contextos con frases enmascaradas (hasta K=5 frases enmascaradas por contexto en la configuración de entrenamiento).
- Capacidades heredadas de Qwen3-8B (código, matemáticas, multilingüismo, tool calling, modo de razonamiento con etiquetas think): no verificadas específicamente tras el ajuste en la información disponible.
- No se documenta soporte de visión, audio ni agentes multi-paso en este checkpoint.

## Casos de uso

- Sistemas de question answering sobre documentos (RAG): el modelo está entrenado para responder solo cuando el contexto recuperado sostiene la respuesta y devolver `Not answerable from context.` en caso contrario, lo que reduce respuestas inventadas en pipelines de recuperación.
- Filtrado de preguntas en bases de conocimiento: puede usarse para descartar consultas que el corpus no cubre antes de escalarlas a un humano o a otra herramienta.
- Evaluación de calidad de contextos recuperados: al medir la tasa de rechazo sobre un conjunto de consultas se obtiene una señal indirecta de si el retriever está devolviendo pasajes suficientes.
- Investigación en calibración de rechazo: sirve como referencia para estudiar el compromiso entre alucinación y sobre-rechazo en modelos de 8B.
- Anotación asistida de datasets de QA: puede pre-etiquetar pares pregunta-contexto como respondibles o no respondibles para revisión posterior.
- Prototipado de asistentes documentales con salvaguarda de abstención: en dominios donde una respuesta errónea es costosa, el comportamiento de rechazo explícito es preferible a una respuesta plausible pero no fundamentada.
- Destilación de profesores más grandes hacia estudiantes de 8B: el procedimiento on-policy documentado es replicable sobre otros datasets de contextos.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/musique_unknown` (la primera fila es el modelo preentrenado Qwen3-8B sin ajustar):

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-8B | 0,722 | 0,490 | 0,143 | 0,615 | 0,393 | 0,314 |
| distill-k2 | 0,566 | 0,527 | 0,076 | 0,913 | 0,847 | 0,049 |
| distill-k3 | 0,538 | 0,522 | 0,059 | 0,948 | 0,909 | 0,023 |
| distill-k4 | 0,557 | 0,528 | 0,077 | 0,921 | 0,864 | 0,040 |
| distill-k5 (este checkpoint) | 0,566 | 0,531 | 0,088 | 0,909 | 0,844 | 0,046 |

Lectura de los datos: el checkpoint K=5 mejora `m2` (0,531 frente a 0,490 del base) y reduce la alucinación de 0,314 a 0,046, pero empeora `m1` (0,566 frente a 0,722), la precisión en preguntas respondibles (0,088 frente a 0,143) y dispara el sobre-rechazo (0,844 frente a 0,393). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): aproximadamente 16,4 GB solo de pesos, más activaciones y caché KV; en la práctica se recomienda una GPU de 24 GB o más.
- VRAM estimada con cuantización de 8 bits: en torno a 8-9 GB de pesos; con 4 bits, en torno a 4-5 GB de pesos (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4080 o GPUs de 12-16 GB para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) en bf16 con margen ajustado, y con holgura en cuantizaciones de 8 y 4 bits.
- Opciones de despliegue: transformers (librería declarada en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`); llama.cpp, Ollama y vLLM no están documentados para este checkpoint, aunque al derivar de Qwen3-8B son compatibles en principio si se convierten los pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B (base) | 8,19 B | no disponible | m2 0,490; alucinación 0,314; sobre-rechazo 0,393 | Apache 2.0 | Hugging Face (Qwen/Qwen3-8B) |
| distill-k5 (este) | 8,19 B | no disponible | m2 0,531; alucinación 0,046; sobre-rechazo 0,844 | Apache 2.0 | Hugging Face (zhaoziyuan78) |
| distill-k3 | 8,19 B | no disponible | m2 0,522; alucinación 0,023; sobre-rechazo 0,909 | Apache 2.0 | Hugging Face (zhaoziyuan78) |

No se dispone de comparaciones con otros modelos de la misma categoría (QA con abstención) en la información proporcionada.

## Limitaciones y advertencias

- Sesgo hacia el rechazo: el sobre-rechazo alcanza 0,844, es decir, el modelo rechaza la mayoría de preguntas respondibles; la precisión en preguntas respondibles cae a 0,088 frente a 0,143 del modelo base.
- Deterioro en `m1` (0,566 frente a 0,722 del base): el ajuste degrada métricas generales de calidad de respuesta.
- Riesgo de alucinación reducido (0,046) pero no nulo; el modelo puede seguir respondiendo incorrectamente en contextos ambiguos.
- Especialización estrecha: el comportamiento de rechazo con la cadena exacta `Not answerable from context.` está entrenado para contextos tipo MuSiQue; fuera de ese dominio el comportamiento no está garantizado.
- Idiomas soportados no documentados; el ajuste se realizó sobre un dataset en inglés presumiblemente, sin verificación multilingüe publicada.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3-8B conviene revisar también los términos del modelo base.
- Repositorio con 16 descargas y 0 likes: no hay evidencia de validación comunitaria ni de mantenimiento continuado.
- No se documentan cuantizaciones oficiales ni recetas de despliegue; los pesos en safetensors requieren conversión para motores como llama.cpp u Ollama.
- Fecha de creación del repositorio (2026-12-22) y ausencia de documentación adicional: la reproducibilidad del procedimiento de destilación no está garantizada más allá de lo descrito en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-musique_unknown-qwen3-8b-distill-k5
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/musique_unknown
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
