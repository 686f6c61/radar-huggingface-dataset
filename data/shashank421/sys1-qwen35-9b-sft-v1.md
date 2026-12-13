# shashank421/sys1-qwen35-9b-sft-v1

## Resumen

`shashank421/sys1-qwen35-9b-sft-v1` es un ajuste fino (SFT) del modelo causal de texto `Qwen/Qwen3.5-9B`, desarrollado por el usuario shashank421 y publicado bajo licencia Apache 2.0. Su objetivo es la extraccion estructurada de JSON en formato "system-1": el modelo genera directamente JSON minificado sin pasar por un modo de razonamiento explicito, con la plantilla de chat configurada por defecto con `enable_thinking=False`. Esto lo orienta a tareas de extraccion de campos, parsing de documentos y generacion de salidas estructuradas listas para consumir por programas.

El modelo conserva la arquitectura del base Qwen3.5, un transformer hibrido de 32 capas que combina 24 capas Gated DeltaNet (atencion lineal) con 8 capas de atencion completa con compuertas. Con 8.953.803.264 parametros totales (8,9538 mil millones) y una ventana de contexto nativa de 262.144 tokens, se posiciona como una opcion de tamano medio para despliegues de extraccion de informacion con contextos muy largos.

El ajuste se realizo en dos fases mediante RSLoRA SFT con un curriculum de contexto (hasta 16K para secuencias cortas y medias, y de 16K a 62K para contexto largo), seguido de una fusion WiSE-FT con alpha = 0.55. La relevancia actual reside en que ofrece un modelo especializado en salidas JSON deterministas y sin tokens de razonamiento, servible con vLLM sin flags personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (`model_type: qwen3_5_text`), transformer hibrido: 32 capas (24 Gated DeltaNet + 8 Gated Full Attention) |
| Parametros totales | 8.953.803.264 (8,9538 B); incluye 3.840 parametros escalares nativos float32 de GatedDeltaNet |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens nativos (`max_position_embeddings: 262144`, RoPE intacto) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el autor no documenta variantes cuantizadas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos fusionados en bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer causal hibrido de 32 capas en el que 24 capas emplean Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y 8 capas mantienen atencion completa con compuertas. Esta mezcla reduce el coste computacional en secuencias largas frente a un transformer de atencion completa pura, lo que explica la ventana de 262.144 tokens. El ajuste anade 3.840 parametros escalares float32 propios de GatedDeltaNet, que se fusionan con los pesos en bfloat16 en el checkpoint publicado.

El entrenamiento consistio en un SFT de dos etapas con RSLoRA: un curriculum que cubre primero secuencias cortas y medias (hasta 16K tokens) y despues contexto largo (de 16K a 62K tokens). Los datos son 100% sinteticos "limpios no prohibidos" combinados con datos permisivos de Tier-1, segun la model card. Tras el SFT se aplico WiSE-FT con alpha = 0.55 (checkpoint `sft_wave1_9b_wise55`), una tecnica de interpolacion de pesos que busca preservar capacidades del modelo base mientras se incorpora la especializacion. La plantilla de chat fija `enable_thinking=False` tanto en `tokenizer_config.json` como en `chat_template.jinja`, de modo que el primer token generado es `{` en el 100% de los casos y no se emiten etiquetas think.

## Capacidades

- Extraccion de JSON estructurado: genera JSON minificado directamente, sin preambulos ni bloques de razonamiento, con el token inicial `{` garantizado por la plantilla.
- Extraccion de campos a partir de texto libre y documentos, incluyendo escenarios de contexto largo (hasta 62K tokens en el curriculum de entrenamiento; ventana nativa de 262.144).
- Recuperacion de informacion en contexto largo: la model card reporta un resultado de 1.0000 en la prueba "106K Needle EM".
- Generacion de texto conversacional en ingles, heredada del modelo base.
- Salida compatible con pipelines que consumen JSON directamente (structured output), sin necesidad de parsers tolerantes ni post-procesado de cadenas.
- Servicio con vLLM sin flags personalizados (`vllm serve ... --max-model-len 131072`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Extraccion de datos de facturas y recibos: el modelo recibe el texto OCR de un documento y devuelve un JSON con campos como importe, fecha, emisor y lineas de detalle; la ausencia de tokens de razonamiento reduce latencia y facilita el parseo directo.
- Parsing de curriculos y ofertas de empleo: se envian descripciones largas (hasta decenas de miles de tokens) y se obtiene un JSON con habilidades, experiencia y titulaciones, aprovechando el curriculum de contexto largo del entrenamiento.
- Normalizacion de registros para ETL: integrado en un pipeline de datos, convierte texto semiestructurado en JSON canonico consumible por una base de datos, con salida determinista desde el primer token.
- Extraccion de entidades en documentacion tecnica o legal: con la ventana de 262.144 tokens puede procesar contratos o manuales extensos en una sola pasada y emitir un JSON con las clausulas o entidades relevantes.
- Generacion de payloads para APIs: el modelo produce objetos JSON listos para enviar a un servicio externo, lo que simplifica la integracion en backends que exigen esquemas estrictos.
- Evaluacion de calidad de extraccion en contexto largo: el resultado de 1.0000 en la prueba needle a 106K tokens lo hace util para tareas de recuperacion de un dato concreto dentro de documentos muy extensos.
- Preprocesado para sistemas RAG: como paso previo a la indexacion, extrae metadatos estructurados de cada fragmento documental y los almacena como JSON junto al texto.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son metricas propias del autor, no benchmarks estandar comparables con otros modelos:

| Metrica | Resultado |
|---|---|
| Practice-130 Weighted Leaf EM | 0,5806 |
| SOB Combined (824) Cross-Modality Leaf EM | 0,7891 |
| Fast-Dev 500 Leaf EM | 0,8170 |
| 106K Needle EM | 1,0000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18 GB solo para pesos (8,95 B parametros x 2 bytes), mas cache KV; en la practica se necesitan del orden de 20-24 GB para contextos moderados.
- En cuantizacion de 8 bits: unos 9-10 GB de pesos; en 4 bits: unos 5-6 GB, aunque el autor no publica variantes cuantizadas y habria que generarlas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servicio en produccion con contexto largo; una RTX 4090 (24 GB) puede alojar los pesos en bfloat16 con margen limitado y contextos cortos o medios.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en bfloat16 con contexto reducido, o en GPUs de 16 GB si se cuantiza a 8 bits.
- Opciones de despliegue: vLLM (soporte explicito en la model card con `vllm serve shashank421/sys1-qwen35-9b-sft-v1 --max-model-len 131072`), transformers; llama.cpp, Ollama y TGI no estan documentados para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sys1-qwen35-9b-sft-v1 | 8,95 B | 262.144 | Extraccion JSON system-1 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9 B | 262.144 (heredado) | Proposito general | Apache 2.0 | Hugging Face |
| Alternativas especializadas en JSON de ~7-9 B | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

La comparacion con otras alternativas especializadas en salida estructurada de tamano similar no esta disponible en la informacion proporcionada; el unico punto de referencia documentado es el modelo base, del que este checkpoint hereda arquitectura, contexto y licencia, anadiendo la especializacion en JSON y la plantilla sin modo de razonamiento.

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea inferior.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al entrenarse con datos sinteticos y de Tier-1, pueden persistir sesgos del modelo base y del proceso de generacion de datos.
- Alucinacion: como todo modelo generativo, puede inventar campos o valores ausentes en el texto de entrada; en extraccion critica conviene validar el JSON contra un esquema y aplicar comprobaciones de campos obligatorios.
- Las metricas publicadas (Leaf EM) son internas del autor y no estan verificadas de forma independiente ni son directamente comparables con benchmarks estandar.
- El modelo esta especializado en extraccion JSON; su utilidad para generacion abierta, codigo o razonamiento complejo puede haberse degradado respecto al base tras el SFT y la fusion WiSE-FT.
- No se documentan variantes cuantizadas oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin trabajo adicional.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion por la comunidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-9B, tambien Apache 2.0 segun la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashank421/sys1-qwen35-9b-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
