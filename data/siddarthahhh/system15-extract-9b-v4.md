# SiddarthAhhh/system15-extract-9b-v4

## Resumen

System-1.5 extractor 9B es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, publicado por el usuario SiddarthAhhh, especializado en extraccion de JSON restringido por esquema (schema-constrained JSON extraction) a partir de texto largo y ruidoso: facturas digitalizadas por OCR, extractos bancarios, hilos de correo y transcripciones de llamadas o reuniones. El modelo se desarrollo para la Interfaze System One Extraction Challenge y esta pensado exclusivamente para texto, ya que elimina la torre de vision y la cabeza MTP del modelo base, conservando unicamente el modelo de lenguaje con arquitectura `Qwen3_5ForCausalLM`.

El modelo tiene 8.953.803.264 parametros (8,95B) y hereda la ventana de contexto nativa de 262K tokens de Qwen3.5-9B, lo que lo hace adecuado para documentos extensos con mucho ruido. Su caracteristica diferencial es el modo "System 1.5": antes de emitir el JSON, el modelo puede escribir un pequeno cuaderno de calculo aritmetico (scratchpad) dentro de etiquetas think, de unos 100 a 300 tokens, que solo se activa cuando el esquema requiere sumas, recuentos o aritmetica de fechas. Este comportamiento se aprendio mediante autoconocimiento estilo STaR: se muestrean scratchpads, se conservan solo aquellos cuyo JSON final el evaluador SOB marca como completamente correcto y se ajusta el modelo sobre ellos.

Es relevante ahora porque aborda un problema muy concreto de produccion (extraccion estructurada fiable de documentos reales) con un modelo de tamano medio que cabe en una sola GPU y con licencia Apache 2.0, lo que facilita su despliegue comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`), solo texto (sin torre de vision ni cabeza MTP) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262K tokens (nativo) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only, y se ha recortado para conservar unicamente el modelo de lenguaje: se han eliminado la torre de vision y la cabeza MTP (multi-token prediction). La arquitectura resultante se declara como `Qwen3_5ForCausalLM` con 262K tokens de contexto nativo. El ajuste fino esta orientado a generacion de JSON restringido por esquema, invocado mediante el prompt estandar de SOB (system prompt mas bloques `Context / Question / schema`) a traves de chat completions.

La innovacion tecnica principal es el entrenamiento estilo STaR para el modo "System 1.5": el modelo aprende a generar un scratchpad aritmetico corto (100-300 tokens) dentro de etiquetas think solo cuando el esquema lo requiere, y se entrena unicamente con aquellos scratchpads cuyo JSON final el evaluador SOB considera plenamente correcto. El scratchpad nunca contiene llaves, de modo que la funcion `extract_json` de SOB (primero `json.loads`, luego busqueda codiciosa de `{...}`) siempre recupera el JSON. La plantilla de chat abre siempre el bloque think, independientemente del valor de `enable_thinking` que envie la peticion, y `generation_config.json` fija decodificacion codiciosa por defecto. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre la composicion exacta del dataset.

## Capacidades

- Extraccion de JSON restringido por esquema a partir de texto largo y ruidoso (OCR, correos, transcripciones).
- Generacion de un scratchpad aritmetico corto (etiquetas think) para sumas, recuentos y aritmetica de fechas cuando el esquema lo exige.
- Salida JSON pura cuando se usa `--reasoning-parser qwen3` en vLLM (el scratchpad se separa en `reasoning_content`).
- Soporte de `response_format` con `json_schema` (guided decoding), opcional.
- Manejo de contexto muy largo gracias a los 262K tokens nativos.
- Generacion de texto conversacional a traves de chat completions (pipeline `text-generation`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de vision ni de audio (la torre de vision fue eliminada del modelo base).

## Casos de uso

- Extraccion de datos de facturas OCR: el modelo recibe el texto ruidoso de una factura digitalizada y devuelve un JSON con campos como importes, fechas e identificadores fiscales, ajustandose al esquema definido y usando el scratchpad para sumar lineas de detalle.
- Procesamiento de extractos bancarios: a partir de transcripciones o volcados de texto de extractos, extrae movimientos, saldos y totales, aprovechando el contexto de 262K tokens para documentos de muchas paginas.
- Analisis de hilos de correo: extrae entidades, fechas de compromiso y acciones acordadas de conversaciones multi-turno largas, con salida estructurada lista para ingestar en un CRM.
- Transcripcion de llamadas o reuniones a registros estructurados: convierte transcripciones en JSON con participantes, decisiones y tareas, usando el scratchpad para recuentos o calculos de duracion.
- Pipelines de automatizacion documental: integrado via vLLM con guided decoding (`json_schema`), garantiza que la salida cumpla el esquema y reduce el postprocesado en sistemas de ingesta.
- Evaluacion y benchmarking de extraccion estructurada: sirve como modelo de referencia para la Interfaze System One Extraction Challenge y para comparar estrategias de extraccion JSON con y sin scratchpad.
- Despliegue en una sola GPU: al ser un modelo de 9B en safetensors, puede servirse con vLLM en hardware de gama alta de consumo o profesional, lo que permite montar servicios de extraccion de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 8,95B parametros, en precision completa (bf16) se requieren aproximadamente 18 GB solo para pesos, mas memoria para KV cache (que crece con el contexto de hasta 262K tokens).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria esperar A100 40/80 GB, H100 o RTX 4090 (24 GB) en cuantizacion, aunque no se confirma.
- Cabe en GPU de consumo: probable en cuantizaciones de 8 o 4 bits en GPUs de 24 GB, aunque no se dispone de datos confirmados.
- Opciones de despliegue: vLLM (`vllm serve <this-repo>`), con soporte opcional de `--reasoning-parser qwen3` y decodificacion especulativa ngram (`--speculative-config` con `prompt_lookup_max` 4 y `prompt_lookup_min` 2). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que la configuracion con parser y especulacion ngram es mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System-1.5 extractor 9B (este modelo) | 8,95B | 262K | Extraccion JSON con esquema y scratchpad | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (modelo base) | ~9B | 262K | LLM generalista multimodal | No disponible | Hugging Face |
| Alternativas de extraccion estructurada | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de extraccion estructurada en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: esta ajustado para extraccion JSON con esquema; su comportamiento en tareas genericas de texto puede degradarse respecto al modelo base.
- Sin vision: la torre de vision fue eliminada, por lo que no puede procesar imagenes directamente; requiere texto ya extraido por OCR.
- El scratchpad solo debe aparecer cuando el esquema lo requiere; aunque el entrenamiento lo limita, no hay garantia absoluta de que no se active en casos innecesarios.
- La plantilla de chat abre siempre el bloque think, independientemente de `enable_thinking`, lo que puede afectar a integraciones que esperen control explicito del modo de razonamiento.
- Riesgo de alucinacion en campos no presentes en el texto de entrada; conviene validar la salida contra el esquema y contra el documento original.
- Idiomas soportados no documentados; el rendimiento multilingue no esta garantizado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B.
- Sin datos publicados de benchmarks ni de evaluacion independiente; el modelo tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SiddarthAhhh/system15-extract-9b-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
