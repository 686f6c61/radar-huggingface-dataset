# zhaoziyuan78/llmsa-hotpot_unknown-qwen3-4b-distill-k5

## Resumen

`zhaoziyuan78/llmsa-hotpot_unknown-qwen3-4b-distill-k5` es un ajuste fino de `Qwen/Qwen3-4B` obtenido mediante autodestilacion on-policy sobre el conjunto de datos `zhaoziyuan78/hotpot_unknown`. El objetivo es ensenar al modelo a responder unicamente cuando el contexto proporcionado respalda la respuesta y a rechazar explicitamente la pregunta con la cadena `Not answerable from context.` cuando no es asi.

El proyecto forma parte de una ejecucion por etapas que guardo checkpoints tras enmascarar K=2, 3, 4 y 5 frases por contexto; este checkpoint (K=5) es el que obtuvo el mayor `m2_refusal_aware_accuracy` en el split de test. La relevancia practica reside en la reduccion de alucinaciones: frente al modelo base, la tasa de alucinacion baja de 0,476 a 0,216 y la tasa de rechazo sube de 0,133 a 0,385, a costa de un aumento del sobre-rechazo (de 0,027 a 0,227).

El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con pipeline de generacion de texto y compatibilidad con text-generation-inference y endpoints. El repositorio ocupa 8,8 GB. No se han publicado datos sobre idiomas soportados ni sobre la longitud de contexto efectiva tras el ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas y atencion no disponibles) |
| Parametros totales | No disponible (el nombre del modelo indica Qwen3-4B, pero el recuento no esta verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-4B`, un transformer de la familia Qwen3, y se somete a autodestilacion on-policy: el propio modelo etiqueta datos a partir de los contextos de entrenamiento de `zhaoziyuan78/hotpot_unknown`, y esos datos se usan despues para ajustar el modelo. La tarea consiste en responder preguntas que el contexto respalda y emitir `Not answerable from context.` en caso contrario.

La ejecucion fue por etapas y guardo checkpoints tras enmascarar K=2, 3, 4 y 5 frases por contexto. El checkpoint K=5 es el seleccionado por maximizar `m2_refusal_aware_accuracy` en test. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles (el dataset de entrenamiento es HotpotQA, en ingles).
- Respuesta a preguntas condicionada al contexto (question answering extractivo/generativo).
- Rechazo explicito cuando la respuesta no es deducible del contexto, mediante la cadena fija `Not answerable from context.`.
- Razonamiento multi-paso limitado al contexto proporcionado (el dataset HotpotQA es de razonamiento multi-salto).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: el modelo base Qwen3 lo soporta, pero no se documenta en esta ficha si el ajuste preserva etiquetas think.

## Casos de uso

- Sistemas de QA sobre documentacion interna: el modelo responde preguntas apoyadas en fragmentos de contexto y rechaza las que no lo estan, lo que reduce respuestas inventadas en bases de conocimiento corporativas.
- Deteccion de preguntas fuera de alcance en asistentes RAG: al devolver `Not answerable from context.`, permite enrutar la consulta a un humano o a otra fuente cuando el retriever no ha recuperado evidencia suficiente.
- Evaluacion de pipelines de recuperacion: sirve como componente de control para medir si el contexto recuperado es suficiente para responder, separando fallos de retrieval de fallos de generacion.
- Filtrado de preguntas no respondibles en conjuntos de datos: util para anotar automaticamente pares pregunta-contexto como respondibles o no respondibles antes de entrenar otros modelos.
- Investigacion sobre calibracion de rechazo: el checkpoint permite estudiar el compromiso entre tasa de rechazo y sobre-rechazo (0,385 frente a 0,227 en test) en modelos pequenos.
- Despliegue en entornos con recursos limitados: al derivar de un modelo de 4B, puede servirse en GPUs de consumo con cuantizacion, siempre que se valide el comportamiento de rechazo tras cuantizar.
- Generacion de respuestas con abstención en dominios regulados: en escenarios donde una respuesta incorrecta tiene coste alto, el rechazo explicito es preferible a una alucinacion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/hotpot_unknown`:

| Run | m1 | m2 | Answerable acc. | Refusal | Over-refusal | Hallucination |
|---|---|---|---|---|---|---|
| Qwen3-4B (base) | 0,709 | 0,507 | 0,642 | 0,133 | 0,027 | 0,476 |
| distill-k2 | 0,720 | 0,636 | 0,669 | 0,347 | 0,194 | 0,245 |
| distill-k3 | 0,692 | 0,620 | 0,631 | 0,388 | 0,250 | 0,228 |
| distill-k4 | 0,710 | 0,641 | 0,644 | 0,398 | 0,244 | 0,210 |
| distill-k5 (este checkpoint) | 0,717 | 0,645 | 0,655 | 0,385 | 0,227 | 0,216 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas m1 y m2 no se definen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 8,8 GB en safetensors; el modelo base es Qwen3-4B, pero no se confirma el recuento de parametros ni el tipo de precision de los pesos.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; depende del recuento real de parametros y de la cuantizacion aplicada, datos no disponibles.
- Opciones de despliegue: transformers, text-generation-inference (segun los tags del repositorio) y endpoints compatibles. No se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (distill-k5) | No disponible (base Qwen3-4B) | No disponible | m2 0,645; refusal 0,385; hallucination 0,216 | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | No disponible | No disponible | m2 0,507; refusal 0,133; hallucination 0,476 | Apache 2.0 | Hugging Face |
| distill-k4 | No disponible (base Qwen3-4B) | No disponible | m2 0,641; refusal 0,398; hallucination 0,210 | Apache 2.0 | Hugging Face |
| distill-k2 | No disponible (base Qwen3-4B) | No disponible | m2 0,636; refusal 0,347; hallucination 0,245 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el ajuste se realiza sobre HotpotQA, en ingles, por lo que el comportamiento en otros idiomas o dominios no esta caracterizado.
- Riesgo de alucinacion: persiste en un 21,6 % de los casos en el split de test, aunque es menos de la mitad que en el modelo base (47,6 %).
- Sobre-rechazo elevado: un 22,7 % de las preguntas respondibles se rechazan, lo que puede degradar la experiencia en produccion si no se ajusta el umbral o se valida en el dominio objetivo.
- La cadena de rechazo es fija (`Not answerable from context.`); cualquier sistema que consuma el modelo debe esperar exactamente ese texto o implementar una comparacion robusta.
- Contexto e idiomas: no hay datos publicados sobre la ventana de contexto efectiva tras el ajuste ni sobre el soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios terminos que deben revisarse.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de uso en produccion ni de validacion independiente.
- No se documenta el efecto de la cuantizacion sobre la tasa de rechazo; conviene reevaluar tras cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-hotpot_unknown-qwen3-4b-distill-k5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zhaoziyuan78/hotpot_unknown
