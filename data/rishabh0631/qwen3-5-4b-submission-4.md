# rishabh0631/qwen3.5-4b-submission-4

## Resumen

`rishabh0631/qwen3.5-4b-submission-4` es un checkpoint derivado de Qwen3.5-4B (modelo base de Qwen) publicado por el usuario rishabh0631, en el que se ha aplicado un ajuste fino y una cuantizacion a FP8 dinamico mediante el formato `compressed-tensors`. El modelo se presenta como una variante orientada a generacion de texto conversacional, extraccion de JSON y salidas estructuradas, con una receta de despliegue probada para vLLM sobre GPU RTX PRO 6000 Blackwell (SM120).

El checkpoint conserva el pipeline `image-text-to-text` del modelo base (la arquitectura `qwen3_5` incluye un codificador visual, aunque el autor indica que este se mantiene en BF16 y recomienda servir el modelo con `--language-model-only`). Cuenta con 4.539.265.536 parametros en los metadatos del Hub y un repositorio de 5,5 GB. Su interes practico reside en que empaqueta el modo no-thinking como comportamiento por defecto mediante la plantilla de chat y configura dos tokens de fin de secuencia (`<|im_end|>` y `<|endoftext|>`), lo que simplifica la integracion en pipelines de extraccion estructurada.

La relevancia de esta ficha es acotada: se trata de un checkpoint comunitario con 53 descargas y 0 likes, sin benchmarks publicados y con informacion tecnica limitada a la model card. Debe evaluarse como una variante de cuantizacion experimental, no como un modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `qwen3_5` con codificador visual (pipeline `image-text-to-text`); detalles internos completos no disponibles |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun la receta de servicio: `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 dinamico (`compressed-tensors`, `FP8_DYNAMIC`, W8A8 per-channel en pesos con activaciones dinamicas per-token); `lm_head`, codificador visual y `in_proj_a`/`in_proj_b` de GDN en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato `compressed-tensors`), tamano del repo 5,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B`, una arquitectura `qwen3_5` de tipo transformer con modulo de vision (etiquetado como `image-text-to-text`). La model card menciona componentes denominados GDN (`in_proj_a`, `in_proj_b`), lo que sugiere la presencia de capas de tipo gated delta network o mecanismo lineal hibrido, aunque no se detalla la composicion exacta de capas ni el numero de cabezas de atencion.

El autor declara un ajuste fino sobre el modelo base y una cuantizacion posterior a `FP8_DYNAMIC` con `compressed-tensors`, manteniendo en BF16 las partes mas sensibles a precision (`lm_head`, codificador visual y las proyecciones `in_proj_a`/`in_proj_b` de GDN). No se especifica el dataset de ajuste fino, el numero de tokens de entrenamiento, ni si hubo RLHF, DPO o cualquier otra etapa de alineacion. La plantilla de chat (`chat_template.jinja`) y `tokenizer_config.json` fijan el modo no-thinking como predeterminado mediante etiquetas think vacias, y `generation_config.json` define dos tokens EOS: `<|im_end|>` (248046) y `<|endoftext|>` (248044).

## Capacidades

- Generacion de texto conversacional en modo no-thinking por defecto (etiquetas think vacias incrustadas en la plantilla).
- Salidas estructuradas y extraccion de JSON, con soporte declarado para el backend `xgrammar` en vLLM (`--structured-outputs-backend xgrammar`).
- Soporte de `tool calling` y function calling: no disponible de forma explicita en la informacion proporcionada, aunque el modo de salidas estructuradas es compatible con flujos de llamada a herramientas.
- Capacidades multimodales: el pipeline del modelo base es `image-text-to-text`, pero la receta recomendada emplea `--language-model-only`, por lo que el uso multimodal no esta validado en este checkpoint.
- Razonamiento multi-paso y modo thinking: el checkpoint esta configurado para no-thinking; no hay datos sobre el comportamiento en modo thinking.
- Multilingue: no disponible.

## Casos de uso

- Extraccion de JSON a partir de texto libre: el modelo esta cuantizado y configurado para salidas estructuradas con `xgrammar`, lo que permite integrarlo en pipelines de parseo de documentos y formularios donde se necesita un esquema JSON estricto sin post-procesado fragil.
- Atencion al cliente automatizada: con 32.768 tokens de contexto y modo no-thinking por defecto, puede gestionar conversaciones multi-turno con historial largo y respuestas de baja latencia.
- Clasificacion y etiquetado de contenido en lote: su tamano de 4,5 B en FP8 (5,16 GB segun la model card) permite servir muchas peticiones concurrentes con `--enable-prefix-caching` y `--enable-chunked-prefill` activados.
- Generacion asistida de codigo en pipelines de CI/CD: el soporte de salidas estructuradas y la compatibilidad con vLLM facilitan su uso como componente de agentes que devuelven llamadas a funciones o parches en formato JSON.
- Servicio de inferencia de baja latencia con decodificacion especulativa: la receta incluye `--speculative-config` con metodo `ngram` (5 tokens especulativos, `prompt_lookup_max` 4), adecuado para tareas con alta repeticion de contexto como resumen o reescritura.
- Prototipado en GPU Blackwell (SM120): la receta esta afinada para RTX PRO 6000 Blackwell con KV cache en FP8 y `--gpu-memory-utilization 0.90`, lo que lo hace util como banco de pruebas de despliegue FP8 en esa generacion de hardware.
- Evaluacion comparativa de cuantizaciones: al ser un checkpoint FP8 derivado de Qwen3.5-4B, sirve para medir la perdida de calidad frente al modelo base en tareas de extraccion estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 5,16 GB en FP8 segun la model card; con KV cache en FP8 y 32.768 tokens de contexto, el consumo total depende del numero de secuencias concurrentes y de `--max-num-batched-tokens 16384`.
- GPU recomendadas: la receta del autor esta pensada para RTX PRO 6000 Blackwell (SM120). Por tamano, cabria en GPUs con 16 GB o mas de VRAM (RTX 4090, RTX 5090, L40S, A100, H100), aunque no hay validacion publicada en esas tarjetas.
- Cabe en GPU de consumo: si, en principio en RTX 4090 (24 GB) y RTX 5090 (32 GB) con cuantizacion FP8 y contexto reducido; no confirmado por el autor.
- Opciones de despliegue: vLLM (receta oficial del autor con `--trust-remote-code`, `--enable-prefix-caching`, `--enable-chunked-prefill`, `--kv-cache-dtype fp8` y decodificacion especulativa ngram). Otros motores como llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rishabh0631/qwen3.5-4b-submission-4 | 4,54 B | 32.768 tokens (segun receta) | FP8 dinamico (`compressed-tensors`) | Apache 2.0 | Hugging Face, 53 descargas |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | No disponible en la informacion | BF16 original | Apache 2.0 (segun el checkpoint derivado) | Hugging Face, modelo de referencia |
| Alternativas de ~4 B de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion solida disponible es frente a su propio modelo base, Qwen/Qwen3.5-4B: el checkpoint derivado anade cuantizacion FP8, plantilla de chat con modo no-thinking por defecto, doble token EOS y una receta de servicio vLLM. No hay datos de rendimiento que permitan afirmar si la cuantizacion degrada la calidad.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas de extraccion JSON.
- Checkpoint comunitario con 53 descargas y 0 likes: no ha pasado por una validacion amplia de la comunidad.
- El ajuste fino no esta documentado: se desconoce el dataset, el regimen de entrenamiento y si el ajuste pudo introducir sesgos o degradar capacidades del modelo base.
- Idiomas soportados no disponibles: no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- El modo thinking esta desactivado por defecto mediante etiquetas think vacias; forzar razonamiento explicito requiere modificar la plantilla de chat y no esta validado.
- El codificador visual se mantiene en BF16, pero la receta recomendada usa `--language-model-only`; el uso multimodal no esta verificado.
- La receta de despliegue requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio y anade superficie de riesgo en produccion.
- La decodificacion especulativa ngram y la KV cache en FP8 pueden afectar a la fidelidad de las salidas en tareas de extraccion estricta; conviene validar con el esquema JSON objetivo.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/rishabh0631/qwen3.5-4b-submission-4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
