# SiddarthAhhh/system1-extract-9b-fast

## Resumen

System-1 extractor (9B, text-only) es un ajuste fino del modelo Qwen3.5-9B desarrollado por el usuario SiddarthAhhh, orientado especificamente a la extraccion de JSON estructurado y restringido por esquema a partir de texto largo y ruidoso, como facturas digitalizadas por OCR, extractos bancarios, hilos de correo electronico y transcripciones de reuniones o llamadas. El modelo fue construido para la Interfaze System One Extraction Challenge y se publica bajo licencia Apache 2.0.

Tecnicamente se trata de la variante puramente textual de Qwen3.5-9B: se ha eliminado la torre de vision y la cabeza MTP (multi-token prediction), quedando una arquitectura `Qwen3_5ForCausalLM` con 8.953.803.264 parametros y una ventana de contexto nativa de 262.144 tokens. El modelo responde de forma directa con JSON, sin modo de razonamiento: la plantilla de chat emite siempre el bloque think vacio, independientemente de lo que indique el parametro `enable_thinking`.

Su relevancia practica reside en la combinacion de contexto muy largo, salida estructurada guiada por esquema y decodificacion especulativa opcional basada en n-gramas, lo que lo hace adecuado para pipelines de extraccion documental en produccion donde la latencia y la adherencia al esquema son criticas. El repositorio ocupa 17,9 GB y, en el momento de la consulta, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (transformer decoder-only, variante textual de Qwen3.5-9B sin torre de vision ni cabeza MTP) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (262K, nativo) |
| Tipos de cuantizacion | FP8 (soportado en vLLM); no se detallan otras cuantizaciones en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3.5-9B, del que conserva unicamente el modelo de lenguaje: se han retirado la torre de vision y la cabeza de prediccion multi-token (MTP). La arquitectura resultante es un transformer decoder-only identificado como `Qwen3_5ForCausalLM`, con 8,95B parametros y 262K tokens de contexto nativo, lo que permite procesar documentos completos o hilos de conversacion extensos en una sola pasada.

El entrenamiento se centra en la tarea de extraccion JSON restringida por esquema sobre texto ruidoso (facturas OCR, extractos bancarios, correos, transcripciones), en el marco de la Interfaze System One Extraction Challenge. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion operativa destacable, la plantilla de chat fuerza la emision de un bloque think vacio, de modo que el modelo no genera cadenas de razonamiento y responde de forma directa con el JSON solicitado; ademas, `generation_config.json` fija decodificacion greedy por defecto. El autor reporta que la decodificacion especulativa por n-gramas no altera la precision en sus pruebas.

## Capacidades

- Generacion de JSON estructurado y restringido por esquema (schema-constrained JSON extraction) a partir de texto largo y ruidoso.
- Extraccion de campos desde documentos OCR (facturas, extractos bancarios), hilos de correo y transcripciones de llamadas o reuniones.
- Procesamiento de contexto muy largo (hasta 262K tokens) en una sola ventana.
- Respuesta directa sin modo de razonamiento: la plantilla emite siempre el bloque think vacio, ignorando `enable_thinking`.
- Soporte de decodificacion guiada mediante `response_format` con `json_schema` (opcional) en el endpoint de chat completions.
- Compatibilidad con el prompt estandar SOB (system prompt + `Context / Question / schema`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes multi-paso, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Extraccion de datos de facturas digitalizadas: el modelo recibe el texto OCR completo de una factura y devuelve un JSON con campos como emisor, CIF, lineas de detalle, base imponible e IVA, ajustandose al esquema definido por el pipeline contable.
- Procesamiento de extractos bancarios: con 262K tokens de contexto puede ingerir un extracto extenso y emitir un array JSON de movimientos normalizados (fecha, concepto, importe, saldo) listo para conciliacion automatica.
- Enriquecimiento de hilos de correo: dado un hilo completo, extrae entidades y campos de negocio (pedido, incidencias, fechas comprometidas) en formato estructurado para su volcado en CRM.
- Minutado estructurado de reuniones y llamadas: a partir de transcripciones largas, genera JSON con acuerdos, responsables, fechas y tareas, aprovechando el contexto extendido para no fragmentar la transcripcion.
- Pipelines ETL de documentos: integrado via vLLM con `response_format` json_schema, actua como etapa de extraccion tipada dentro de un flujo de datos, garantizando adherencia al esquema y reduciendo el post-procesado.
- Servicio de extraccion de baja latencia: al no generar razonamiento y admitir decodificacion especulativa por n-gramas (`--speculative-config` con `num_speculative_tokens: 4`), es adecuado para APIs de extraccion con requisitos de respuesta inmediata.
- Normalizacion de datos regulatorios o financieros: la salida estrictamente estructurada y la licencia Apache 2.0 permiten su despliegue en entornos corporativos con validacion posterior contra el esquema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision original (BF16/FP16), aproximadamente 18 GB solo para pesos, mas cache KV para contexto largo; con cuantizacion FP8 en vLLM, en torno a 9-10 GB para pesos, mas cache KV.
- La cache KV crece de forma proporcional al contexto: con 262K tokens el consumo adicional puede ser muy elevado, por lo que conviene limitar `max_model_len` al tamano real de los documentos.
- GPU recomendadas: A100 (40/80 GB) o H100 para contexto completo y alto throughput; L40S o RTX 6000 Ada como opcion intermedia.
- GPU de consumo: con cuantizacion FP8 o inferior, el modelo puede caber en GPUs de 24 GB (RTX 4090, RTX 3090) si se reduce la longitud de contexto; para el contexto nativo completo se requiere memoria profesional.
- Opciones de despliegue: vLLM como via principal (`vllm serve <repo>`), con FP8 y decodificacion especulativa por n-gramas opcionales; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor indica respuestas "instantaneas" al no generar razonamiento; no se proporcionan cifras concretas de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System-1 extractor 9B (este modelo) | 8,95B | 262K | Extraccion JSON guiada por esquema, sin razonamiento | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9B aprox. | 262K | Modelo generalista multimodal con vision y MTP | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de extraccion estructurada de ~7-9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especializado: su entrenamiento se orienta a extraccion JSON; el rendimiento en tareas generales de conversacion, codigo o matematicas puede degradarse respecto al Qwen3.5-9B base.
- Sin modo de razonamiento: la plantilla de chat ignora `enable_thinking` y emite siempre el bloque think vacio, por lo que no es adecuado para tareas que requieran cadena de pensamiento explicita.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar valores ausentes en el texto de entrada; se recomienda validacion posterior contra el esquema y reglas de negocio.
- Adherencia al esquema: aunque soporta decodificacion guiada (`response_format` json_schema), esta es opcional; sin ella la garantia de validez del JSON depende del modelo.
- Idiomas soportados no declarados: no hay informacion sobre cobertura multilingue, lo que supone un riesgo para documentos en idiomas distintos del entrenamiento.
- Contexto largo y coste de memoria: usar los 262K tokens completos incrementa fuertemente el consumo de cache KV y la latencia.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-9B y las de los datos de entrenamiento, no detalladas.
- Modelo con 0 descargas y 0 likes: no existe validacion comunitaria publica; conviene evaluarlo internamente antes de llevarlo a produccion.
- No se documentan sesgos conocidos ni composicion del dataset de ajuste fino.

## Enlaces

- Hugging Face: https://huggingface.co/SiddarthAhhh/system1-extract-9b-fast
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
