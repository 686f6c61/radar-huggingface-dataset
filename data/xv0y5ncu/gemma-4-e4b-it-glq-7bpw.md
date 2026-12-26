# xv0y5ncu/Gemma-4-E4B-it-GLQ-7bpw

## Resumen

Gemma-4-E4B-it-GLQ-7bpw es una versión cuantizada del modelo Google Gemma-4-E4B-it, publicada en Hugging Face por el usuario xv0y5ncu mediante la técnica GLQ (Golay-Leech Quantization) del proyecto cnygaard/glq. Se trata de una cuantización uniforme a una media de 7,0 bits por peso que reduce el tamaño del checkpoint a 7,98 GB, 1,87 veces menos que los pesos originales en bf16, sin cambiar el peso total de parámetros del modelo base (4.281.666.122 parámetros en los metadatos del Hub).

El interés principal de esta ficha reside en que demuestra que una cuantización de 7 bpw basada en retículos E8, transformada de Hadamard aleatorizada (RHT) y retroalimentación LDLQ mantiene la calidad del modelo original: en gsm8k con `limit=50` en modo chat y thinking con coincidencia estricta, el resultado es del 90 %, frente al 86 % del bf16 del modelo base. El modelo se orienta a generación de texto conversacional en inglés, admite modo thinking para razonamiento matemático y de múltiples pasos, y se distribuye como derivado del modelo Gemma 4 de Google bajo licencia Apache 2.0 según el autor.

Es relevante ahora porque encaja en la discusión sobre cuantizaciones por encima de 4 bits que sacrifican poco rendimiento a cambio de importante ahorro de memoria, y porque el repositorio documenta limitaciones específicas de integración con transformadores y vLLM que afectan a cualquier variante de Gemma 4, cuantizada o no.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (no se detalla interioridad en la model card) |
| Parametros totales | 4.281.666.122 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GLQ a 7,0 bpw uniforme (codebook de retículo E8, RHT, LDLQ, cuantización residual en capas ≥3 bpw, asignación mixta opcional por sensibilidad basada en traza de Hessian) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 / gemma (license_name: gemma, license_link: https://ai.google.dev/gemma/terms) |
| Formato de pesos | safetensors |

Tamaño del checkpoint: 7,98 GB, 1,87× inferior al bf16. Requiere el paquete `glq` (con extra `vllm`) y `transformers>=5.13.1,<5.15`. Kernel CUDA propio que se compila JIT en el primer uso (~30 s), con `torch>=2.0`, `transformers>=5.0` y CUDA 12.x.

## Arquitectura y entrenamiento

No se publica en la model card información sobre la arquitectura interna del modelo base (tipo de atención, número de capas, dimensión, mecanismo de mezcla de expertos, etc.), ni sobre los datos de entrenamiento, número de tokens, composición del dataset o si hubo RLHF o DPO. La información disponible se limita al origen: es una cuantización del checkpoint `google/gemma-4-E4B-it` en bf16, sin ajuste fino posterior.

La innovación técnica destacable está en el método de cuantización GLQ, aplicado sobre los pesos bf16 originales: codebook de capa de retículo E8 con 65.536 entradas en bloques de 8 dimensiones; transformada de Hadamard aleatorizada (RHT) para la rotación de entrada y salida; retroalimentación LDLQ (descomposición LDL por bloques) durante la codificación; cuantización residual en N etapas para capas por debajo de 3 bpw; y asignación de precisión mixta mediante un proxy de sensibilidad derivado de la traza del Hessian cuando corresponde. En esta variante concreta la asignación es uniforme a 7,0 bpw. El código está en https://github.com/cnygaard/glq, también bajo Apache 2.0.

## Capacidades

- Generación de texto conversacional en inglés, con plantilla de chat.
- Modo thinking activable con `enable_thinking=True` en la plantilla de chat; el autor recomienda `max_new_tokens=2048` para esta variante de 7 bpw.
- Razonamiento matemático y de múltiples pasos, evaluado con gsm8k en modo chat y thinking.
- Razonamiento aritmético elemental en los ejemplos de la model card (por ejemplo, multiplicaciones de dos cifras).
- No se documentan capacidades de visión, audio, tool calling, function calling, uso agéntico ni multimodalidad en la información disponible.
- Multilingüismo limitado al inglés según el campo `language`.

## Casos de uso

- Evaluación comparativa de cuantizaciones en investigación: usar este checkpoint como punto de referencia de 7 bpw frente al bf16 original y a variantes de 4-6 bpw, midiendo la degradación en gsm8k y otras tareas con la misma configuración de generación.
- Despliegue de un asistente conversacional en inglés con presupuesto de VRAM ajustado: el checkpoint de 7,98 GB permite servir un modelo de 4,3 B parámetros en GPUs de 16-24 GB con margen para caché KV, sin bajar de la calidad de 4 bits.
- Razonamiento matemático verificado en producción o en pipelines de evaluación: activando `enable_thinking=True` con 2048 tokens de presupuesto se obtiene un 90 % de coincidencia estricta en gsm8k (`limit=50`), suficiente para tareas de resolución de problemas escolares y de aritmética aplicada.
- Integración en vLLM para servicios de inferencia concurrentes: el autor verifica la carga con `glq[vllm]` y vLLM 0.27.1 bajo `transformers` 5.14.1, lo que permite servir la variante con el mismo stack que otras cuantizaciones.
- Reproducibilidad de experimentos de cuantización: el código en GitHub permite regenerar el checkpoint a partir de los pesos bf16 de Google, útil para auditorías de método o para comparar configuraciones de codebook y precisión mixta.
- Generación de texto por lotes en entornos con datos en inglés: al estar etiquetado únicamente como `en`, encaja en tareas de resumen, reescritura o clasificación de texto en inglés donde no se requiere contexto multilingüe.

## Benchmarks y rendimiento

| Benchmark | Variante | Resultado |
|---|---|---|
| gsm8k, limit=50, chat+thinking, strict-match | GLQ 7,0 bpw (este modelo) | 90 % |
| gsm8k, limit=50, chat+thinking, strict-match | bf16 (google/gemma-4-E4B-it) | 86 % |

El autor indica que todas las variantes de GLQ convergen a la calidad del bf16 dentro del error estándar en gsm8k cuando se les concede presupuesto suficiente de tokens de thinking.

| Variante | `max_new_tokens` recomendado en thinking |
|---|---|
| 8 bpw, 7 bpw | 2048 |
| 5 bpw mix, 6 bpw, 4 bpw | 8192-16384 |

## Requisitos de hardware

- Tamaño de pesos: 7,98 GB (1,87× menor que bf16). La VRAM de inferencia debe sumar a ese tamaño la caché KV y los buffers de activación; no se publican cifras concretas de VRAM total.
- GPU recomendadas: no se indica ninguna GPU específica en la información disponible. Por el tamaño del checkpoint, encaja en GPUs de 16 GB o más, como una RTX 4090 (24 GB), y es holgado en A100 (40/80 GB) o H100.
- ¿Cabe en GPU de consumo? Sí, en tarjetas con al menos 16 GB de VRAM asumiendo el tamaño de pesos de 7,98 GB más caché KV; no se dan medidas exactas.
- Opciones de despliegue: `transformers` con el paquete `glq` (`pip install 'glq[vllm]'`), y vLLM 0.27.1 verificado con `transformers` 5.14.1. No se menciona soporte de llama.cpp, GGUF, Ollama ni TGI.
- Nota crítica de compatibilidad: hay que fijar `transformers` por debajo de 5.15. La versión 5.15.0 movió gemma-4 a una configuración por capa, según el autor, por lo que `config.head_dim` lanza una excepción y vLLM falla antes de cargar un peso; el problema afecta también al bf16 original de gemma-4.
- Primer uso: el kernel CUDA personalizado se compila JIT (~30 s).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | gsm8k (limit=50, strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xv0y5ncu/Gemma-4-E4B-it-GLQ-7bpw | 4.281.666.122 | GLQ 7,0 bpw uniforme | 7,98 GB | 90 % | Apache 2.0 / gemma | Hugging Face |
| google/gemma-4-E4B-it | 4.281.666.122 (metadatos del Hub del derivado) | bf16 | no disponible (1,87× mayor que el checkpoint de 7 bpw) | 86 % | gemma | Hugging Face |
| Variantes GLQ 8 bpw de la misma serie | no disponible | GLQ 8 bpw | no disponible | no disponible (el autor indica convergencia equivalente) | Apache 2.0 / gemma | Hugging Face (mismo autor) |
| Variantes GLQ 4/5/6 bpw de la misma serie | no disponible | GLQ 4-6 bpw | no disponible | no disponible (requieren 8192-16384 tokens de thinking) | Apache 2.0 / gemma | Hugging Face (mismo autor) |

Otras alternativas de distinto método de cuantización o de modelos de ~4 B en inglés no se documentan en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: el modelo está etiquetado únicamente como `en`; no hay evidencia de rendimiento en castellano u otros idiomas.
- Presupuesto de generación en thinking: con menos de 2048 tokens para esta variante, la generación puede truncarse a mitad del razonamiento y la respuesta final puede faltar. Las variantes de 4-6 bpw piden hasta 16384.
- Compatibilidad: `transformers` 5.15.0 rompe gemma-4 por el cambio a configuración por capa; hay que fijar `<5.15`. El problema no es específico de GLQ.
- Dependencia de código externo: requiere el paquete `glq` y un kernel CUDA que se compila en tiempo de ejecución, además de CUDA 12.x, `torch>=2.0` y `transformers>=5.0`.
- Evaluación del arnés `lm-evaluation-harness`: no expone `enable_thinking=True` en `apply_chat_template`; hay que parchear el tokenizador antes de evaluar, por lo que los resultados propios pueden no ser comparables si no se aplica el parche.
- Licencia: el campo `license` del Hub aparece como `gemma`, mientras que la metadata de la model card declara `apache-2.0` con `license_name: gemma` y enlace a los términos de Google. Conviene revisar la licencia de Gemma 4 antes de uso comercial, ya que el autor afirma que cuantizar no cambia la licencia.
- Datos no públicos: no hay información sobre contexto máximo, datos de entrenamiento, sesgos o tasas de alucinación del modelo base.
- Sin resultados de benchmarks fuera de gsm8k (`limit=50`) en la información disponible; la muestra es pequeña y no permite extrapolar el rendimiento general.
- No se documenta soporte de tool calling ni multimodalidad en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/Gemma-4-E4B-it-GLQ-7bpw
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Repositorio GLQ: https://github.com/cnygaard/glq
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Términos de Gemma: https://ai.google.dev/gemma/terms
