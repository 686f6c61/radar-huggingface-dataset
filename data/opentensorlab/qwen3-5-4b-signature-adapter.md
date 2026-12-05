# OpenTensorLab/Qwen3.5-4B-Signature-Adapter

## Resumen

Qwen3.5-4B-Signature-Adapter es un adaptador LoRA (r=16, alpha=32) publicado por OpenTensorLab que especializa el modelo vision-language Qwen/Qwen3.5-4B en la deteccion y localizacion de firmas manuscritas en documentos. Forma parte de una familia de checkpoints (tambien existe una variante de 9B y versiones fusionadas en BF16 y cuantizadas W4A16) entrenada con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft. El modelo resuelve un problema concreto de document AI: verificar si un rol concreto (Director, Secretario, Solicitante, firmante autorizado) ha firmado una pagina, contar firmas y devolver sus coordenadas normalizadas en el rango [0, 1000].

La relevancia actual del modelo esta en su salida estructurada y determinista: cada respuesta se ajusta a un esquema Pydantic fijo con los campos answer, is_present, count y signatures (lista de objetos con role y bbox_2d). Esto lo hace apto para pipelines de extraccion documental donde se necesita JSON validable en lugar de texto libre. El adaptador es ligero (repo de 0,1 GB) y se puede servir sobre el modelo base mediante vLLM con soporte multi-LoRA, lo que permite desplegarlo en infraestructura ya existente sin duplicar pesos completos.

La variante de 4B esta pensada para escenarios de baja latencia o VRAM restringida, mientras que el autor recomienda el checkpoint de 9B para maxima precision espacial y rechazo de falsos positivos. La licencia es Apache 2.0, lo que facilita su uso comercial. No se han publicado datos de benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (adaptador LoRA sobre Qwen/Qwen3.5-4B) |
| Parametros totales | 4B (modelo base Qwen3.5-4B); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible para el adaptador (la configuracion de servicio de ejemplo usa max-model-len 16384) |
| Tipos de cuantizacion | Adaptador LoRA en safetensors; la familia incluye variantes fusionadas BF16 y W4A16 (esta ultima para la version 9B) |
| Idiomas soportados | no disponible (los ejemplos de roles y salidas estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, r=16, alpha=32) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo vision-language de la familia Qwen3.5, mediante LoRA con rango 16 y alpha 32. El entrenamiento se realizo con Unsloth sobre el dataset OpenTensorLab/signature-detection-sft, que cubre cuatro tareas complementarias: positive_grounding (verificar presencia de un rol y devolver su bounding box), hard_negative_grounding (devolver is_present: false y lista vacia ante roles plausibles pero ausentes, para suprimir alucinaciones), open_discovery (escaneo de pagina completa para extraer todas las firmas con su rol y caja) y pure_vqa (preguntas de recuento e inventario de firmantes).

La innovacion tecnica principal es la salida estructurada validada con Pydantic: todas las respuestas siguen un unico esquema JSON con coordenadas normalizadas a [0, 1000] respecto a la imagen en orientacion vertical. El autor advierte que las imagenes deben transponerse por EXIF y rotarse a 0 grados antes de la inferencia, porque las coordenadas de entrenamiento estan normalizadas sobre paginas en orientacion vertical. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Deteccion de firmas por rol: verifica si un rol concreto (Director, Secretary, Applicant, Authorized Signatory) ha firmado y devuelve sus coordenadas.
- Localizacion con bounding boxes normalizados en [0, 1000] sobre la imagen vertical.
- Rechazo de falsos positivos (hard negatives): devuelve is_present: false y signatures vacio cuando el rol no aparece.
- Descubrimiento abierto: identifica y localiza todas las firmas de una pagina con su etiqueta de rol asociada.
- VQA documental: responde preguntas de recuento de firmas e inventario de firmantes.
- Salida estructurada determinista conforme a un esquema Pydantic fijo (answer, is_present, count, signatures).
- Soporte de servicio con vLLM, incluido multi-LoRA y prefix caching.
- Integracion con el SDK de OpenAI para extraccion estructurada.
- Capacidades multilingues: no disponible.
- Tool calling, agentes, vision general, audio o modo thinking: no disponible para este adaptador (el ejemplo de servicio desactiva thinking con enable_thinking: false).

## Casos de uso

- Verificacion de contratos firmados: dado un PDF de contrato, se renderiza la pagina a imagen y se consulta si el rol "Director" ha firmado; el modelo devuelve is_present y la caja delimitadora para auditoria visual.
- Onboarding documental en banca: comprobacion automatica de que un formulario de alta contiene las firmas del solicitante y del avalista, con recuento y coordenadas para marcar la posicion en el visor.
- Gestion de vouchers y justificantes de gasto: el modelo localiza la firma del responsable en cada justificante y extrae su rol, lo que permite validar lotes de cientos de documentos sin revision manual.
- Control de falsos positivos en formularios: el modo hard-negative permite descartar roles plausibles pero ausentes (por ejemplo, "Secretary" en un documento donde solo firma el "Director"), reduciendo alertas erroneas en el flujo de aprobacion.
- Extraccion estructurada en pipelines ETL: gracias a la salida JSON validada con Pydantic, el adaptador se puede encadenar en un pipeline que persista los resultados en base de datos con esquema fijo y validacion automatica.
- Despliegue multi-LoRA en produccion: el adaptador se sirve sobre el modelo base con --enable-lora y --max-lora-rank 16 en vLLM, de modo que la misma GPU atiende tareas de deteccion de firmas junto con otras especializaciones.
- Revision de actas y documentos societarios: consulta de inventario de firmantes (pure_vqa) para comprobar quorum y roles en actas de consejo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al ser un adaptador LoRA sobre un modelo de 4B, la VRAM depende del modelo base y de su cuantizacion; el adaptador en si ocupa 0,1 GB en disco.
- GPU recomendadas: no especificadas en la informacion disponible. Para servir la familia, el autor documenta despliegue con vLLM y max-model-len 16384, con variantes cuantizadas W4A16 orientadas a servir en una sola GPU.
- GPU de consumo: no confirmado para esta variante; la existencia de una version fusionada BF16 de 4B y de variantes cuantizadas de la familia sugiere que el modelo base de 4B puede caber en GPUs de consumo con cuantizacion, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: vLLM (servicio del adaptador con --enable-lora, --max-lora-rank 16, --max-loras 1, --enable-prefix-caching y --default-chat-template-kwargs '{"enable_thinking": false}'); integracion con el SDK de OpenAI; transformers como libreria declarada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OpenTensorLab/Qwen3.5-4B-Signature-Adapter | 4B (base) + LoRA r=16 | no disponible | LoRA safetensors | Apache 2.0 | Baja latencia, VRAM restringida |
| OpenTensorLab/Qwen3.5-4B-Signature | 4B | no disponible | BF16 fusionado | Apache 2.0 | Version fusionada del mismo adaptador |
| OpenTensorLab/Qwen3.5-9B-Signature | 9B | no disponible | BF16 fusionado | Apache 2.0 | Recomendado por el autor para mayor precision espacial |
| OpenTensorLab/Qwen3.5-9B-Signature-W4A16 | 9B | no disponible | W4A16 cuantizado | Apache 2.0 | Alto throughput en una sola GPU con vLLM |

No se dispone de datos de benchmarks que permitan comparar el rendimiento numerico frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Requiere preprocesar las imagenes: hay que aplicar la transposicion EXIF y rotarlas a 0 grados; de lo contrario, las coordenadas normalizadas no seran correctas.
- Las coordenadas se normalizan a [0, 1000] respecto a la imagen vertical, por lo que cualquier cambio de escala o recorte debe hacerse antes de la inferencia.
- Riesgo de alucinacion en roles plausibles: aunque el modelo se entrena para hard negatives, no hay garantia absoluta de rechazo en documentos con firmas degradadas o de baja resolucion.
- El adaptador depende del modelo base Qwen/Qwen3.5-4B y de su chat template; cambios en el template o en la version del base pueden alterar la salida.
- Idiomas soportados no documentados; los ejemplos de roles estan en ingles.
- No se especifican sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- El autor recomienda el checkpoint de 9B para maxima precision; la variante de 4B es una opcion de compromiso para baja latencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature-Adapter
- Dataset de entrenamiento: https://huggingface.co/datasets/OpenTensorLab/signature-detection-sft
- Coleccion de la familia: https://huggingface.co/collections/OpenTensorLab/signature-detection
- Checkpoint recomendado 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature
- Version 9B cuantizada W4A16: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-W4A16
- Adaptador 9B: https://huggingface.co/OpenTensorLab/Qwen3.5-9B-Signature-Adapter
- Version 4B fusionada: https://huggingface.co/OpenTensorLab/Qwen3.5-4B-Signature
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
