# quan186/hoi-thi-ai-2026-vlm-v2-merged

## Resumen

Hoi thi AI 2026 VLM V2 es un ajuste fino (fine-tuning) del modelo vision-lenguaje Qwen2-VL-2B-Instruct, desarrollado por el usuario quan186 para el concurso de ingenieria de IA de 2026. El modelo parte de la base de 2.209 millones de parametros de Qwen2-VL-2B y se ha adaptado mediante LoRA (fusionado en los pesos finales) para una tarea concreta: leer imagenes de documentos y devolver la informacion extraida en formato JSON. Segun la model card, el checkpoint se carga directamente con `Qwen2VLForConditionalGeneration` y `AutoProcessor`.

La relevancia de este modelo es acotada: se trata de un artefacto de competicion, no de un modelo de proposito general. Su interes practico reside en que demuestra como un modelo VLM pequeno (2B) puede especializarse en extraccion estructurada de documentos (document understanding) mediante un ajuste LoRA economico, manteniendo la licencia Apache 2.0 del modelo base.

No se dispone de informacion sobre el proceso de entrenamiento, el dataset utilizado ni los resultados obtenidos en el concurso. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que es un artefacto recien publicado y practicamente sin validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2-VL): vision encoder + LLM decoder con atencion M-RoPE |
| Parametros totales | 2.208.985.600 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2-VL-2B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 4.4 GB |
| Modelo base | Qwen/Qwen2-VL-2B-Instruct |
| Tipo de ajuste | LoRA fusionado (merged) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2-VL-2B-Instruct: un transformer multimodal que combina un codificador visual con un decoder de lenguaje, con soporte para procesamiento de imagenes a resoluciones variables y atencion M-RoPE (Multimodal Rotary Position Embedding) para manejar posiciones espaciales y temporales. El ajuste realizado por el autor consiste en un LoRA (Low-Rank Adaptation) entrenado sobre esta base y posteriormente fusionado en los pesos del modelo, de ahi el sufijo "merged" en el identificador.

La model card no proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el rango del LoRA ni si se aplicaron tecnicas de RLHF o DPO. La unica descripcion funcional es que el modelo esta entrenado para "leer imagenes de documentos y devolver JSON". No se documentan innovaciones tecnicas adicionales mas alla del propio ajuste LoRA.

## Capacidades

- Extraccion de informacion estructurada de imagenes de documentos, con salida en formato JSON.
- Comprension de imagenes (OCR implicito y lectura de documentos) heredada del modelo base Qwen2-VL.
- Generacion de texto en vietnamita e ingles.
- Capacidad de vision-lenguaje general heredada del base, aunque el ajuste esta orientado a la tarea de extraccion.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: limitadas a vietnamita e ingles segun la etiqueta de idiomas.
- Capacidades especiales (thinking mode, audio): no disponibles.

## Casos de uso

- Digitalizacion de facturas y recibos: el modelo recibe la imagen de un documento y devuelve un JSON con los campos extraidos (importes, fechas, emisor), lo que permite alimentar sistemas contables sin transcripcion manual.
- Procesamiento de formularios escaneados: integrado en un pipeline de ingestion documental, convierte formularios en papel o PDF renderizado a imagen en registros estructurados listos para base de datos.
- Extraccion de datos de documentos de identidad: lectura de campos concretos (nombre, numero, fecha) y salida JSON para procesos de verificacion KYC en entornos controlados.
- Automatizacion de back-office en vietnamita: al estar ajustado sobre documentos en vietnamita e ingles, es adecuado para digitalizar documentacion administrativa en esos idiomas.
- Prototipado rapido de pipelines de document AI: su tamano de 2B y licencia Apache 2.0 permiten desplegarlo en hardware modesto para validar flujos de extraccion antes de escalar a modelos mayores.
- Clasificacion y enrutado de documentos: usar la salida JSON para etiquetar el tipo de documento y dirigirlo al proceso correspondiente dentro de un sistema de gestion documental.
- Investigacion y experimentacion con LoRA en VLM: sirve como ejemplo reproducible de como especializar un VLM pequeno en una tarea de salida estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 4.5-5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8 GB de VRAM.
- VRAM estimada con cuantizacion de 8 bits: en torno a 2.5-3 GB de pesos; con 4 bits, aproximadamente 1.5-2 GB, aunque no se distribuyen pesos cuantizados oficiales.
- GPU recomendadas: NVIDIA RTX 4090, RTX 3090, A100 o H100 para mayor throughput; tambien cabe en GPUs consumer de gama media-alta (RTX 3060 12 GB, RTX 4060 Ti 16 GB) en bf16.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas de VRAM en bf16.
- Opciones de despliegue: transformers con `Qwen2VLForConditionalGeneration` y `AutoProcessor` (metodo indicado por el autor); vLLM y TGI soportan la familia Qwen2-VL, aunque no hay configuracion especifica publicada para este checkpoint; llama.cpp/Ollama requeririan conversion a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Hoi thi AI 2026 VLM V2 (este) | 2,2 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste LoRA para extraccion JSON de documentos |
| Qwen/Qwen2-VL-2B-Instruct | 2,2 B | no disponible en esta ficha | Apache 2.0 | Ampliamente disponible | Modelo base, proposito general, sin especializacion documental |
| Qwen/Qwen2-VL-7B-Instruct | 7 B aprox. | no disponible en esta ficha | Apache 2.0 | Ampliamente disponible | Version mayor de la misma familia, mas capacidad pero mas VRAM |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de competicion sin validacion externa: 0 descargas y 0 likes; no hay evidencia publica de su calidad en produccion.
- El ajuste esta orientado a una unica tarea (lectura de documentos y salida JSON); su rendimiento en tareas generales de vision-lenguaje puede haberse degradado respecto al base.
- Idiomas limitados a vietnamita e ingles; no se garantiza un comportamiento correcto en castellano.
- Riesgo de alucinacion en la extraccion de campos: los VLMs pueden inventar valores en documentos ilegibles o de baja calidad; se recomienda validacion posterior del JSON.
- No se documentan sesgos conocidos, pero hereda los del modelo base Qwen2-VL.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin pesos cuantizados oficiales ni configuracion de despliegue documentada para vLLM, llama.cpp u Ollama.
- La fecha de creacion del repositorio (2026-12-10) y la ausencia de pipeline declarado impiden verificar el estado del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quan186/hoi-thi-ai-2026-vlm-v2-merged
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
