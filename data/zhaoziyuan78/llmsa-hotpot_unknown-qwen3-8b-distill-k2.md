# zhaoziyuan78/llmsa-hotpot_unknown-qwen3-8b-distill-k2

## Resumen

`zhaoziyuan78/llmsa-hotpot_unknown-qwen3-8b-distill-k2` es un ajuste fino por autodestilacion on-policy del modelo base Qwen/Qwen3-8B (8.190.735.360 parametros), publicado por el usuario zhaoziyuan78 bajo licencia Apache 2.0. El entrenamiento se realizo sobre el dataset `zhaoziyuan78/hotpot_unknown`, generado a partir de contextos de entrenamiento etiquetados por el propio modelo, con el objetivo de que el modelo responda solo cuando el contexto respalda la respuesta y devuelva la cadena literal `Not answerable from context.` en caso contrario.

La motivacion del modelo es reducir la tasa de alucinacion en tareas de respuesta a preguntas con contexto (QA extractivo): el checkpoint publicado corresponde a la iteracion con K=2 frases enmascaradas por contexto de una ejecucion escalonada que guardo checkpoints en K=2, 3, 4 y 5, seleccionado por obtener el mayor `m2_refusal_aware_accuracy` en el split de test. Es relevante ahora porque ejemplifica una tecnica de alineacion ligera (autodestilacion con etiquetas propias) que mejora de forma medible la precision en respuestas contestables (de 0.584 a 0.758) y reduce la alucinacion (de 0.327 a 0.236) sin cambiar la arquitectura ni el tamano del modelo base.

El modelo hereda la arquitectura, ventana de contexto y capacidades multilingues de Qwen3-8B, aunque la model card no documenta de forma explicita esos parametros para este checkpoint concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3 (heredada de Qwen/Qwen3-8B); detalles finos no disponibles en la informacion proporcionada |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | No disponible en la informacion proporcionada (el campo `languages` del Hub esta vacio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 16.4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso de aproximadamente 8.190 millones de parametros. Sobre esa base se aplico autodestilacion on-policy: el propio modelo etiqueto los contextos de entrenamiento de `zhaoziyuan78/hotpot_unknown` y se ajusto con esas etiquetas. La tarea definida consiste en responder preguntas que el contexto respalda y emitir exactamente `Not answerable from context.` cuando el contexto no basta para responder.

La ejecucion se estructuro en una fase escalonada que guardo checkpoints para K=2, 3, 4 y 5 frases enmascaradas por contexto. El checkpoint publicado (K=2) fue el seleccionado por maximizar `m2_refusal_aware_accuracy` en el split de test. No se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas adicionales como RLHF o DPO; los tags del Hub indican `base_model:finetune:Qwen/Qwen3-8B`, lo que confirma ajuste fino sobre el modelo base.

## Capacidades

- Generacion de texto conversacional y respuesta a preguntas con contexto (`pipeline_tag: text-generation`, tag `conversational`).
- Comportamiento de rechazo calibrado: devuelve `Not answerable from context.` cuando la respuesta no esta respaldada por el contexto, capacidad entrenada explicitamente mediante autodestilacion.
- Reduccion de alucinacion en QA extractivo: la metrica `hallucination` baja de 0.327 (modelo base) a 0.236 en el split de test.
- Razonamiento y capacidades heredadas de Qwen3-8B (codigo, matematicas, multilingue, tool calling): no verificadas ni documentadas de forma especifica para este checkpoint en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada (campo `languages` vacio).
- Compatibilidad con Text Generation Inference y endpoints compatibles (tags `text-generation-inference`, `endpoints_compatible`).

## Casos de uso

- Sistemas de QA sobre documentacion interna: el modelo puede recibir un contexto (manuales, politicas, articulos) y una pregunta, y responder solo si el contexto lo respalda; su entrenamiento especifico de rechazo (`Not answerable from context.`) permite integrarlo en pipelines que necesitan saber cuando derivar a un humano en lugar de inventar.
- RAG con control de alucinacion: en un pipeline de recuperacion aumentada, el modelo actua como generador final y emite el rechazo cuando los fragmentos recuperados no contienen la respuesta, reduciendo respuestas falsas (hallucination 0.236 frente a 0.327 del base).
- Evaluacion de calidad de contextos: el modelo puede usarse como juez para detectar si un fragmento de texto contiene suficiente informacion para responder una pregunta, aprovechando su comportamiento de rechazo entrenado.
- Atencion al cliente con base de conocimiento: integrado sobre una base documental, responde consultas frecuentes y devuelve la cadena de rechazo cuando la consulta queda fuera del ambito documentado, evitando respuestas no fundamentadas.
- Investigacion en alineacion y autodestilacion: el checkpoint y sus metricas publicadas (m1, m2, answerable acc., refusal, over-refusal, hallucination para K=2..5) sirven como referencia reproducible para estudiar el equilibrio entre rechazo y sobre-rechazo en modelos de 8B.
- Generacion de conjuntos de datos de rechazo: el modelo puede etiquetar contextos y preguntas para construir datasets de entrenamiento con ejemplos positivos y negativos de respuesta, replicando el proceso de autodestilacion usado en su propio entrenamiento.
- Despliegue en entornos con requisitos de licencia permisiva: al estar bajo Apache 2.0 y ser un modelo de 8B, es apto para uso comercial en infraestructura propia o gestionada, siempre que se respeten las condiciones de la licencia.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/hotpot_unknown`:

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-8B (base) | 0.787 | 0.604 | 0.584 | 0.318 | 0.115 | 0.327 |
| distill-k2 (este checkpoint) | 0.770 | 0.694 | 0.758 | 0.302 | 0.116 | 0.236 |
| distill-k3 | 0.704 | 0.642 | 0.569 | 0.496 | 0.330 | 0.157 |
| distill-k4 | 0.728 | 0.664 | 0.631 | 0.440 | 0.264 | 0.175 |
| distill-k5 | 0.718 | 0.656 | 0.609 | 0.463 | 0.291 | 0.167 |

Observaciones: el checkpoint K=2 mejora la precision en preguntas contestables (0.758 frente a 0.584 del base) y reduce la alucinacion (0.236 frente a 0.327), manteniendo el sobre-rechazo practicamente igual (0.116 frente a 0.115). Los checkpoints K=3, 4 y 5 reducen mas la alucinacion (hasta 0.157 en K=3) pero a costa de un sobre-rechazo mucho mayor (0.330 en K=3), lo que explica la seleccion de K=2 por `m2_refusal_aware_accuracy`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16.4 GB de pesos, por lo que se necesitan del orden de 18-20 GB de VRAM incluyendo overhead de activaciones y cache KV.
- Cuantizacion a 8 bits: aproximadamente 8-9 GB de VRAM; cuantizacion a 4 bits: aproximadamente 4-5 GB de VRAM (estimaciones basadas en el numero de parametros; no hay cuantizaciones publicadas en el repo).
- GPU recomendadas para fp16: NVIDIA A100 (40/80 GB), H100, L40S, A10G (24 GB) o RTX 4090 (24 GB).
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 con margen ajustado, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria declarada), Text Generation Inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp u Ollama no estan documentados en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distill-k2 (este checkpoint) | 8.190.735.360 | No disponible | answerable acc. 0.758; hallucination 0.236; over-refusal 0.116 | Apache 2.0 | Hugging Face (repo zhaoziyuan78/llmsa-hotpot_unknown-qwen3-8b-distill-k2) |
| Qwen/Qwen3-8B (base) | 8.190.735.360 | No disponible en la informacion proporcionada | answerable acc. 0.584; hallucination 0.327; over-refusal 0.115 | Apache 2.0 | Hugging Face |
| distill-k3 (misma ejecucion) | 8.190.735.360 | No disponible | answerable acc. 0.569; hallucination 0.157; over-refusal 0.330 | Apache 2.0 | No disponible como repo independiente en la informacion proporcionada |
| distill-k4 (misma ejecucion) | 8.190.735.360 | No disponible | answerable acc. 0.631; hallucination 0.175; over-refusal 0.264 | Apache 2.0 | No disponible como repo independiente en la informacion proporcionada |
| distill-k5 (misma ejecucion) | 8.190.735.360 | No disponible | answerable acc. 0.609; hallucination 0.167; over-refusal 0.291 | Apache 2.0 | No disponible como repo independiente en la informacion proporcionada |

La comparativa se limita al modelo base y a los demas checkpoints de la misma ejecucion, ya que no se dispone de datos de benchmarks de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base Qwen3-8B, puede arrastrar los sesgos de sus datos de preentrenamiento.
- Riesgo de alucinacion: aunque se reduce respecto al base (0.236 frente a 0.327 en el split de test), sigue existiendo; el modelo no es inmune a respuestas no respaldadas por el contexto.
- Sobre-rechazo: el modelo puede rechazar preguntas que si son contestables (tasa de over-refusal de 0.116 en el split de test, similar al base); en otros dominios este comportamiento podria variar.
- Limitaciones de contexto o idioma: el campo `languages` del Hub esta vacio y la model card no documenta idiomas ni longitud de contexto; el entrenamiento se realizo sobre un dataset especifico (`hotpot_unknown`) y el comportamiento de rechazo puede no generalizar fuera de ese dominio.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con las obligaciones habituales de atribucion y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para produccion: el repo tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-21), sin validacion externa conocida; no hay cuantizaciones publicadas ni resultados de benchmarks estandar; conviene validar el comportamiento de rechazo en el dominio objetivo antes de desplegarlo.
- El modelo devuelve una cadena de rechazo literal en ingles (`Not answerable from context.`), lo que puede requerir postprocesado si la aplicacion espera otro formato o idioma.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-hotpot_unknown-qwen3-8b-distill-k2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/zhaoziyuan78/hotpot_unknown
- No se han encontrado en la informacion proporcionada otros enlaces (papers, blogs, repositorios o demos).
