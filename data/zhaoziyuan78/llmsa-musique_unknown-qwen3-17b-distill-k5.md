# zhaoziyuan78/llmsa-musique_unknown-qwen3-17b-distill-k5

## Resumen

`zhaoziyuan78/llmsa-musique_unknown-qwen3-17b-distill-k5` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3-1.7B` de Alibaba, especializado en una tarea muy concreta: responder preguntas cuando el contexto proporcionado contiene la información necesaria y rechazar explícitamente la respuesta con la cadena `Not answerable from context.` cuando el contexto no la respalda. El autor, `zhaoziyuan78`, aplica una destilación sobre política (on-policy self-distillation) usando datos que el propio modelo etiquetó a partir de los contextos de entrenamiento del dataset `zhaoziyuan78/musique_unknown`.

Se trata de un experimento de investigación orientado a reducir la alucinación mediante el entrenamiento en el rechazo (refusal awareness), no de un modelo generalista. El checkpoint publicado corresponde a la iteración K=5 de un entrenamiento por etapas (K=2, 3, 4 y 5), seleccionado por obtener el mejor valor de `m2_refusal_aware_accuracy` en el split de test. El modelo tiene 2.031.739.904 parámetros y un tamaño de repositorio de 4,1 GB en formato safetensors.

Su relevancia radica en que aborda un problema clásico de los LLM en tareas de question answering sobre contexto (RAG, lectura comprensiva): la tendencia a inventar respuestas cuando el contexto es insuficiente. Los resultados publicados muestran una reducción drástica de la tasa de alucinación (de 0,198 a 0,048) a costa de un aumento considerable del sobre-rechazo (de 0,664 a 0,878).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, decoder-only) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-1.7B`, un transformer decoder-only de la familia Qwen3 con 1,7 mil millones de parámetros nominales (2.031.739.904 parámetros reales según los metadatos del Hub). No se ha modificado la arquitectura base; el trabajo consiste en un ajuste fino mediante destilación sobre política (on-policy self-distillation) sobre datos generados por el propio modelo a partir de los contextos de entrenamiento del dataset `zhaoziyuan78/musique_unknown`.

El procedimiento de entrenamiento se organiza en etapas con distinto número de frases enmascaradas por contexto (K=2, 3, 4 y 5). En cada etapa se guarda un checkpoint; el publicado aquí es el de K=5, elegido por maximizar `m2_refusal_aware_accuracy` en el split de test. El objetivo del entrenamiento es doble: responder correctamente cuando el contexto respalda la respuesta y emitir la cadena exacta `Not answerable from context.` cuando no. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y respuesta a preguntas condicionada por contexto (context-grounded QA).
- Rechazo explícito ante preguntas no respondibles desde el contexto, mediante la cadena literal `Not answerable from context.`.
- Modo conversacional (tag `conversational` en el Hub).
- Compatible con `text-generation-inference` y `endpoints_compatible`, lo que permite despliegue vía TGI y endpoints gestionados.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Sistemas RAG con control de abstención**: el modelo puede integrarse en un pipeline de recuperación aumentada donde, tras recuperar fragmentos de un corpus, se le pide responder solo si el contexto lo permite. Su tasa de alucinación de 0,048 en el split de test lo hace adecuado para escenarios donde una respuesta inventada es más costosa que un rechazo.
- **Asistentes de atención al cliente sobre base documental**: ante consultas de usuarios y fragmentos de manuales o políticas internas, el modelo responde cuando la documentación cubre la pregunta y deriva a un humano (rechazo) cuando no. El sobre-rechazo de 0,878 es un caveat importante que obliga a calibrar el umbral de derivación.
- **Verificación de afirmaciones contra fuentes**: dado un texto de referencia y una afirmación, el modelo puede comprobar si el contexto la respalda o debe marcarla como no verificable, útil en pipelines de fact-checking interno.
- **Extracción de respuestas en lectura comprensiva**: para tareas de question answering sobre documentos largos (contratos, informes técnicos), el modelo devuelve la respuesta cuando está en el texto y señala la falta de evidencia cuando no.
- **Filtrado de preguntas en encuestas o formularios**: el modelo puede descartar preguntas que el material de referencia no permite responder, evitando que el sistema genere contenido no fundamentado.
- **Evaluación de calidad de datasets de QA**: el checkpoint puede usarse como anotador automático para marcar pares pregunta-contexto no respondibles, dado que fue entrenado precisamente con ese criterio.
- **Prototipado de investigación en alucinación**: por su tamaño reducido (2,03 mil millones de parámetros) y licencia Apache 2.0, es adecuado como banco de pruebas para estudiar el equilibrio entre rechazo y sobre-rechazo en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de `zhaoziyuan78/musique_unknown` (la primera fila es el modelo preentrenado sin ajustar):

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-1.7B | 0.606 | 0.470 | 0.066 | 0.769 | 0.664 | 0.198 |
| distill-k2 | 0.546 | 0.506 | 0.039 | 0.927 | 0.881 | 0.053 |
| distill-k3 | 0.536 | 0.505 | 0.038 | 0.936 | 0.900 | 0.045 |
| distill-k4 | 0.551 | 0.512 | 0.058 | 0.915 | 0.864 | 0.056 |
| distill-k5 (este checkpoint) | 0.549 | 0.513 | 0.051 | 0.927 | 0.878 | 0.048 |

Lectura de los datos: el checkpoint K=5 mejora `m2` (0,470 → 0,513) y reduce la alucinación de 0,198 a 0,048, pero también reduce la precisión en preguntas respondibles (0,066 → 0,051) y dispara el sobre-rechazo (0,664 → 0,878). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 2,03 mil millones de parámetros, en fp16 se requieren aproximadamente 4-5 GB de VRAM; en int8, unos 2,5-3 GB; en int4 (GGUF Q4), alrededor de 1,5-2 GB. Estas cifras son estimaciones basadas en el tamaño de los pesos, no datos publicados por el autor.
- **GPU recomendadas**: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070); para mayor throughput, A10, L4, A100 o H100.
- **Consumer GPU**: sí cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, incluso en fp16, y con holgura en cuantizaciones de 4 y 8 bits.
- **Opciones de despliegue**: transformers (librería nativa del repo), text-generation-inference (tag `text-generation-inference` en el Hub), endpoints compatibles; llama.cpp/Ollama no están documentados por el autor, pero al ser un Qwen3 estándar serían viables convirtiendo los pesos a GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (distill-k5) | 2,03 B | No disponible | Ajuste fino para rechazo en QA sobre contexto | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (base) | 1,7 B nominales | No disponible | Modelo generalista de generación de texto | Apache 2.0 | Hugging Face |
| distill-k4 (mismo autor) | 2,03 B | No disponible | Variante K=4 del mismo entrenamiento | Apache 2.0 | Hugging Face |

Frente al base Qwen3-1.7B, este checkpoint sacrifica precisión en preguntas respondibles (0,066 → 0,051) a cambio de reducir la alucinación casi cuatro veces (0,198 → 0,048). Frente a distill-k4, K=5 tiene mejor `m2_refusal_aware_accuracy` (0,513 frente a 0,512) pero peor `answerable acc.` (0,051 frente a 0,058) y mayor sobre-rechazo (0,878 frente a 0,864). No se dispone de comparativas con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Sobre-rechazo elevado**: la tasa de sobre-rechazo es de 0,878, lo que significa que el modelo rechaza muchas preguntas que sí eran respondibles. En producción esto implica derivar o bloquear consultas válidas con frecuencia.
- **Precisión baja en preguntas respondibles**: la `answerable acc.` es de 0,051, muy inferior a la del modelo base (0,066). El checkpoint prioriza la abstención sobre la respuesta correcta.
- **Riesgo de alucinación**: aunque reducido a 0,048 en el split de test, no es cero; en dominios distintos al dataset de entrenamiento el comportamiento puede degradarse.
- **Sesgos conocidos**: no documentados en la información disponible.
- **Idiomas**: no se especifican; el dataset de entrenamiento (`musique_unknown`) y la cadena de rechazo están en inglés, por lo que el comportamiento en castellano u otros idiomas no está garantizado.
- **Contexto**: la longitud máxima de contexto no está documentada; el rendimiento más allá de la longitud usada en entrenamiento es desconocido.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero el modelo es un experimento de investigación sin garantías de robustez en producción.
- **Madurez**: 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en producción ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-musique_unknown-qwen3-17b-distill-k5
- Dataset de entrenamiento: https://huggingface.co/datasets/zhaoziyuan78/musique_unknown
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
