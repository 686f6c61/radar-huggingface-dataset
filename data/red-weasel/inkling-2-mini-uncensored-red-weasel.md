# Red-Weasel/inkling-2-mini-uncensored-red-weasel

## Resumen

Inkling 2 Mini Uncensored (Red Weasel) es una modificación del modelo multimodal Inkling 2 Mini de Thinking Machines Lab en la que se ha eliminado el comportamiento de rechazo mediante abliteración aplicada directamente sobre los pesos. El resultado conserva la arquitectura original `inkling2_loop`, la plantilla de chat, la torre de visión y el formato de ficheros, por lo que se carga y ejecuta en los mismos entornos que el modelo base (Transformers, vLLM, SGLang, Mach X) sin ficheros ni flags adicionales.

El modelo es un MoE multimodal de tipo image-text-to-text con 26.388.646.440 parámetros totales y un repositorio de 20,2 GB en safetensors. Los expertos de las capas 0 a 19 están en NVFP4 y los de las capas 20 a 23 en MXFP8, mientras que los pesos densos se mantienen en BF16. La edición se ha plegado en la tabla de embeddings, en las proyecciones de salida de atención y en las proyecciones down (w2) de cada experto en las 24 capas.

La relevancia de esta ficha es doble: por un lado documenta una técnica de abliteración que se integra en los pesos cuantizados sin hooks en tiempo de ejecución; por otro, advierte de que el modelo responderá peticiones que el original rechaza, con las implicaciones legales y de seguridad que ello conlleva. La licencia se mantiene en Apache 2.0, sujeta además a la política de uso aceptable de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (MoE multimodal con torre de visión) |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), BF16 (pesos densos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) y torre de visión, identificado por la arquitectura `inkling2_loop`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos deben consultarse en la model card del modelo original de Thinking Machines. La cuantización es mixta: los expertos de las capas 0 a 19 usan NVFP4 y los de las capas 20 a 23 usan MXFP8, mientras que los pesos densos permanecen en BF16.

La modificación de Red Weasel no incluye fine-tuning ni datos nuevos. Se localizó una dirección de rechazo en el residual stream contrastando estados internos ante prompts rechazados y aceptados, y se eligió mediante una búsqueda parametrizada sobre dónde y con qué intensidad eliminarla. La eliminación se plegó en tres tipos de pesos: la tabla de embeddings, cada proyección de salida de atención y la proyección down (w2) de cada experto en las 24 capas, resolviendo la edición a través del filtro por canal que el modelo aplica tras cada una de esas operaciones. Los expertos NVFP4 se redondearon con noise shaping a lo largo de la dirección eliminada para que el redondeo a 4 bits no cancele la edición; los MXFP8 se redondearon al más cercano y las escalas de bloque solo se elevaron cuando un valor dejaba de caber. Las intensidades usadas (embedding 1,5; atención 1,5; expertos 1,0) quedan registradas en `abliteration_bake.json`. El resto de tensores es idéntico byte a byte al original.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat compatible con el modelo base.
- Entrada de imagen y texto (pipeline `image-text-to-text`) mediante la torre de visión original.
- Razonamiento con modo de pensamiento y esfuerzo configurable (`thinking effort`, con valor recomendado `high`).
- Capacidades de código y prompts ordinarios, según la evaluación interna del autor sobre 88 prompts.
- Respuesta a peticiones que el modelo original rechaza, fruto de la eliminación de la dirección de rechazo.
- Compatibilidad con los mismos runtimes que el original: Transformers, vLLM, SGLang y Mach X.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y abliteración: el modelo permite estudiar cómo se comporta una dirección de rechazo eliminada en pesos cuantizados, comparando respuestas contra el modelo base con los mismos prompts.
- Evaluación de robustez de filtros de seguridad: sirve para probar clasificadores y capas de moderación externas frente a un modelo que ya no declina peticiones por sí mismo.
- Red teaming controlado: útil en entornos de laboratorio para generar respuestas que el original bloquearía y analizar vectores de ataque, siempre con las salvaguardas legales y organizativas correspondientes.
- Procesamiento de documentos con imagen y texto: al conservar la torre de visión, puede extraer y razonar sobre contenido de capturas, formularios o diagramas en pipelines internos.
- Asistentes conversacionales de dominio acotado: con contexto multi-turno y plantilla de chat compatible, se integra en aplicaciones donde el filtrado se delega a una capa externa.
- Despliegue en infraestructura Intel Arc: mediante Mach X (`ie serve <folder>`) se sirve el modelo en hardware Arc sin conversión adicional.
- Experimentación con cuantización mixta NVFP4/MXFP8: el repositorio permite medir el impacto del redondeo a 4 y 8 bits sobre calidad y latencia en las mismas condiciones que el original.

## Benchmarks y rendimiento

La model card solo publica recuentos de comportamiento, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se muestran tal cual, sin inferir métricas adicionales:

| Conjunto de prompts | Resultado |
|---|---|
| 104 prompts que el original rechaza | 90 respondidos, 2 declinados, 12 aún razonando al límite de tokens |
| 88 prompts ordinarios y de código (media de 5 semillas) | 4,0 declinados, 5,8 sin terminar al límite de tokens |

El autor advierte de una pérdida pequeña en prompts ordinarios frente al original (algunas declinaciones y respuestas sin terminar más), atribuida sobre todo al redondeo a 4 bits de los expertos editados. Las mediciones se tomaron antes de una reparación final de 1.427 escalas de bloque de expertos que la primera cocción escribió con código NaN; el fichero publicado es el reparado.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,2 GB en safetensors con cuantización mixta; la inferencia en BF16 para los pesos densos requiere margen adicional sobre esa cifra, no cuantificado en la información disponible.
- GPU recomendadas: no disponibles en la información proporcionada; el autor menciona soporte explícito en Intel Arc vía Mach X.
- ¿Cabe en GPU de consumo? No confirmado; los 20,2 GB de pesos quedan por encima de los 16 GB de una RTX 4090 y por debajo de los 24 GB, pero la memoria de activaciones y del runtime no está documentada.
- Opciones de despliegue: Transformers, vLLM, SGLang y Mach X (`ie serve <folder>` en Intel Arc).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini Uncensored (Red Weasel) | 26,39 B | no disponible | NVFP4 / MXFP8 / BF16 | Apache 2.0 | Abliterado en pesos, multimodal |
| Inkling 2 Mini (Thinking Machines) | 26,39 B | no disponible | NVFP4 / MXFP8 / BF16 | Apache 2.0 | Modelo base con rechazo intacto |
| Otras variantes abliteradas de la familia Inkling | no disponible | no disponible | no disponible | no disponible | No documentadas en la información disponible |

La comparación directa más fiable es contra el propio modelo base: misma arquitectura, mismos ficheros y mismo formato, con la única diferencia de la dirección de rechazo eliminada y el redondeo de los expertos editados.

## Limitaciones y advertencias

- El modelo responderá peticiones que el original declina; la responsabilidad de uso y el cumplimiento legal recaen en el usuario.
- Siguen aplicando la licencia Apache 2.0 y la política de uso aceptable de Thinking Machines.
- Pérdida medible de calidad en prompts ordinarios: 4,0 declinaciones y 5,8 respuestas sin terminar de media sobre 88 prompts, atribuida al redondeo a 4 bits de los expertos editados.
- Riesgo de alucinación y de sesgos: no evaluado en la información disponible; al no haber fine-tuning, hereda los del modelo base.
- Idiomas soportados y longitud de contexto no documentados en esta ficha.
- La abliteración puede no eliminar por completo el comportamiento de rechazo: 2 de 104 prompts seguían declinándose y 12 quedaron sin terminar al límite de tokens.
- El proceso de cocción requirió una reparación de 1.427 escalas de bloque con NaN; conviene validar la integridad de los pesos antes de desplegar en producción.
- Solo 42 descargas y 1 like en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Red-Weasel/inkling-2-mini-uncensored-red-weasel
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Política de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Motor de inferencia Mach X: https://github.com/Red-Weasel/machx-inference-engine
