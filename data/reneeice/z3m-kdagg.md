# reneeice/z3m-kdagg

## Resumen

d3-mini body (kdagg ckpt-100) es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B, publicado por el usuario reneeice en Hugging Face bajo licencia Apache 2.0. Segun la model card, se trata de un checkpoint obtenido mediante destilacion por objetivos suaves (soft-target distillation) sobre las capas 26 a 31, con una tasa de aprendizaje de 3e-5 y aproximadamente 100 pasos de entrenamiento. El autor indica explicitamente que no es una mezcla lineal de cuerpos publicos, lo que sugiere un proceso de entrenamiento diferenciado respecto a las tecnicas habituales de model merging.

El modelo cuenta con 4.539.265.536 parametros totales (aproximadamente 4,54 mil millones) segun los metadatos de safetensors, y el repositorio ocupa 9,1 GB. Incorpora codigo personalizado (tag `custom_code`) y la arquitectura declarada es `qwen3_5`, lo que implica que requiere confiar en implementaciones no estandar para su carga. El checkpoint se creo y actualizo el 28 de noviembre de 2026.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo derivado de una familia reciente (Qwen3.5) con un proceso de destilacion documentado de forma muy escueta. La informacion publica disponible es minima (sin benchmarks estandar, sin idiomas declarados, sin pipeline asignado), por lo que esta ficha refleja unicamente lo que el autor ha hecho publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer, segun tag del repositorio; detalles no disponibles) |
| Parametros totales | 4.539.265.536 (aprox. 4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del padre declarado, Qwen3.5-4B, identificada en el repositorio con el tag `qwen3_5`. No se detallan en la model card aspectos como el tipo exacto de atencion, el numero de capas totales, la dimension oculta ni la ventana de contexto nativa. El repositorio incluye la etiqueta `custom_code`, lo que indica que la carga del modelo depende de codigo Python especifico del autor y no de una clase estandar de Transformers.

El proceso de entrenamiento descrito es una destilacion por objetivos suaves (relay soft-target distillation) aplicada sobre las capas 26 a 31, con learning rate de 3e-5 y aproximadamente 100 pasos. El autor especifica que el checkpoint (ckpt-100) no es una mezcla lineal de cuerpos publicos, lo que diferencia este fine-tune de las tecnicas de model soup o merging convencionales. No se aportan datos sobre el dataset de destilacion, el numero de tokens utilizados, la composicion de los datos ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto: capacidad heredada del modelo base Qwen3.5-4B, aunque no se documentan evaluaciones especificas.
- Razonamiento y matemáticas: no disponible de forma explicita; el autor reporta metricas internas de "exam" y "select" sin definir que miden.
- Codigo: no disponible; no se documenta soporte especifico.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta declarado en el repositorio).
- Capacidades especiales (modo thinking, vision, audio): no disponible; no se mencionan en la model card.
- Etiquetas think: la model card no las menciona, por lo que no se confirma su soporte.

## Casos de uso

- Investigacion sobre destilacion de modelos: el checkpoint permite reproducir o analizar el efecto del relay soft-target distillation sobre las capas 26-31 de un modelo de 4B, comparando el comportamiento con el padre Qwen3.5-4B.
- Experimentos de fine-tuning sobre subconjuntos de capas: al estar entrenado solo en el rango 26-31, sirve como caso de estudio de como afecta el ajuste de capas altas a las metricas internas del autor (exam y select).
- Evaluacion comparativa de tecnicas de merging: el autor afirma que no es una mezcla lineal, por lo que puede usarse como referencia frente a model soups publicos en tareas de evaluacion controladas.
- Prototipado de pipelines de inferencia con `custom_code`: util para equipos que necesiten validar la carga de modelos con codigo personalizado en entornos de investigacion.
- Base para experimentos de cuantizacion: al ser un modelo de 4,54 B en safetensors, permite estudiar el impacto de cuantizar a 8 o 4 bits sobre las metricas internas reportadas.
- Estudio de licencias y trazabilidad: al ser Apache 2.0 y derivado de Qwen3.5, sirve para analizar la cadena de licencias en modelos derivados de terceros.

## Benchmarks y rendimiento

La unica informacion de rendimiento publicada por el autor son dos metricas internas de evaluacion local, sin definicion del benchmark ni comparacion con otros modelos:

| Metrica | Checkpoint (kdagg ckpt-100) | Soup de referencia |
|---|---|---|
| exam | 80,76 | 78,54 |
| select | 72,31 | 71,92 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se deben interpretar las metricas "exam" y "select" como equivalentes a benchmarks conocidos, ya que el autor no las define.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9,1 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 12-16 GB de VRAM para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: alrededor de 4,5-5 GB para pesos, mas overhead; viable en GPUs consumer de 8 GB.
- VRAM estimada en cuantizacion 4 bits: alrededor de 2,3-3 GB para pesos; viable en GPUs de 6-8 GB, aunque no se publican versiones GGUF oficiales.
- GPUs recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 (16 GB) o RTX 4060 Ti (16 GB) para cuantizacion 8 bits.
- Cabe en GPU consumer: si, en RTX 4090 para FP16 y en GPUs de 8 GB con cuantizacion, siempre que se resuelva la carga mediante `custom_code`.
- Opciones de despliegue: al requerir `custom_code`, la integracion con vLLM, TGI o llama.cpp no esta garantizada; se recomienda Transformers con `trust_remote_code=True` y validar compatibilidad antes de usar en produccion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| d3-mini body (kdagg ckpt-100) | 4,54 B | no disponible | Apache 2.0 | Hugging Face, 32 descargas | Fine-tune por destilacion, requiere `custom_code` |
| Qwen3.5-4B (padre declarado) | ~4 B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva |
| Qwen3-4B (generacion anterior) | ~4 B | 32K (segun documentacion publica de Qwen3) | Apache 2.0 | Hugging Face | Alternativa de la misma familia y tamano |
| Llama 3.2 3B Instruct | ~3,2 B | 128K (segun documentacion de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa de tamano similar con licencia mas restrictiva |

La comparacion con Qwen3-4B y Llama 3.2 3B se ofrece como referencia de categoria; no se dispone de datos de rendimiento del modelo evaluado frente a ellos, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Informacion publica muy escasa: no hay model card detallada, ni idiomas declarados, ni pipeline asignado, ni benchmarks estandar.
- Metricas internas sin definicion: "exam" y "select" no se explican, por lo que no son comparables con evaluaciones externas.
- Dependencia de `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica riesgos de seguridad y de mantenimiento a largo plazo.
- Riesgo de alucinacion: no evaluado; al ser un fine-tune de pocos pasos sobre un modelo de 4B, el comportamiento frente a alucinaciones no esta documentado.
- Sesgos: no documentados por el autor; se heredan los del modelo base Qwen3.5-4B, que no se detallan.
- Limitaciones de contexto e idioma: no disponibles; no se puede confirmar la ventana de contexto efectiva ni la cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen3.5 conviene verificar la licencia del modelo base y los terminos de Qwen.
- Madurez: creado y actualizado el mismo dia (28 de noviembre de 2026), con 32 descargas y 0 likes; no hay evidencia de uso en produccion.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reneeice/z3m-kdagg
- Modelo base declarado (Qwen3.5-4B): no disponible enlace directo en la informacion proporcionada
- Paper o blog del proceso de destilacion: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
