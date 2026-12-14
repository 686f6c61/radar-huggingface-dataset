# Xylolabs/Qwen3-8B-NVFP4

## Resumen

Qwen3-8B-NVFP4 es una versión cuantizada en formato NVFP4 (FP4 con escalas de punto flotante de 8 bits) del modelo Qwen3-8B de Alibaba Qwen, publicada por Xylolabs. El checkpoint emplea pesos generados con ModelOpt y calibración OBS/GPTQ en grupos de 16 pesos, con el objetivo de reducir el espacio en disco y el ancho de banda de memoria necesarios para servir un modelo de 8.000 millones de parámetros en GPUs NVIDIA, especialmente las de arquitectura Blackwell, que disponen de aceleración nativa W4A4.

La relevancia de esta ficha radica en que se trata de una cuantización agresiva (4 bits) sobre un modelo denso de propósito general con capacidades de razonamiento, código y multilingüismo. El autor reporta métricas de fidelidad frente al modelo BF16 original (KL y acuerdo top-1 sobre WikiText-2, un conjunto de chat y texto reservado), así como una comparación con una cuantización GGUF Q4_K_M de llama.cpp. El repositorio ocupa 6,4 GB y la licencia heredada del modelo base es Apache 2.0.

No obstante, el autor advierte que la aceleración nativa W4A4 requiere hardware Blackwell; en Hopper el checkpoint se ejecutó con un kernel de solo pesos (weight-only FP4 GEMM) y activaciones BF16. Además, el autor indica que la generación de texto coherente se validó únicamente con dos prompts greedy, con divergencia temprana respecto a BF16 en uno de ellos, lo que conviene tener en cuenta antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Qwen3-8B); pesos cuantizados NVFP4 con escalas FP8 por grupo de 16 pesos |
| Parametros totales | 8.000 millones (según modelo base Qwen3-8B; el recuento del checkpoint no está verificado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de servicio usa `--max-model-len 1024`) |
| Tipos de cuantizacion | NVFP4 W4A16 (solo pesos) y NVFP4 W4A4 (pesos y activaciones simuladas); formato ModelOpt FP4 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | Apache 2.0 (heredada de la revisión fijada del modelo base) |
| Formato de pesos | safetensors (librería transformers; compatible con vLLM vía `modelopt_fp4`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint Qwen/Qwen3-8B en la revisión `b968826d9c46`, un transformer denso de 8.000 millones de parámetros. La cuantización se realizó con ModelOpt empleando OBS/GPTQ en grupos de 16 pesos, y las proyecciones fusionadas por vLLM comparten sus escalas globales FP4. El resultado son pesos de 4 bits con escalas de punto flotante, empaquetados en safetensors de 6,397 GB.

No se dispone de información sobre el proceso de entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) más allá de lo que figure en la model card upstream de Qwen3-8B, que no se incluye en la información proporcionada. La innovación técnica de esta publicación es exclusivamente la cuantización: el autor reporta que vLLM 0.34.0 ejecutó el checkpoint en NVIDIA Hopper con `HummingNvFp4LinearKernel` para GEMM FP4 de solo pesos con activaciones BF16, y que la aceleración nativa W4A4 requiere NVIDIA Blackwell.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada de Qwen3-8B.
- Razonamiento y matemáticas: capacidades propias del modelo base; no se documentan métricas específicas en esta publicación.
- Generación de código: capacidades propias del modelo base; no se documentan métricas específicas.
- Tool calling / function calling: no disponible en la información proporcionada para esta cuantización (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada para esta cuantización.
- Visión y audio: no disponible (el pipeline declarado es text-generation).

## Casos de uso

- Servicio de chat en GPUs Blackwell con W4A4: el checkpoint está pensado para explotar la aceleración nativa FP4 de Blackwell, reduciendo el ancho de banda de memoria frente a BF16 en despliegues de conversación multi-turno.
- Despliegue en vLLM con cuantización ModelOpt: se sirve con `vllm serve Xylolabs/Qwen3-8B-NVFP4 --quantization modelopt_fp4`, integrándose en infraestructuras existentes de serving OpenAI-compatible.
- Reducción de huella en disco y memoria: con 6,397 GB de pesos, permite alojar un modelo de 8.000 millones de parámetros en GPUs con VRAM limitada, liberando memoria para caché KV y contexto.
- Evaluación comparativa de cuantizaciones: útil para equipos que comparan NVFP4 frente a GGUF Q4_K_M u otras alternativas antes de fijar una estrategia de despliegue.
- Prototipado e investigación: al ser una cuantización de un modelo Apache 2.0, sirve para experimentar con precisión FP4 en pipelines de transformers sin restricciones de licencia.
- Inferencia en Hopper con kernel weight-only: el autor validó el checkpoint en Hopper con activaciones BF16, lo que permite usarlo en clústeres H100 sin esperar a Blackwell, a costa de no aprovechar la aceleración W4A4.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (KL y acuerdo top-1 frente a BF16; la media pondera WikiText-2, chat y texto reservado por igual):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Media KL | Respuestas greedy |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4-W4A16 | 6,397 GB | 0,028690 | 93,18% | 0,029141 | 94,80% | 0,033022 | 93,20% | 0,030284 | 31/33 + 7/7 |
| Xylolabs NVFP4-W4A4 | 6,397 GB | 0,079699 | 88,52% | 0,081698 | 91,04% | 0,088966 | 88,53% | 0,083454 | 30/33 + 7/7 |

El autor indica además que W4A16 obtuvo 38/40 con KL media de 0,030284, frente a llama.cpp Q4_K_M con 38/40 y KL media de 0,043833. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 6,397 GB; a ello hay que sumar caché KV y overhead del runtime. Con contexto de 1024 tokens el consumo adicional es reducido, pero no se documenta una cifra total.
- GPU recomendadas: NVIDIA Blackwell para aceleración nativa W4A4; NVIDIA Hopper (H100) validado con kernel weight-only FP4 y activaciones BF16.
- GPU de consumo: no disponible en la información proporcionada; el soporte depende de que el hardware y el kernel de vLLM admitan FP4.
- Opciones de despliegue: vLLM 0.34.0 o superior con `--quantization modelopt_fp4`; transformers como librería declarada. No se documenta soporte en llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles; el autor solo reporta que el modelo generó texto coherente en dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir de BF16 respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-NVFP4 | 8.000 M (base) | no disponible | NVFP4 W4A16 / W4A4 | Apache 2.0 | 6,397 GB; KL media 0,030284 (W4A16) |
| llama.cpp Q4_K_M (referencia del autor) | 8.000 M (base) | no disponible | GGUF Q4_K_M | Apache 2.0 (base) | KL media 0,043833; 38/40 respuestas greedy |
| Qwen/Qwen3-8B (BF16) | 8.000 M | no disponible en la información | BF16 | Apache 2.0 | Referencia de fidelidad; mayor huella de memoria |

No se dispone de comparación con otras cuantizaciones NVFP4 de terceros en la información proporcionada.

## Limitaciones y advertencias

- La aceleración nativa W4A4 requiere NVIDIA Blackwell; en Hopper el checkpoint funciona en modo weight-only, por lo que no se aprovecha todo el potencial del formato.
- La validación de coherencia es muy limitada: dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir de BF16 en cada caso.
- La cuantización W4A4 presenta una degradación notable frente a W4A16 (KL media 0,083454 frente a 0,030284; top-1 88,52% frente a 93,18% en WikiText-2).
- El recuento de parámetros del checkpoint no está verificado; no debe inferirse el tamaño del modelo a partir de los pesos.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas específicas de esta cuantización; deben evaluarse sobre el modelo base.
- Licencia Apache 2.0 heredada de la revisión fijada del modelo base; conviene revisar los avisos incluidos que acreditan al modelo upstream y a Xylolabs.
- El ejemplo de servicio usa `--max-model-len 1024`; no se documenta la longitud de contexto efectiva soportada por el checkpoint cuantizado.
- El repositorio tiene 71 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Model card upstream: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
