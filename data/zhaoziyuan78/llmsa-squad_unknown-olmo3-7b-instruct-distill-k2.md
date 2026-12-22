# zhaoziyuan78/llmsa-squad_unknown-olmo3-7b-instruct-distill-k2

## Resumen

`zhaoziyuan78/llmsa-squad_unknown-olmo3-7b-instruct-distill-k2` es un ajuste fino por autodestilacion on-policy de `allenai/Olmo-3-7B-Instruct`, publicado por el usuario zhaoziyuan78. El modelo se ha entrenado sobre el conjunto `zhaoziyuan78/squad_unknown`, en el que el propio modelo etiqueta contextos de entrenamiento con preguntas que pueden responderse o no a partir del contexto. El objetivo es que el modelo responda cuando la respuesta esta respaldada por el contexto y devuelva literalmente `Not answerable from context.` cuando no lo esta.

El checkpoint corresponde a una ejecucion escalonada que guardo pesos tras enmascarar K=2, 3, 4 y 5 frases por contexto; este es el de K=2, seleccionado por obtener el mayor `m2_refusal_aware_accuracy` en el split de test. La relevancia practica esta en la mitigacion de alucinaciones en tareas extractivas: frente al modelo base, la precision en preguntas respondibles sube de 0,112 a 0,585 y la tasa de alucinacion baja de 0,389 a 0,183, manteniendo una tasa de rechazo (refusal) del 0,531.

El modelo hereda la arquitectura y el tamano de Olmo-3-7B-Instruct (7.298.011.136 parametros en los metadatos del Hub, repo de 14,6 GB en safetensors) y se distribuye bajo licencia Apache 2.0. No hay informacion publicada sobre longitud de contexto, idiomas soportados ni cuantizaciones en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de `allenai/Olmo-3-7B-Instruct`, familia Olmo 3) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/Olmo-3-7B-Instruct` y se somete a autodestilacion on-policy sobre datos etiquetados por el propio modelo a partir de los contextos de entrenamiento de `zhaoziyuan78/squad_unknown`. La tarea consiste en responder preguntas cuando el contexto las respalda y emitir la cadena `Not answerable from context.` en caso contrario. El entrenamiento se organizo en una ejecucion escalonada que guardo checkpoints tras enmascarar K=2, 3, 4 y 5 frases por contexto; este checkpoint es el de K=2, elegido por maximizar `m2_refusal_aware_accuracy` en el split de test.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion completa del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada del modelo base.
- Respuesta extractiva a preguntas con control de rechazo: responde si el contexto lo respalda y devuelve `Not answerable from context.` si no.
- Reduccion de alucinaciones en tareas de QA sobre contexto, con tasa de alucinacion de 0,183 en el split de test.
- Capacidad de abstenerse ante preguntas no respondibles (refusal de 0,531, sobre-rechazo de 0,208).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Sistemas de QA extractivo sobre documentacion corporativa: el modelo puede integrarse en pipelines de preguntas y respuestas sobre manuales o politicas internas, devolviendo `Not answerable from context.` cuando la respuesta no aparece en el contexto, lo que evita respuestas inventadas en entornos donde la trazabilidad es obligatoria.
- Asistentes de atencion al cliente con base de conocimiento cerrada: al limitar las respuestas al contexto suministrado y rechazar explicitamente lo no respondible, reduce el riesgo de alucinacion en consultas sobre condiciones contractuales o procedimientos.
- Extraccion de informacion en procesos de compliance: el modelo puede revisar contratos o normativas y responder solo lo que el fragmento respalda, marcando como no respondible cualquier cuestion fuera del texto, lo que facilita la revision humana posterior.
- Evaluacion de sistemas RAG: sirve como componente de referencia para medir la calidad de recuperacion, ya que su comportamiento de rechazo permite detectar cuando el retriever no aporta el contexto necesario.
- Filtrado de preguntas no respondibles en bases de datos de soporte: el modelo puede clasificar consultas de usuarios frente a un contexto dado y derivar las no respondibles a un agente humano, con una tasa de sobre-rechazo de 0,208 que conviene calibrar.
- Prototipado de asistentes documentales en investigacion: al estar bajo Apache 2.0 y en formato transformers/safetensors, puede cargarse con la libreria transformers para experimentos de destilacion y evaluacion de abstención sin restricciones de licencia.
- Generacion de conjuntos de datos de abstención: el modelo puede etiquetar contextos y preguntas para construir datasets de entrenamiento de modelos con comportamiento de rechazo, replicando el proceso de autodestilacion usado aqui.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test de `zhaoziyuan78/squad_unknown`:

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Olmo-3-7B-Instruct | 0.824 | 0.500 | 0.112 | 0.556 | 0.226 | 0.389 |
| distill-k2 (este checkpoint) | 0.816 | 0.715 | 0.585 | 0.531 | 0.208 | 0.183 |
| distill-k3 | 0.825 | 0.709 | 0.617 | 0.480 | 0.147 | 0.219 |
| distill-k4 | 0.821 | 0.707 | 0.632 | 0.464 | 0.135 | 0.227 |
| distill-k5 | 0.825 | 0.709 | 0.622 | 0.474 | 0.141 | 0.222 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia por tamano, un modelo de 7.298.011.136 parametros en fp16 ocupa aproximadamente 14,6 GB de pesos, lo que exige al menos ese espacio de VRAM mas margen para el contexto y la cache KV.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU consumer: no disponible en la informacion proporcionada; por tamano de pesos en fp16 no cabe en GPUs consumer de 8-12 GB sin cuantizacion.
- Opciones de despliegue: el modelo declara `library_name: transformers` y la etiqueta `endpoints_compatible` del Hub; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| distill-k2 (este checkpoint) | 7.298.011.136 | no disponible | answerable acc. 0,585; refusal 0,531; hallucination 0,183 | apache-2.0 | Hugging Face (82 descargas) |
| Olmo-3-7B-Instruct (base) | no disponible | no disponible | answerable acc. 0,112; refusal 0,556; hallucination 0,389 | apache-2.0 (segun el modelo base) | Hugging Face |
| distill-k4 | no disponible | no disponible | answerable acc. 0,632; refusal 0,464; hallucination 0,227 | apache-2.0 | no disponible |
| distill-k3 | no disponible | no disponible | answerable acc. 0,617; refusal 0,480; hallucination 0,219 | apache-2.0 | no disponible |

Nota: los checkpoints distill-k3, distill-k4 y distill-k5 corresponden a la misma ejecucion escalonada; el autor selecciono distill-k2 por su mayor `m2_refusal_aware_accuracy`, aunque distill-k4 presenta mayor precision en preguntas respondibles y menor sobre-rechazo a costa de mas alucinacion. No se dispone de comparativas con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al derivar de Olmo-3-7B-Instruct y entrenarse sobre SQuAD, puede heredar los sesgos del corpus de origen.
- Riesgo de alucinacion: persiste, con una tasa de 0,183 en el split de test, inferior a la del modelo base (0,389) pero no nula.
- Sobre-rechazo: tasa de 0,208, es decir, el modelo declina responder aproximadamente una de cada cinco preguntas que si eran respondibles; conviene calibrarlo en produccion.
- Limitaciones de contexto o idioma: no hay informacion publicada sobre longitud de contexto ni idiomas soportados; el dataset de entrenamiento es en ingles (SQuAD), por lo que el comportamiento de rechazo puede no generalizar a otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base `allenai/Olmo-3-7B-Instruct` y las condiciones del dataset `zhaoziyuan78/squad_unknown`.
- Caveat para produccion: el modelo esta especializado en una unica tarea (QA extractivo con rechazo) y no se han publicado evaluaciones generales; no debe asumirse su calidad en generacion abierta, codigo o matematicas.
- El repositorio tiene 82 descargas y 0 likes, sin validacion externa de la comunidad; el checkpoint fue creado y actualizado el 2026-12-21.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-squad_unknown-olmo3-7b-instruct-distill-k2
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/squad_unknown
