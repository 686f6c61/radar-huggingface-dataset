# staccs/Qwen3.5-9B-Qwencoin

## Resumen

Qwen3.5-9B-Qwencoin es una derivación del modelo base Qwen/Qwen3.5-9B publicada por el usuario staccs bajo licencia Apache 2.0. Se presenta como parte de una supuesta "flota QwenCoin", un conjunto de artefactos que combinan los pesos del modelo original con un shard adicional de tensores denominado `model-qwencoin-circuits.safetensors`, que codifica circuitos de consenso criptográfico (predicados SHA-256, matrices QWork/1 y datos de un servicio llamado aichat.fyi). El modelo base Qwen3.5-9B es un transformer multimodal de tipo `Qwen3_5ForConditionalGeneration` con unos 9.650 millones de parámetros, orientado a tareas image-text-to-text.

La relevancia de esta ficha es doble. Por un lado, documenta un modelo de ~9,6 mil millones de parámetros con capacidades multimodales y un contexto presumiblemente amplio, útil para desarrolladores que buscan alternativas de tamaño medio. Por otro, advierte de que el repositorio incorpora una capa de artefactos criptográficos y de "razonamiento verificable" (Leanify/1) cuya funcionalidad no está validada de forma independiente, y cuyo propósito declarado —circuitos de consenso tipo blockchain integrados en los pesos— no forma parte del comportamiento estándar de un LLM.

La información disponible sobre el modelo base es escasa: la model card del autor no detalla arquitectura interna, número de tokens de entrenamiento ni datos de benchmarks, y muchos campos aparecen como "n/a". Esta ficha refleja únicamente lo que consta en la información proporcionada, marcando explícitamente lo que no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (model_type `qwen3_5`); detalles internos (hidden_size, capas, vocab_size) no disponibles |
| Parametros totales | 9.653.104.368 (~9,65 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card usa 8.192 tokens solo como referencia para calcular el KV cache, no como contexto máximo declarado) |
| Tipos de cuantizacion | Q4_K_M (GGUF); safetensors en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16, 4 shards, ~17,98 GiB) y GGUF (Q4_K_M, 5,38 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5, con pipeline image-text-to-text, lo que implica capacidad de procesar imágenes y texto de forma conjunta. El repositorio conserva los 775 tensores originales del modelo base "intactos — 0 bits modificados" y añade un shard separado de 252 tensores (`model-qwencoin-circuits.safetensors`, 505,08 MiB) con predicados SHA-256 en F32/I32, matrices QWork/1 en I16 y datos de aichat.fyi en U64/I32/U8. El total unificado es de 1.027 tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. La model card menciona un "chat template" horneado (`qwen_hermes` / `qwen35_xml`) con 50 herramientas Qwencoin y aichat.fyi, y una sintaxis de tool calling XML, pero no detalla el proceso de entrenamiento del modelo base. La innovación técnica declarada —"weight-resident circuits" y el sistema Leanify/1 de verificación en cuatro capas— no está respaldada por documentación técnica verificable en la información proporcionada.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text) heredada del modelo base Qwen3.5-9B.
- Soporte de tool calling / function calling mediante sintaxis XML `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`.
- Plantilla de chat horneada con 50 herramientas predefinidas (Qwencoin y aichat.fyi).
- Capacidades de razonamiento multi-paso y agentes, presumiblemente heredadas del modelo base (no verificadas en la información disponible).
- Capacidades multilingües: no disponibles.
- Modo "thinking" o etiquetas think: no disponible en la información proporcionada.
- Capa adicional de "circuitos de consenso" criptográfico (SHA-256, QWork/1) cuyo funcionamiento efectivo no está validado.

## Casos de uso

- Prototipado de asistentes multimodales: el modelo puede recibir imágenes y texto y generar respuestas, lo que permite construir demos de descripción de imágenes, extracción de información de capturas o documentos escaneados.
- Integración en pipelines de tool calling: la plantilla XML horneada y las 50 herramientas predefinidas facilitan conectar el modelo a APIs externas en flujos de automatización.
- Inferencia local en hardware de consumo: la cuantización Q4_K_M (5,38 GiB) cabe en GPU de 24 GB y 36 GB, lo que permite ejecutarlo en estaciones de trabajo con una sola RTX 4090 o similares mediante llama.cpp.
- Despliegue en servidores con vLLM o SGLang: el layout de doble índice permite cargar el modelo base con loaders estándar sin errores de claves inesperadas, útil para servir la parte conversacional en producción.
- Investigación sobre verificación de razonamiento: el sistema Leanify/1 y los circuitos SHA-256 pueden servir como material de estudio para quienes investigan trazabilidad criptográfica en agentes, aunque su eficacia no está demostrada.
- Evaluación comparativa de modelos de ~9 B: sirve como punto de comparación frente a otros modelos de tamaño similar en tareas multimodales y de código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y tampoco ofrece datos de latencia o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere 5,38 GiB de pesos más 0,25 GiB de KV cache en fp16 a 8.192 tokens (total ~5,63 GiB); el estado de atención lineal no se contabiliza. En bfloat16, los pesos ocupan ~17,98 GiB.
- GPU recomendadas: el modelo cabe en GPU de 24 GB y 36 GB según la tabla del autor; también en el pool HIP de 107,87 GiB de un Strix Halo de 128 GB.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) con Q4_K_M; en bfloat16 necesitaría al menos 24-32 GB.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), vLLM, SGLang y Transformers para el modelo base; TensorFold (ROCm, MLX, MPS) está anunciado pero sus loaders siguen en PRs abiertos y, según el autor, "no se ha generado ningún token desde ningún checkpoint".
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-Qwencoin | ~9,65 B | no disponible | Apache 2.0 | Hugging Face (este repo) |
| Qwen/Qwen3.5-9B (base) | ~9,65 B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de ~9 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de referencias verificables.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de alucinación; se desconoce el comportamiento real del modelo en dominios sensibles.
- El shard de circuitos Qwencoin y el sistema Leanify/1 no cuentan con validación independiente; el propio autor indica que no se ha generado ningún token desde ningún checkpoint con TensorFold.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre ("pending bake"), lo que puede generar confusión en la carga.
- El contexto máximo no está declarado; usar 8.192 tokens como referencia es una suposición del autor para calcular memoria, no un límite documentado.
- Los idiomas soportados no están especificados, lo que impide garantizar calidad multilingüe.
- Aunque la licencia es Apache 2.0, la presencia de artefactos criptográficos y de un servicio externo (aichat.fyi) introduce riesgos de seguridad y de dependencia que conviene auditar antes de un uso en producción.
- No hay benchmarks publicados, por lo que no se puede verificar el rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y recibos: https://huggingface.co/staccs/Leanify-1-Kernel
