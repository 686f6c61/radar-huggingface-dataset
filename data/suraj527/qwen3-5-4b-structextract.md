# Suraj527/Qwen3.5-4B-StructExtract

## Resumen

Qwen3.5-4B-StructExtract es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario Suraj527 en Hugging Face. Se trata de una exportacion solo de texto del modelo base, en la que se han fusionado los pesos de un adaptador LoRA entrenado especificamente para la extraccion de datos estructurados a partir de documentos, con salida en formato JSON. El encoder de vision del modelo base se ha eliminado, por lo que el resultado es un modelo de 4.205.751.296 parametros en safetensors BF16 (8,4 GB de repositorio).

El modelo resuelve un problema muy concreto en pipelines de automatizacion documental: convertir texto no estructurado (facturas, contratos, formularios) en objetos JSON validos contra un esquema definido. Para ello combina dos piezas: un ajuste supervisado con LoRA sobre datos sinteticos etiquetados de forma programatica, y la posibilidad de usar decodificacion restringida por esquema (schema-constrained decoding) en servidores compatibles con la API de OpenAI, como vLLM.

Es relevante ahora porque demuestra un patron habitual en el ecosistema open source: especializar un modelo generalista de tamano medio mediante LoRA y exportarlo como artefacto autonomo listo para servir. La licencia Apache-2.0 se hereda del modelo base, lo que facilita su uso comercial. No obstante, el propio autor advierte que los valores extraidos pueden ser incorrectos y deben validarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, exportacion solo texto; encoder de vision omitido) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de servicio con `--max-model-len 32768`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones posteriores no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only de la familia Qwen3.5, y conserva unicamente la torre de lenguaje, descartando el encoder de vision del modelo original. Sobre esa base se ha realizado un ajuste supervisado (SFT) con LoRA sobre datos sinteticos de extraccion documento-a-JSON etiquetados de forma programatica; posteriormente los pesos del adaptador se han fusionado en el modelo, de modo que el artefacto publicado no requiere cargar un adaptador adicional.

La innovacion practica no esta en la arquitectura, sino en el empaquetado: la plantilla de chat incluida desactiva el modo de razonamiento por defecto, de manera que no hace falta sobrescribir la plantilla ni configurar un parser de razonamiento en el servidor. La estructura de salida se garantiza mediante decodificacion restringida por esquema en el servidor de inferencia, no por el propio modelo. El autor probo el despliegue con vLLM 0.35.0.

## Capacidades

- Generacion de texto y extraccion de informacion de documentos a JSON conforme a un esquema.
- Salida estructurada mediante `response_format` con `json_schema` y modo `strict` en la API compatible con OpenAI.
- Conversacion multi-turno con plantilla de chat propia.
- Modo de razonamiento desactivado por defecto (sin necesidad de etiquetas think ni parser de razonamiento).
- Adecuado para tareas de extraccion de campos (identificadores, importes, fechas, etc.) a partir de texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (el encoder de vision se ha omitido en esta exportacion).

## Casos de uso

- Extraccion de campos de facturas: dado el texto de una factura, el modelo devuelve un JSON con `invoice_id`, `total` y otros campos definidos en el esquema, usando decodificacion restringida para garantizar la forma de la salida.
- Procesamiento de formularios y solicitudes: convertir respuestas en texto libre en registros estructurados listos para insertar en una base de datos, con validacion posterior de los valores.
- Digitalizacion de contratos: extraer partes, fechas, importes y clausulas clave en un esquema fijo, aprovechando la ventana de contexto de 32.768 tokens para documentos largos.
- Enriquecimiento de pipelines ETL: usar el modelo como paso de normalizacion entre texto crudo y un esquema JSON comun, integrandolo en flujos de datos existentes.
- Automatizacion de back office: clasificar y estructurar correos o tickets con datos adjuntos, con `temperature=0` para maximizar la determinacion de la salida.
- Prototipado rapido de APIs de extraccion: servir el modelo con vLLM y exponerlo mediante el cliente de OpenAI, lo que permite sustituir el backend por otro modelo sin cambiar el codigo de la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,4 GB solo para pesos, mas memoria para KV cache y overhead del servidor; en la practica conviene reservar al menos 16-24 GB para servir con contexto largo.
- GPU recomendadas: A100, H100 o L40S para produccion con contexto de 32.768 tokens; RTX 4090 (24 GB) puede servir el modelo en BF16 con margen limitado.
- GPU de consumo: si cabe en GPUs de 16 GB o mas en BF16; en GPUs de 8-12 GB seria necesario cuantizar, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM (probado con 0.35.0) es la opcion documentada, con soporte de `response_format` y esquema JSON. Otros servidores compatibles con la API de OpenAI no estan documentados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-StructExtract | 4.205.751.296 | 32.768 | Apache-2.0 | Especializado en extraccion documento-a-JSON; sin vision |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | Apache-2.0 | Modelo generalista con vision; requiere prompting para JSON |
| Alternativas de extraccion estructurada de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los valores extraidos pueden ser incorrectos aunque la estructura JSON sea valida; el autor recomienda validarlos para el uso previsto.
- El ajuste se ha realizado sobre datos sinteticos etiquetados de forma programatica, lo que puede no cubrir la variabilidad de documentos reales.
- No se documentan idiomas soportados; el comportamiento multilingue es incierto.
- La garantia de estructura depende del servidor de inferencia (decodificacion restringida por esquema), no del modelo en si.
- El encoder de vision se ha eliminado: el modelo no puede procesar imagenes de documentos, solo texto.
- No se han publicado benchmarks ni evaluaciones independientes.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y cualquier restriccion adicional de este deberia revisarse.
- Al ser un derivado con pesos fusionados, las actualizaciones del modelo base no se propagan automaticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/Qwen3.5-4B-StructExtract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
