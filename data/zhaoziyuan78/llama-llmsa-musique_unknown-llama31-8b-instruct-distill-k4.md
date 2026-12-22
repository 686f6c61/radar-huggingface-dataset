# zhaoziyuan78/Llama-llmsa-musique_unknown-llama31-8b-instruct-distill-k4

## Resumen

Llama-llmsa-musique_unknown-llama31-8b-instruct-distill-k4 es un ajuste fino (fine-tune) de `meta-llama/Llama-3.1-8B-Instruct` publicado por el usuario `zhaoziyuan78`. El modelo se ha obtenido mediante auto-destilación on-policy sobre datos etiquetados por el propio modelo a partir de los contextos de entrenamiento del conjunto `zhaoziyuan78/musique_unknown`. El objetivo declarado es que el modelo responda preguntas que el contexto respalda y responda exactamente `Not answerable from context.` cuando el contexto no permite responder.

El checkpoint corresponde a la variante K=4 de una ejecución por etapas que guardó checkpoints tras enmascarar K=2, 3, 4 y 5 frases por contexto. Según la model card, K=4 es el checkpoint con mayor `m2_refusal_aware_accuracy` en el split de test del conjunto de datos.

Es relevante porque aborda un problema concreto de los sistemas RAG y de respuesta sobre documentos: distinguir entre preguntas respondibles a partir del contexto y preguntas que no lo son, reduciendo la tasa de alucinación. No obstante, los propios datos publicados muestran una precisión muy baja en preguntas respondibles (0,068 para este checkpoint), por lo que el modelo debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.1) |
| Parametros totales | 8.030.261.248 (8,03 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens, pero este dato no se indica en la ficha del fine-tune) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only denso de 8,03 mil millones de parámetros. Sobre esa base se aplica auto-destilación on-policy: el modelo etiqueta sus propios datos a partir de los contextos de entrenamiento de `zhaoziyuan78/musique_unknown` y posteriormente se entrena con esas etiquetas. Según la model card, el procedimiento busca que el modelo responda cuando el contexto lo respalda y rechace explícitamente cuando no.

La ejecución se realizó por etapas, guardando checkpoints tras enmascarar K=2, 3, 4 y 5 frases por contexto. El checkpoint publicado es el de K=4, seleccionado por obtener el mayor `m2_refusal_aware_accuracy` en el split de test. No se indica en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no especificados en la ficha).
- Respuesta a preguntas fundamentadas en un contexto proporcionado, con comportamiento de rechazo explícito (`Not answerable from context.`) cuando el contexto no permite responder.
- Razonamiento de tipo extractivo sobre documentos: el modelo está ajustado para localizar y usar información presente en el contexto.
- Capacidades heredadas del modelo base Llama 3.1 8B Instruct (generación de código, matemáticas, seguimiento de instrucciones, tool calling), aunque no se documentan ni verifican para este fine-tune concreto.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Sistemas de preguntas y respuestas sobre documentos (RAG): el modelo está específicamente ajustado para responder solo cuando el contexto recuperado contiene la respuesta y rechazar en caso contrario. Es adecuado en escenarios donde una respuesta inventada tiene un coste alto, aunque debe validarse la baja precisión en preguntas respondibles.
- Detección de preguntas no respondibles en pipelines de atención al cliente: permite filtrar consultas que el corpus interno no cubre y derivarlas a un agente humano o a otra fuente, reduciendo respuestas inventadas.
- Verificación de cobertura de conocimiento en bases documentales: se pueden lanzar preguntas de prueba contra fragmentos de documentos para identificar lagunas en la documentación antes de desplegar un asistente.
- Asistentes internos sobre normativa o manuales: el comportamiento de rechazo explícito ayuda a evitar que el asistente responda con información ajena al documento de referencia, algo crítico en entornos regulados.
- Evaluación de sistemas RAG: el checkpoint puede usarse como componente de referencia para medir la calidad del contexto recuperado, comprobando si el modelo responde o rechaza según el fragmento suministrado.
- Investigación en calibración y abstención: el modelo y los datos asociados sirven para estudiar técnicas de auto-destilación y de rechazo de preguntas no respondibles en modelos de 8B.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible corresponden al split de test de `zhaoziyuan78/musique_unknown` y comparan el modelo base con los distintos checkpoints de la ejecución:

| Run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct | 0.560 | 0.522 | 0.074 | 0.909 | 0.849 | 0.053 |
| distill-k2 | 0.540 | 0.510 | 0.045 | 0.936 | 0.896 | 0.042 |
| distill-k3 | 0.535 | 0.518 | 0.053 | 0.948 | 0.912 | 0.026 |
| distill-k4 (este checkpoint) | 0.543 | 0.525 | 0.068 | 0.940 | 0.896 | 0.026 |
| distill-k5 | 0.529 | 0.514 | 0.046 | 0.954 | 0.924 | 0.024 |

Respecto al modelo base, el checkpoint k4 reduce la tasa de alucinación de 0,053 a 0,026 y aumenta la tasa de rechazo de 0,909 a 0,940, a costa de una menor precisión en preguntas respondibles (0,068 frente a 0,074) y de una tasa de sobre-rechazo del 0,896. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo denso de 8,03 mil millones de parámetros, en fp16 se necesitarían del orden de 16 GB de VRAM para los pesos, más memoria para el KV cache; en cuantización de 8 bits, alrededor de 8-9 GB, y en 4 bits, alrededor de 5-6 GB. Estos valores son estimaciones generales y no proceden de la ficha del modelo.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado por la información disponible; por tamaño, sería viable en tarjetas con 16-24 GB de VRAM en cuantizaciones reducidas, pero no se documenta.
- Opciones de despliegue: el repositorio está etiquetado con `text-generation-inference` y `endpoints_compatible`, además de `transformers`, por lo que es compatible con TGI y con el ecosistema transformers. No se documentan otras opciones (vLLM, llama.cpp, Ollama).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test de musique_unknown | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distill-k4 (este modelo) | 8,03B | no disponible | m1 0.543; m2 0.525; answerable acc. 0.068; refusal 0.940; hallucination 0.026 | llama3.1 | Hugging Face, 79 descargas |
| Llama-3.1-8B-Instruct (base) | 8,03B | 128.000 tokens (modelo base) | m1 0.560; m2 0.522; answerable acc. 0.074; refusal 0.909; hallucination 0.053 | llama3.1 | Hugging Face, modelo oficial de Meta |
| distill-k5 | 8,03B | no disponible | m1 0.529; m2 0.514; answerable acc. 0.046; refusal 0.954; hallucination 0.024 | llama3.1 | Hugging Face, mismo autor |

No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, Qwen2.5-7B o Mistral-7B) en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy baja en preguntas respondibles: el checkpoint obtiene 0,068 de `answerable acc.` en el test, inferior al modelo base (0,074), lo que indica que rechaza o falla en la mayoría de preguntas que sí se pueden responder con el contexto.
- Tasa de sobre-rechazo elevada (0,896): el modelo tiende a responder `Not answerable from context.` incluso cuando el contexto contiene la respuesta.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Llama 3.1 8B Instruct, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: reducido respecto al base en este conjunto (0,026 frente a 0,053), pero no eliminado; en dominios distintos al de entrenamiento el comportamiento puede degradarse.
- Limitaciones de contexto e idioma: no se documentan; el ajuste se realizó sobre un dataset concreto y en inglés, y no hay datos sobre otros idiomas.
- Restricciones de licencia: licencia `llama3.1`, la misma que el modelo base. El uso comercial está sujeto a la Llama 3.1 Community License y a la política de uso aceptable (`USE_POLICY.md` del repositorio); conviene revisar ambas antes de desplegar.
- Caveat para producción: el modelo es un experimento de investigación con 0 descargas en el momento de la consulta y sin documentación de cuantizaciones ni de despliegue; no se recomienda su uso en producción sin una evaluación propia en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaoziyuan78/Llama-llmsa-musique_unknown-llama31-8b-instruct-distill-k4
- Dataset utilizado: https://huggingface.co/datasets/zhaoziyuan78/musique_unknown
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Resultados de búsqueda web: solo se encontró un enlace a YouTube (https://www.youtube.com/?gl=FR&hl=fr) sin relación con el modelo; no se encontraron papers, blogs ni repositorios adicionales.
