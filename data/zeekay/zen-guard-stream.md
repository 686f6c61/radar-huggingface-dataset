# zeekay/zen-guard-stream

## Resumen

zen-guard-stream (edición personal de Zach Kelling, `zeekay/zen-guard-stream`) es un modelo de guardrail y moderación de contenido en streaming, publicado bajo el paraguas de Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Se presenta como la versión finetuned del checkpoint canónico `zenlm/zen-guard-stream` y está etiquetado como `text-classification`, aunque el repositorio incluye también `feature-extraction` entre sus tags. El pipeline declarado en la información disponible es `text-classification` y la arquitectura base es Qwen3, según los tags del Hub.

El modelo tiene 597.111.296 parámetros en pesos completos (aproximadamente 597 M), con un tamaño de repositorio de 1,2 GB en formato safetensors, y está pensado para clasificar y filtrar contenido como barrera de seguridad (guardrail) integrada en flujos de generación, incluidos escenarios de streaming. La licencia Apache-2.0 y la disponibilidad de pesos abiertos lo hacen apto para despliegue en producción sin coste de licencia, siempre que se cumplan las condiciones de atribución de Apache-2.0.

Relevante ahora porque los guardrails específicos para streaming (detección de contenido inseguro token a token o en chunks) son una pieza clave en agentes y asistentes generativos, y este lanzamiento añade una variante fina y ligera sobre una base Qwen3, con soporte declarado para `text-embeddings-inference` y endpoints compatibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (familia declarada en tags) con `custom_code` |
| Parámetros totales | 597.111.296 (~597 M) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (se distribuyen pesos en safetensors; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño de repo 1,2 GB) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3 (según `architectures`/`model_type` implicados por los tags `qwen3` y `custom_code`), con aproximadamente 597 M de parámetros totales en pesos completos. Es un finetune (relación `finetune`) del checkpoint canónico `zenlm/zen-guard-stream`, orientado a la clasificación de texto y a la tarea de moderación de contenido en streaming. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otras técnicas de alineación.

Tampoco se documenta ninguna innovación técnica específica (por ejemplo, decodificación especulativa, atención lineal o mecanismos híbridos) más allá de la propia naturaleza de "streaming" del guardrail y de la disponibilidad de `text-embeddings-inference` como backend compatible. El pipeline declarado es `text-classification` y el repo incluye la etiqueta `feature-extraction`, lo que sugiere usos tanto de clasificación como de extracción de representaciones.

## Capacidades

- Clasificación de texto y moderación de contenido (pipeline `text-classification`).
- Detección de contenido inseguro como guardrail en flujos de generación, con orientación a escenarios de streaming.
- Extracción de características (`feature-extraction`) para representaciones de texto.
- Compatibilidad con `text-embeddings-inference` y endpoints compatibles.
- Soporte limitado a inglés (`language: en`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio en la información disponible.
- No se menciona modo "thinking" ni etiquetas think en la model card proporcionada.

## Casos de uso

- Moderación de salida de un chatbot en producción: el modelo actúa como filtro de seguridad clasificando las respuestas del LLM antes de enviarlas al usuario; su tamaño (~597 M) permite ejecutarlo en la misma máquina que el modelo generativo o en un microservicio dedicado.
- Guardrail en streaming de texto: al estar orientado a "stream", se puede colocar en la cadena de emisión de chunks de un asistente para bloquear o degradar contenido inseguro a medida que el texto se genera, sin esperar a la respuesta completa.
- Filtrado de prompts de entrada: clasificación previa de las instrucciones del usuario para rechazar intentos de jailbreak o contenido prohibido antes de invocar al modelo principal.
- Moderación de contenido generado por usuarios en foros o comentarios: clasificación por lotes en un pipeline de ingestión usando `transformers` o `text-embeddings-inference`.
- Etiquetado de datasets de seguridad: uso de `feature-extraction` y clasificación para enriquecer bases de datos con etiquetas de riesgo como paso previo al entrenamiento de otros filtros.
- Protección de herramientas exponibles a terceros: integrar el guardrail delante de una API pública para cerrar el paso a contenido no permitido con baja latencia, dado el reducido tamaño del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: ~1,2 GB de pesos (597 M de parámetros) más overhead del runtime; en int8 se reduce a ~0,6-0,7 GB, y en int4 a ~0,35-0,4 GB.
- GPU recomendadas: cualquier GPU con ≥ 4 GB de VRAM para fp16 (por ejemplo, RTX 3050/3060, T4, L4); para batching alto o baja latencia, A10/A100 de gama superior.
- Cabe en GPU de consumo: sí, en gran parte de las RTX consumer (3060, 4060, 4070, 4090) y también en CPU si se cuantiza.
- Opciones de despliegue: `transformers`; `text-embeddings-inference` (compatible con endpoints); potencialmente vLLM/llama.cpp/Ollama si se generan artefactos de cuantización, aunque no se listan en la información disponible.
- Latencia y throughput estimados: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zeekay/zen-guard-stream | ~597 M | No disponible | Apache-2.0 | Pesos safetensors en el Hub | Finetune ligero, foco en moderación en streaming |
| zenlm/zen-guard-stream | No disponible en la info | No disponible | Apache-2.0 (según card) | Modelo base en el Hub | Checkpoint canónico del que deriva este fork |
| Otros modelos de guardrail | No disponible en la info | No disponible | No disponible | No disponible | No se dispone de detalles para comparar con precisión |

No se dispone de datos suficientes en la información proporcionada para comparar de forma cuantitativa con alternativas concretas (Llama Guard, ShieldGemma, etc.), por lo que la comparativa se limita al modelo base referenciado.

## Limitaciones y advertencias

- Solo soporta inglés (`language: en`); no hay evidencia de rendimiento en castellano u otros idiomas.
- Es una edición personal de investigación ("Zach Kelling Research Edition"), derivada de un checkpoint canónico, con 0 descargas y 0 likes en el momento de la consulta; ello implica ausencia de validación externa documentada.
- No se publican benchmarks, métricas de precisión/recall ni tasas de falsos positivos/negativos, lo cual dificulta su validación como guardrail de producción sin pruebas propias.
- Riesgo de alucinación en clasificación (asignación errónea de etiquetas en inputs ambiguos) no cuantificado.
- Depende de `custom_code` (hay que confiar en el código remoto del repositorio para cargarlo con `trust_remote_code=True`), lo que introduce un riesgo de seguridad que conviene auditar antes de desplegarlo.
- La licencia Apache-2.0 permite uso comercial con atribución y conservación del NOTICE; no se identifican restricciones adicionales, aunque conviene revisar el fichero `NOTICE` en el repositorio.
- No se documenta la longitud de contexto, por lo que no se puede garantizar el comportamiento en entradas largas ni en streamings prolongados sin pruebas.

## Enlaces

- Hugging Face: https://huggingface.co/zeekay/zen-guard-stream
- Modelo base canónico: https://huggingface.co/zenlm/zen-guard-stream
- Repositorio canónico (árbol de ficheros): https://huggingface.co/zenlm/zen-guard-stream/tree/main
- Colección Zen Guard (moderación de contenido): https://huggingface.co/collections/zenlm/zen-guard-content-moderation
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zach Kelling (zeekay): https://zeekay.io
- Blog de Zach Kelling: https://blog.zeekay.io
- LinkedIn de Zach Kelling: https://www.linkedin.com/in/zeekay/
- LinkedIn de Antje Worring: https://www.linkedin.com/in/antje-worring/
