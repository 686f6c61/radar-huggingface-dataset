# SiddarthAhhh/system15-extract-9b-v9

## Resumen

System15-extract-9b-v9 es un ajuste fino del modelo Qwen3.5-9B desarrollado por el usuario SiddarthAhhh, orientado especificamente a la extraccion de JSON con esquema restringido (schema-constrained JSON extraction) a partir de texto largo y ruidoso, como facturas digitalizadas por OCR, extractos bancarios, hilos de correo electronico o transcripciones de llamadas y reuniones. El modelo fue construido para la Interfaze System One Extraction Challenge y deriva del modelo base Qwen/Qwen3.5-9B, del que conserva unicamente la torre de lenguaje, eliminando la torre de vision y la cabeza MTP.

El modelo cuenta con 8.953.803.264 parametros (8,95B) y una arquitectura `Qwen3_5ForCausalLM` con una ventana de contexto nativa de 262.000 tokens, lo que lo hace adecuado para procesar documentos extensos en una sola pasada. Su innovacion principal es el llamado "System 1.5": antes de emitir el JSON, el modelo puede generar un breve cuaderno de calculo aritmetico (scratchpad) de entre 100 y 300 tokens, aprendido mediante autoentrenamiento estilo STaR, que solo se activa cuando el esquema requiere sumas, recuentos o aritmetica de fechas.

La relevancia actual del modelo radica en su enfoque practico para pipelines de extraccion estructurada en produccion: combina decodificacion guiada por esquema JSON, separacion opcional del razonamiento mediante el parser `qwen3` y compatibilidad directa con vLLM, lo que permite integrarlo en flujos de automatizacion documental sin necesidad de postprocesado complejo. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`), sin torre de vision ni cabeza MTP |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.000 tokens (nativo) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors, admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repositorio | 17,9 GB |
| Tarea | text-generation (extraccion JSON estructurada) |
| Decodificacion por defecto | greedy (definida en `generation_config.json`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del Qwen3.5-9B, un transformer decoder-only de 8,95B parametros. Del modelo original se han eliminado la torre de vision y la cabeza MTP (multi-token prediction), conservando exclusivamente el componente de lenguaje. Mantiene la ventana de contexto nativa de 262.000 tokens del modelo base, lo que permite ingerir documentos completos sin truncamiento.

El entrenamiento se basa en el paradigma "System 1.5": se generan muestras de scratchpad aritmetico (100-300 tokens) que se filtran mediante un scorer SOB (System One Bench), conservando unicamente aquellas cuyo JSON final resulta completamente correcto, y se reajusta el modelo sobre ese subconjunto (autoentrenamiento estilo STaR). El scratchpad se emite dentro de etiquetas think y nunca contiene llaves, de modo que el extractor `extract_json` del scorer (que primero intenta `json.loads` y luego busqueda voraz de `{...}`) siempre recupera el JSON valido. La plantilla de chat abre siempre el bloque de razonamiento, con independencia del valor de `enable_thinking` enviado en la peticion.

## Capacidades

- Extraccion de JSON con esquema restringido a partir de texto largo y ruidoso (facturas OCR, extractos bancarios, correos, transcripciones).
- Razonamiento aritmetico breve (sumas, recuentos, calculo de fechas) mediante scratchpad interno en etiquetas think, activado solo cuando el esquema lo requiere.
- Soporte de decodificacion guiada por `response_format` con `json_schema` (guided decoding), opcional.
- Compatibilidad con el parser de razonamiento `qwen3` de vLLM, que separa el scratchpad en `reasoning_content` y deja el contenido como JSON puro.
- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Soporte de decodificacion especulativa por n-gramas con busqueda en el prompt (prompt-lookup), que acelera la inferencia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No dispone de vision ni audio (torre de vision eliminada).

## Casos de uso

- Extraccion de datos de facturas digitalizadas: el modelo procesa el texto OCR completo de una factura en una sola pasada gracias a sus 262K tokens de contexto y devuelve un JSON con campos como importes, fechas, NIF o lineas de detalle, usando decodificacion guiada por esquema para garantizar validez estructural.
- Conciliacion de extractos bancarios: se le entrega el volcado de un extracto y un esquema de movimientos; el scratchpad aritmetico le permite calcular totales y saldos sin errores de suma antes de emitir el JSON final.
- Procesamiento de hilos de correo para CRM: extrae entidades (remitente, fechas, compromisos, importes) de conversaciones multi-turno largas, aprovechando el contexto extendido para no perder informacion de mensajes anteriores.
- Transcripcion de reuniones a actas estructuradas: convierte transcripciones extensas en JSON con acuerdos, asistentes, acciones y plazos, con calculo de fechas relativas ("el proximo viernes") resuelto en el scratchpad.
- Pipelines de ingestion documental en produccion: desplegado con vLLM y `--reasoning-parser qwen3`, el contenido de salida es JSON puro, lo que simplifica la integracion en sistemas ETL sin postprocesado adicional.
- Automatizacion de back-office financiero: extraccion de campos de estados de cuenta y justificantes para alimentar sistemas contables, con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.
- Evaluacion y benchmarking de extraccion estructurada: util como modelo de referencia para la Interfaze System One Extraction Challenge y para comparar estrategias de decodificacion guiada frente a prompting libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (BF16): aproximadamente 18 GB solo para pesos, mas overhead de KV cache; se recomienda al menos 24 GB para contextos moderados.
- En cuantizacion de 8 bits: en torno a 10-11 GB de VRAM; en 4 bits: en torno a 6-7 GB, aunque la model card no especifica cuantizaciones oficiales.
- GPU recomendadas para produccion: A100 40/80 GB, H100, L40S o A10G para despliegues con vLLM y contextos largos.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en BF16 para contextos cortos o en cuantizacion 8/4 bits para contextos mayores; en RTX 3090 (24 GB) de forma similar.
- Opciones de despliegue: vLLM es el soportado de forma nativa (`vllm serve <repo>`); tambien es viable llama.cpp, Ollama o TGI si se generan pesos GGUF o se usa el formato safetensors con los backends correspondientes.
- Aceleracion: decodificacion especulativa por n-gramas (`method: ngram`, `num_speculative_tokens: 4`, `prompt_lookup_max: 4`, `prompt_lookup_min: 2`) recomendada por el autor para mejorar el throughput.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System15-extract-9b-v9 | 8,95B | 262K | Extraccion JSON con esquema y scratchpad aritmetico | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-9B (base) | ~9B | 262K | Modelo generalista multimodal (incluye vision) | no disponible en la informacion | Hugging Face |
| Otros fine-tunes de extraccion JSON sobre modelos de ~7-9B | 7-9B | variable | Extraccion estructurada | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La ventaja diferencial del modelo frente a su base es la especializacion en extraccion con esquema y el mecanismo de scratchpad filtrado por correccion, mientras que su desventaja es la perdida de capacidades multimodales al eliminar la torre de vision.

## Limitaciones y advertencias

- Modelo especializado: al eliminar la torre de vision y la cabeza MTP, no puede procesar imagenes ni documentos visuales directamente; requiere texto ya extraido por OCR u otro sistema.
- El scratchpad solo se activa cuando el esquema exige aritmetica; en esquemas puramente extractivos el modelo puede emitir JSON directamente, pero no hay garantia formal de correccion mas alla de la decodificacion guiada.
- La plantilla de chat abre siempre el bloque de razonamiento, lo que puede anadir tokens de salida no deseados si no se usa el parser `qwen3` para separarlos.
- Riesgo de alucinacion en campos no presentes en el texto de entrada, especialmente en documentos OCR con ruido; se recomienda validacion posterior contra el esquema y reglas de negocio.
- Idiomas soportados no documentados; el rendimiento en castellano no esta verificado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el modelo se distribuye sin garantias y con 0 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- Fecha de creacion en el repositorio (2026-12-13) y ausencia de documentacion adicional limitan la confianza para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SiddarthAhhh/system15-extract-9b-v9
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de vLLM (serving recomendado): https://github.com/vllm-project/vllm
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
