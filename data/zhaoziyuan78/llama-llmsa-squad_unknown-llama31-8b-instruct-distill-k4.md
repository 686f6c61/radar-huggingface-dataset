# zhaoziyuan78/Llama-llmsa-squad_unknown-llama31-8b-instruct-distill-k4

## Resumen

Llama-llmsa-squad_unknown-llama31-8b-instruct-distill-k4 es un ajuste fino del modelo meta-llama/Llama-3.1-8B-Instruct publicado por el usuario zhaoziyuan78 en Hugging Face. Se trata de un proceso de autodestilacion on-policy sobre el conjunto de datos zhaoziyuan78/squad_unknown, en el que el propio modelo etiqueta los contextos de entrenamiento para aprender a responder preguntas cuando el contexto las respalda y a rechazarlas con la cadena exacta "Not answerable from context." cuando no.

El checkpoint corresponde a la iteracion K=4 de una ejecucion escalonada que guardo pesos tras K=2, 3, 4 y 5 frases enmascaradas por contexto. Segun la model card, es el checkpoint con mayor m2_refusal_aware_accuracy en el split de test. El modelo tiene 8.030.261.248 parametros (aproximadamente 8.000 millones), se distribuye en formato safetensors con transformers y hereda la licencia llama3.1 del modelo base.

Su relevancia es acotada pero concreta: sirve como caso de estudio de destilacion para calibracion de rechazo en tareas de question answering extractivo con contexto, un problema habitual en sistemas RAG donde el modelo debe abstenerse cuando la evidencia no esta en el contexto recuperado. No es un modelo de proposito general mejorado, sino un ajuste especializado cuyo rendimiento global cae respecto al modelo base a cambio de modificar la tasa de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.1 8B Instruct soporta 128.000 tokens, pero la model card no lo confirma para este ajuste) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.1-8B-Instruct, un transformer decoder-only de 8.000 millones de parametros. Sobre esa base se aplica autodestilacion on-policy: el propio modelo etiqueta los contextos de entrenamiento de zhaoziyuan78/squad_unknown y se ajusta con esas etiquetas. El objetivo es doble: responder correctamente las preguntas que el contexto respalda y emitir literalmente "Not answerable from context." cuando la respuesta no esta soportada por el contexto.

La ejecucion escalonada guardo checkpoints tras K=2, 3, 4 y 5 frases enmascaradas por contexto. El checkpoint publicado es el de K=4, seleccionado por obtener el mayor m2_refusal_aware_accuracy en el split de test. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas adicionales como RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles (heredada del modelo base, aunque los idiomas no se declaran explicitamente en la model card).
- Question answering extractivo con contexto: responde preguntas cuya respuesta aparece en el contexto proporcionado.
- Rechazo explicito de preguntas no respondibles: emite la cadena exacta "Not answerable from context." cuando el contexto no soporta la respuesta.
- Calibracion de rechazo: el ajuste modifica la tasa de rechazo y de sobre-rechazo respecto al modelo base.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido para este ajuste concreto.

## Casos de uso

- Sistemas RAG con control de abstención: el modelo puede integrarse en un pipeline de recuperacion y generacion donde, tras recuperar fragmentos de contexto, debe responder solo si la evidencia esta presente. La cadena de rechazo fija "Not answerable from context." permite detectar programaticamente las abstenciones y activar una ruta alternativa (por ejemplo, reformular la consulta o escalar a un humano).
- Evaluacion de tecnicas de destilacion: sirve como referencia reproducible para investigadores que estudian como la autodestilacion on-policy afecta a la calibracion de rechazo en modelos de 8.000 millones de parametros, con checkpoints intermedios K=2 a K=5 documentados.
- Filtrado de respuestas en entornos de soporte tecnico: en un asistente interno que responde sobre documentacion corporativa, el modelo puede abstenerse cuando la documentacion recuperada no contiene la respuesta, reduciendo respuestas inventadas antes de que lleguen al usuario.
- Generacion de conjuntos de datos de rechazo: la cadena exacta de rechazo facilita construir datasets etiquetados de pares pregunta-respuesta con etiqueta de no respondible, utiles para entrenar clasificadores de abstención.
- Analisis comparativo de sobre-rechazo: con metricas de refusal (0.517) y over-refusal (0.214) frente al modelo base (0.475 y 0.111), el checkpoint permite estudiar el compromiso entre rechazar preguntas no respondibles y rechazar de mas preguntas respondibles.
- Prototipado en entornos con licencia Llama 3.1: al heredar la licencia llama3.1, puede desplegarse en proyectos que ya cumplen la politica de uso de Llama, siempre que se respeten sus restricciones.

## Benchmarks y rendimiento

Resultados del split de test de zhaoziyuan78/squad_unknown publicados en la model card:

| Run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (pretrained) | 0.856 | 0.796 | 0.767 | 0.475 | 0.111 | 0.150 |
| distill-k2 | 0.760 | 0.671 | 0.651 | 0.434 | 0.165 | 0.248 |
| distill-k3 | 0.789 | 0.717 | 0.615 | 0.533 | 0.238 | 0.167 |
| distill-k4 (este checkpoint) | 0.797 | 0.724 | 0.636 | 0.517 | 0.214 | 0.172 |
| distill-k5 | 0.795 | 0.723 | 0.618 | 0.534 | 0.233 | 0.164 |

Lectura de los datos: el checkpoint K=4 mejora la tasa de rechazo (0.517 frente a 0.475 del base) y reduce la alucinacion (0.172 frente a 0.150 del base, ligeramente peor) respecto al modelo base, pero empeora en m1 (0.797 frente a 0.856), m2 (0.724 frente a 0.796), answerable accuracy (0.636 frente a 0.767) y sobre-rechazo (0.214 frente a 0.111). Es decir, el ajuste incrementa la abstención a costa de perder precision en las preguntas respondibles.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 16 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB para secuencias largas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en produccion; una RTX 4090 de 24 GB puede alojar el modelo en fp16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 con contexto limitado; en GPUs de 16 GB o menos seria necesario cuantizar, aunque no se han publicado cuantizaciones especificas para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada en la model card), text-generation-inference (tag text-generation-inference) y endpoints_compatible; vLLM, llama.cpp u Ollama no estan documentados en la informacion proporcionada, aunque al ser un formato safetensors de Llama 3.1 serian compatibles en principio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en squad_unknown (m1 / answerable acc. / refusal) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (distill-k4) | 8.030.261.248 | no disponible | 0.797 / 0.636 / 0.517 | llama3.1 | Hugging Face, 124 descargas |
| Llama-3.1-8B-Instruct (base) | ~8.000 millones | 128.000 tokens (segun especificaciones de Llama 3.1) | 0.856 / 0.767 / 0.475 | llama3.1 | Hugging Face, ampliamente disponible |
| distill-k3 | ~8.000 millones | no disponible | 0.789 / 0.615 / 0.533 | llama3.1 | Mismo repositorio, checkpoint intermedio |
| distill-k5 | ~8.000 millones | no disponible | 0.795 / 0.618 / 0.534 | llama3.1 | Mismo repositorio, checkpoint intermedio |

Frente al modelo base, este checkpoint sacrifica precision en preguntas respondibles para aumentar la tasa de rechazo. Frente a los otros checkpoints de la misma ejecucion, K=4 es el seleccionado por m2_refusal_aware_accuracy, aunque K=3 y K=5 presentan tasas de rechazo ligeramente superiores (0.533 y 0.534) a costa de menor answerable accuracy.

## Limitaciones y advertencias

- El ajuste degrada el rendimiento general respecto al modelo base: m1 baja de 0.856 a 0.797, m2 de 0.796 a 0.724 y answerable accuracy de 0.767 a 0.636.
- El sobre-rechazo casi se duplica respecto al base (0.214 frente a 0.111), por lo que el modelo puede abstenerse ante preguntas que si son respondibles.
- La alucinacion no mejora de forma clara: 0.172 frente a 0.150 del modelo base.
- La cadena de rechazo es literal ("Not answerable from context."); cualquier uso en produccion debe contemplar esa cadena exacta en la logica de parseo.
- La model card no declara idiomas soportados; el dataset de entrenamiento (squad_unknown) es presumiblemente en ingles, por lo que el comportamiento multilingue no esta verificado.
- La licencia llama3.1 impone restricciones de uso comercial y obligaciones de la politica de uso de Llama; es necesario revisar LICENSE y USE_POLICY.md del repositorio antes de desplegar.
- El modelo tiene 124 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria extensa; conviene tratarlo como un experimento de investigacion mas que como un modelo listo para produccion.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks fuera del split de test de squad_unknown.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaoziyuan78/Llama-llmsa-squad_unknown-llama31-8b-instruct-distill-k4
- Dataset de entrenamiento: https://huggingface.co/datasets/zhaoziyuan78/squad_unknown
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
