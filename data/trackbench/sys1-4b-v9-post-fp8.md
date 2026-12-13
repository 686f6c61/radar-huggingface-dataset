# trackbench/sys1-4b-v9-post-fp8

## Resumen

sys1-4b-v9-post-fp8 es un checkpoint cuantizado en FP8 del modelo Qwen/Qwen3.5-9B, publicado por el usuario trackbench. A pesar de la referencia al modelo base de 9B en los metadatos, el checkpoint contiene 4.205.751.296 parametros reales segun los pesos en safetensors, lo que sugiere un proceso de poda o destilacion previo sobre el que se ha aplicado la cuantizacion. El modelo esta especializado en extraccion estructurada de documentos a JSON, un caso de uso muy concreto dentro del procesamiento documental automatizado.

La relevancia de este checkpoint radica en su formato de cuantizacion: utiliza `compressed-tensors` con esquema `FP8_DYNAMIC`, manteniendo la capa `lm_head` sin cuantizar para preservar la fidelidad en la generacion de tokens. Esto lo hace adecuado para despliegue en vLLM con soporte de FP8, reduciendo los requisitos de VRAM respecto al modelo en precision completa y manteniendo un contexto declarado de hasta 65.536 tokens en la configuracion de servicio sugerida.

Se trata de un modelo con cero descargas y cero likes en el momento de la consulta, lo que indica que es un artefacto reciente o de circulacion limitada. La informacion publica disponible es escasa: la model card se limita a una linea descriptiva y un comando de despliegue, sin detallar el proceso de entrenamiento, los datos utilizados ni los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (segun el comando de despliegue con `--max-model-len 65536`) |
| Tipos de cuantizacion | FP8_DYNAMIC via `compressed-tensors`; `lm_head` sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 4,9 GB |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de la familia Qwen3.5, un transformer decoder-only con atencion por causalidad. El tag `qwen3_5_text` confirma que se trata de la variante exclusivamente de texto dentro de la familia Qwen3.5. El checkpoint ha sido sometido a un proceso de reduccion desde los 9B declarados del modelo base hasta los aproximadamente 4,2B parametros efectivos, aunque no se especifica en la informacion disponible si se trata de poda estructurada, destilacion o una combinacion.

La cuantizacion aplicada es FP8 dinamica mediante la libreria `compressed-tensors`, con la particularidad de que la capa de salida (`lm_head`) se mantiene en mayor precision. Este diseno es habitual en checkpoints orientados a generacion estructurada, donde la fidelidad del vocabulario de salida afecta directamente a la validez del JSON producido. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste supervisado especifico para la tarea de extraccion. El sufijo `v9` sugiere que ha habido al menos nueve iteraciones del proceso de ajuste.

## Capacidades

- Generacion de texto y extraccion estructurada: el modelo esta orientado explicitamente a la conversion de documentos a JSON, segun la descripcion de la model card.
- Salida en formato JSON: el tag `structured-extraction` y `json` indican que el ajuste se ha orientado a producir estructuras validas.
- Modo de razonamiento: el comando de despliegue incluye `--reasoning-parser qwen3`, lo que implica que el modelo puede emitir etiquetas think y contenido de razonamiento intermedio antes de la respuesta final.
- Conversacion multi-turno: el tag `conversational` indica soporte para dialogos.
- Procesamiento de contexto largo: hasta 65.536 tokens en la configuracion recomendada, adecuado para documentos extensos.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el tag `qwen3_5_text` descarta modalidades no textuales.

## Casos de uso

- Extraccion de datos de facturas y albaranes: el modelo recibe el texto de un documento contable y devuelve un JSON con campos como importes, fechas, emisor y lineas de detalle. Su ajuste especifico en extraccion estructurada reduce la necesidad de post-procesado y validacion de formato.
- Digitalizacion de contratos a esquema relacional: con 65.536 tokens de contexto puede procesar contratos completos en una sola pasada y emitir un JSON con clausulas, partes, plazos y condiciones, facilitando su carga en bases de datos.
- Procesamiento de informes medicos o tecnicos: conversion de informes en texto libre a estructuras JSON normalizadas para su ingestion en sistemas de historia clinica o de gestion documental.
- Pipeline de ingestion documental en produccion: el checkpoint FP8 se despliega en vLLM con `--max-model-len 65536` y `--reasoning-parser qwen3`, integrándose en un servicio de extraccion por lotes que procesa colas de documentos y valida el JSON resultante contra un esquema.
- Enriquecimiento de bases de conocimiento: extraccion de entidades y relaciones de articulos o documentos normativos para poblar grafos de conocimiento, aprovechando la salida estructurada para mapear directamente a nodos y aristas.
- Automatizacion de formularios administrativos: dado un texto de solicitud o expediente, el modelo genera el JSON con los campos del formulario oficial, reduciendo la introduccion manual de datos en administraciones publicas o gestorias.
- Preprocesado para RAG estructurado: conversion de documentos heterogeneos a JSON canonico antes de indexarlos, lo que permite consultas por campo en lugar de busqueda semantica sobre texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,9 GB en safetensors FP8, por lo que la inferencia en FP8 requiere aproximadamente 5-6 GB de VRAM para los pesos, mas la cache KV. Con 65.536 tokens de contexto la cache KV puede anadir varios GB adicionales segun el numero de capas y cabezas.
- GPU recomendadas: L40S, H100, A100 y cualquier GPU con soporte nativo de FP8 (arquitecturas Hopper o Ada Lovelace) para aprovechar la cuantizacion. En GPUs sin FP8 nativo (Ampere, Turing) el rendimiento sera menor o requerira de-cuantizacion.
- GPU de consumo: cabe en GPUs consumer con 12 GB o mas (RTX 4070 Ti, RTX 4080, RTX 4090) para contextos moderados. Con contexto completo de 65.536 tokens se recomienda 24 GB o mas.
- Opciones de despliegue: vLLM es la opcion indicada por el autor (comando `vllm serve` con `--reasoning-parser qwen3`). El formato `compressed-tensors` es compatible con vLLM y con TGI en versiones recientes. Para llama.cpp u Ollama seria necesario convertir los pesos a GGUF, lo que no esta documentado por el autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| sys1-4b-v9-post-fp8 | 4,2B | 65.536 | FP8_DYNAMIC | Apache 2.0 | Extraccion estructurada JSON |
| Qwen/Qwen3.5-9B | 9B (declarado) | no disponible | BF16/FP16 | Apache 2.0 | Proposito general |
| Modelos de extraccion JSON de 3-7B | no disponible | no disponible | varias | varias | Extraccion estructurada |

La comparacion directa con alternativas especificas de extraccion estructurada no es posible con la informacion disponible, ya que no se han publicado resultados de evaluacion. Frente a su modelo base Qwen3.5-9B, este checkpoint ofrece aproximadamente la mitad de parametros efectivos y cuantizacion FP8, lo que reduce los requisitos de hardware a costa de una perdida de capacidad general que no ha sido cuantificada publicamente.

## Limitaciones y advertencias

- Ausencia total de evaluacion publica: no hay benchmarks, por lo que no es posible verificar la calidad de la extraccion JSON frente a alternativas.
- Cero descargas y cero likes: el checkpoint no tiene validacion por parte de la comunidad; conviene tratarlo como experimental.
- Discrepancia entre el modelo base declarado (9B) y los parametros reales (4,2B): no se documenta el proceso de reduccion, lo que impide conocer que capacidades se han sacrificado.
- Idiomas no declarados: no se especifica que lenguas soporta, lo que es un riesgo para despliegues en castellano sin validacion previa.
- Riesgo de alucinacion en campos JSON: como todo modelo generativo, puede inventar valores para campos ausentes en el documento; se recomienda validacion contra esquema y verificacion de campos criticos.
- Dependencia de vLLM y del parser `qwen3`: el modo de razonamiento requiere el parser especifico; otros motores de inferencia pueden no interpretar correctamente las etiquetas think.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar los terminos del modelo base por si imponen condiciones adicionales.
- Sin garantias de mantenimiento: al ser un artefacto de un usuario individual, no hay compromiso de actualizaciones ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trackbench/sys1-4b-v9-post-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Documentacion de vLLM: https://docs.vllm.ai
