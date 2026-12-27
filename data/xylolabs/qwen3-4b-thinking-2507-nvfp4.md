# Xylolabs/Qwen3-4B-Thinking-2507-NVFP4

## Resumen

Qwen3-4B-Thinking-2507-NVFP4 es una cuantizacion del modelo Qwen/Qwen3-4B-Thinking-2507 realizada por Xylolabs. Se trata de una version de 4 mil millones de parametros del modelo Qwen3 en su variante de razonamiento ("Thinking"), convertida a precision NVFP4 (formato de punto flotante de 4 bits de NVIDIA) mediante ModelOpt con el esquema W4A16. El repositorio ocupa 2,822 GB en un unico shard de safetensors, con los pesos de embeddings y lm_head atados (shared weights) y las normalizaciones de capa mantenidas en BF16.

El modelo base Qwen3-4B-Thinking-2507 es un transformer de 4B parametros orientado a generacion de texto conversacional con modo de razonamiento. La cuantizacion NVFP4 permite ejecutarlo en una sola GPU NVIDIA con soporte FP4, como H200 o DGX Spark, reduciendo el peso de 2,822 GB manteniendo una fidelidad muy alta respecto a BF16: un KL medio de 0,02973 y un 93,11% de acuerdo top-1 sobre ventanas de 512 tokens, con perplexidades en WikiText-2 de 17,9 frente a 17,2 en BF16.

Es relevante ahora porque el despliegue de modelos con capacidad de razonamiento en hardware NVIDIA de ultima generacion se beneficia de formatos de cuantizacion nativos (NVFP4) que mantienen precision suficiente para tareas de thinking complejas, reduciendo requisitos de VRAM y latencia de inferencia a traves de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), variante Thinking con etiquetas think |
| Parametros totales | 4B (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (configuracion recomendada en vLLM) |
| Tipos de cuantizacion | NVFP4 (ModelOpt W4A16_NVFP4); pesos en 4-bit, activaciones en 16-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 2,822 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parametros basado en Qwen3-4B-Thinking-2507, una variante del modelo Qwen3 orientada a razonamiento explicito mediante etiquetas think. Los pesos `embed_tokens` y `lm_head` estan atados entre si, y las normalizaciones de capa se conservan en BF16 para preservar la precision numerica. La cuantizacion NVFP4 se aplica a los pesos de las capas lineales mediante ModelOpt con el esquema W4A16, donde los pesos usan formato de punto flotante de 4 bits (NVFP4) y las activaciones permanecen en 16 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, ya que la model card remite a la ficha de Qwen/Qwen3-4B-Thinking-2507. La cuantizacion fue calibrada y verificada por Xylolabs; el changelog de la model card indica que el 22 de diciembre de 2026 se reemplazo `model.safetensors` para unificar la escala de las capas que vLLM fusiona, por lo que descargas anteriores deben actualizarse.

## Capacidades

- Generacion de texto conversacional multidimensional
- Razonamiento explicito mediante modo thinking (etiquetas think)
- Razonamiento matematico y de codigo (heredado del modelo base Qwen3-4B-Thinking)
- Soporte de tool calling y function calling (capacidad del modelo base Qwen3)
- Generacion de respuestas multi-turno con contexto de hasta 32768 tokens
- Compatible con text-generation-inference y endpoints compatibles
- Capacidades multilingues: no disponible en la informacion proporcionada (dependen del modelo base)
- Vision y audio: no soportado segun la informacion disponible

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 32768 tokens de contexto, suficiente para historiales largos de tickets y documentacion de soporte.
- Generacion de codigo asistida: el modelo base Qwen3-4B-Thinking-2507 soporta generacion de codigo; la cuantizacion NVFP4 permite ejecutarlo en una GPU de gama alta con menor huella de VRAM para pipelines de autocompletado o revision de codigo.
- Razonamiento matematico paso a paso: el modo thinking del modelo lo hace adecuado para resolver problemas aritmeticos y algebraicos mostrando el proceso intermedio, integrable en herramientas educativas o de analisis.
- Agentes automatizados con tool calling: en tareas de varios pasos (consulta de APIs, extraccion de datos), el modelo puede planificar y llamar funciones gracias a la herencia de capacidades del modelo base Qwen3.
- Procesamiento documental de contexto medio: resumen y extraccion de informacion sobre documentos de hasta 32K tokens con una sola GPU, como informes, articulos o transcripciones.
- Inferencia en produccion con vLLM: la cuantizacion NVFP4 esta optimizada para `vllm serve --quantization modelopt_fp4` en GPUs NVIDIA con soporte FP4 (H200, DGX Spark), reduciendo el coste por token frente a BF16.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion respecto a BF16 (no benchmarks de tareas estandar como MMLU o HumanEval).

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamaño | 2,82 GB |
| WikiText-2 KL | 0,02723 |
| Chat KL | 0,03513 |
| Held-out KL | 0,02683 |
| Mean KL | 0,02973 |
| Top-1 agreement | 93,11% |
| Answers | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplexity WikiText-2 | Perplexity Held-out |
|---|---|---|---|
| NVFP4, NVIDIA H200 | solo pesos | 17,9 | 15,1 |
| BF16, NVIDIA H200 | - | 17,2 | 14,8 |
| NVFP4, NVIDIA DGX Spark | solo pesos | 17,9 | 15,1 |
| BF16, NVIDIA DGX Spark | - | 17,2 | 14,8 |

Esta tabla se refiere a la cuantizacion del contexto sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9-3 GB solo de pesos en NVFP4 (el repositorio ocupa 2,82 GB); hay que añadir overhead de KV cache para el contexto, que crece con la longitud configurada (hasta 32768 tokens).
- GPU recomendadas: NVIDIA H200 (probado y documentado en la model card) y NVIDIA DGX Spark (probado y documentado). Solo GPUs con soporte hardware NVFP4.
- ¿Cabe en GPU consumer? No consta en la informacion disponible; NVFP4 requiere arquitecturas NVIDIA compatibles, no se han probado GPUs consumer en la documentacion.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` y `--max-model-len 32768`; text-generation-inference y endpoints compatibles segun los tags. No hay soporte documentado para llama.cpp, Ollama o formatos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Thinking-2507-NVFP4 | 4B | 32768 tokens | NVFP4 (W4A16) | Apache 2.0 | 2,82 GB, solo GPUs con NVFP4 |
| Qwen/Qwen3-4B-Thinking-2507 (BF16) | 4B | hasta 32768 tokens | BF16 | Apache 2.0 | Modelo base sin cuantizar; mayor huella de VRAM |
| Otros quants del mismo modelo base | 4B | segun despliegue | no disponible | Apache 2.0 | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce una perdida de fidelidad frente a BF16: KL medio de 0,02973 y 93,11% de acuerdo top-1; no es equivalente exacto al modelo original.
- Requiere GPUs NVIDIA con soporte hardware NVFP4; no es desplegable en GPUs consumer no compatibles ni en formatos GGUF/llama.cpp segun la documentacion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni resultados en benchmarks de tareas (MMLU, HumanEval, GSM8K), ya que la model card remite a la ficha de Qwen.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, con las obligaciones de atribucion de la licencia (ver LICENSE y NOTICE del repositorio).
- El changelog indica que los pesos fueron reemplazados el 22 de diciembre de 2026 para unificar escalas; descargas anteriores deben repetirse.
- El modelo base es una variante "Thinking" con etiquetas think que generan razonamiento explicito, lo que puede aumentar el numero de tokens generados y la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-4b-thinking-2507-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-4B-Thinking-2507-NVFP4/blob/main/accuracy-by-size.csv
