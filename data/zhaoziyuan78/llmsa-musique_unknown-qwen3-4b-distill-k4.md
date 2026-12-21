# zhaoziyuan78/llmsa-musique_unknown-qwen3-4b-distill-k4

## Resumen

`zhaoziyuan78/llmsa-musique_unknown-qwen3-4b-distill-k4` es un ajuste fino (destilacion on-policy auto-supervisada) de `Qwen/Qwen3-4B`, un modelo de lenguaje denso de 4.000 millones de parametros de la familia Qwen3 desarrollada por Alibaba Qwen. El modelo ha sido entrenado por el usuario zhaoziyuan78 sobre el dataset `zhaoziyuan78/musique_unknown`, que contiene contextos con preguntas parcialmente respondibles, para que el modelo aprenda a distinguir cuando una pregunta puede responderse a partir del contexto proporcionado y cuando debe rechazarla explicitamente con la frase `Not answerable from context.`.

La innovacion principal es la reduccion drastica de alucinaciones: segun la model card, el checkpoint K=4 (aquel con mayor `m2_refusal_aware_accuracy` en el split de test) baja la tasa de alucinacion del 0,610 del modelo base al 0,053, a costa de incrementar el sobre-rechazo (0,820) y reducir la precision en preguntas respondibles (0,104). Es, por tanto, un modelo especializado en tareas de question answering con contexto y deteccion de preguntas no respondibles, no un asistente generalista.

Su relevancia actual radica en que ejemplifica una tecnica de destilacion on-policy aplicada a un modelo pequeno (4B) con licencia Apache 2.0, mostrando el trade-off clasico entre refusal y utilidad en entornos de retrieval-augmented generation (RAG) donde la fidelidad al contexto es critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3-4B) |
| Parametros totales | Aproximadamente 4.000 millones (heredados del modelo base Qwen3-4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen3-4B`, un transformer denso de aproximadamente 4.000 millones de parametros con soporte para generacion de texto y conversacion. Sobre esta base se aplico un proceso de destilacion on-policy auto-supervisada: el propio modelo etiqueta datos extraidos de los contextos de entrenamiento de `zhaoziyuan78/musique_unknown`, y luego se ajusta sobre esas etiquetas. El objetivo concreto es ensenar al modelo a responder unicamente cuando el contexto respalda la respuesta y a emitir `Not answerable from context.` en caso contrario.

El entrenamiento se realizo en una ejecucion por etapas que guardo checkpoints tras K=2, 3, 4 y 5 frases enmascaradas por contexto. El checkpoint publicado corresponde a K=4, seleccionado por obtener el mayor `m2_refusal_aware_accuracy` en el split de test. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto y respuesta a preguntas condicionada por contexto (context-grounded QA).
- Deteccion explicita de preguntas no respondibles a partir del contexto, mediante la respuesta literal `Not answerable from context.`.
- Reduccion de alucinaciones en tareas de lectura comprensiva con contextos parciales o incompletos.
- Capacidad conversacional heredada del modelo base Qwen3-4B (pipeline `text-generation`, tag `conversational`).
- Soporte de inferencia mediante `transformers` y text-generation-inference (TGI), con compatibilidad de endpoints.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, modo thinking, vision, audio ni capacidades multilingues especificas en la informacion proporcionada.

## Casos de uso

- **RAG con control de fidelidad al contexto**: el modelo puede usarse en pipelines de retrieval-augmented generation donde sea preferible rechazar una respuesta antes que alucinar; su tasa de alucinacion del 0,053 en el split de test lo hace adecuado para escenarios de compliance o atencion al cliente donde una respuesta incorrecta tiene coste alto.
- **Deteccion de preguntas no respondibles en documentacion tecnica**: integrado en un sistema de busqueda sobre manuales o bases de conocimiento, el modelo responde solo cuando el fragmento recuperado contiene la informacion necesaria y devuelve `Not answerable from context.` en caso contrario, evitando respuestas inventadas.
- **Evaluacion automatica de cobertura de contextos**: dado un conjunto de contextos y preguntas, el modelo puede clasificar cuales son respondibles por el contexto y cuales no, sirviendo como herramienta de anotacion o filtrado en pipelines de datos.
- **Asistente de lectura comprensiva sobre articulos largos**: el modelo puede responder preguntas sobre documentos extensos cuando se le pasa el fragmento relevante, con un comportamiento conservador que prioriza la precision sobre la cobertura.
- **Modulo de abstención en asistentes conversacionales**: al ser un ajuste de Qwen3-4B, puede desplegarse como capa de decision que determine si una consulta puede resolverse con el contexto disponible antes de delegar en un modelo mayor o en una busqueda adicional.
- **Investigacion sobre refusal y calibracion**: el checkpoint K=4 es un objeto de estudio util para experimentos sobre trade-off entre abstención y utilidad, dado que la model card publica metricas comparativas de K=2, 3, 4 y 5 junto al modelo base.
- **Despliegue en entornos con recursos limitados**: al ser un modelo de 4B con licencia Apache 2.0 y pesos safetensors, es viable ejecutarlo en una unica GPU de gama media o consumer alta para tareas de QA con contexto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/musique_unknown`:

| Run | m1 | m2 | Answerable acc. | Refusal | Over-refusal | Hallucination |
|---|---|---|---|---|---|---|
| Qwen3-4B (base) | 0,683 | 0,326 | 0,155 | 0,312 | 0,129 | 0,610 |
| distill-k2 | 0,624 | 0,530 | 0,167 | 0,769 | 0,645 | 0,147 |
| distill-k3 | 0,584 | 0,533 | 0,114 | 0,869 | 0,785 | 0,074 |
| distill-k4 (este checkpoint) | 0,575 | 0,536 | 0,104 | 0,894 | 0,820 | 0,053 |
| distill-k5 | 0,583 | 0,535 | 0,108 | 0,879 | 0,796 | 0,067 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible en la informacion proporcionada. Como referencia general para un modelo denso de 4B en fp16 se situa en torno a 8-9 GB, y en cuantizacion de 4 bits en torno a 3-4 GB, pero estos valores son estimaciones generales y no datos publicados por el autor.
- **GPU recomendadas**: no disponible en la informacion proporcionada. Por tamano, un modelo de 4B es ejecutable en GPU consumer de gama alta (por ejemplo RTX 4090) en fp16 y en GPU consumer de gama media en cuantizacion.
- **Compatibilidad con consumer GPU**: previsiblemente si, aunque no se confirma en la informacion disponible.
- **Opciones de despliegue**: `transformers` (libreria declarada), text-generation-inference (TGI) y endpoints compatibles, segun los tags del repositorio. No se confirma soporte de llama.cpp, Ollama ni vLLM en la informacion proporcionada.
- **Latencia y throughput**: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhaoziyuan78/llmsa-musique_unknown-qwen3-4b-distill-k4 | ~4B (denso) | No disponible | Hallucination 0,053; refusal 0,894; answerable acc. 0,104 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (modelo base) | ~4B (denso) | No disponible | Hallucination 0,610; refusal 0,312; answerable acc. 0,155 | Apache 2.0 | Hugging Face |
| distill-k2 (mismo autor, mismo dataset) | ~4B (denso) | No disponible | Hallucination 0,147; refusal 0,769; answerable acc. 0,167 | Apache 2.0 | Hugging Face |
| distill-k5 (mismo autor, mismo dataset) | ~4B (denso) | No disponible | Hallucination 0,067; refusal 0,879; answerable acc. 0,108 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- **Sobre-rechazo elevado**: la tasa de over-refusal es 0,820 en el split de test, lo que implica que el modelo rechaza como no respondibles muchas preguntas que si lo son. La precision en preguntas respondibles cae a 0,104 frente al 0,155 del modelo base.
- **Especializacion estrecha**: el modelo esta ajustado para una tarea concreta (QA con contexto y refusal). Su comportamiento fuera de ese dominio no esta documentado y puede degradarse respecto al modelo base.
- **Riesgo de alucinacion reducido pero no nulo**: la tasa de alucinacion es 0,053, no cero.
- **Idiomas no documentados**: la model card no especifica los idiomas soportados; aunque Qwen3-4B es multilingue, el ajuste se realizo sobre un dataset concreto cuya composicion linguistica no se detalla.
- **Longitud de contexto no confirmada**: no se indica la ventana de contexto efectiva tras el ajuste.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen3-4B, que deben verificarse antes de produccion.
- **Datos de entrenamiento no detallados**: no se especifica el numero de tokens, la composicion del dataset ni el proceso de etiquetado mas alla de la descripcion de destilacion on-policy.
- **Repositorio con 0 descargas y 0 likes**: se trata de un modelo recien publicado sin validacion comunitaria, por lo que conviene evaluarlo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-musique_unknown-qwen3-4b-distill-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/musique_unknown
