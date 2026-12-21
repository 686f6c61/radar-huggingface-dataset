# Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4

## Resumen

Mistral-7B-Instruct-v0.3-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de punto flotante de NVIDIA) del modelo Mistral-7B-Instruct-v0.3, publicada por Xylolabs. Se trata de un checkpoint de generacion de texto orientado a conversacion, obtenido mediante ModelOpt con el esquema W4A16_NVFP4: los pesos se almacenan en 4 bits y la activacion y el computo se realizan en 16 bits, mientras que `embed_tokens`, `lm_head` y las capas de normalizacion se mantienen en BF16. El resultado ocupa 4.463 GB en un unico shard, frente a los aproximadamente 14,5 GB de la version BF16 original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 7 mil millones de parametros de la familia Mistral con una huella de memoria muy reducida y una perdida de fidelidad medida y acotada: la divergencia KL respecto a BF16 se situa en 0.014268 en WikiText-2, 0.017040 en datos de chat y 0.012507 en texto reservado, con una tasa de coincidencia top-1 superior al 94% en los tres conjuntos. El modelo hereda la licencia Apache 2.0 y la arquitectura del modelo base de Mistral AI.

La informacion disponible no incluye la model card completa del modelo original, por lo que los datos de entrenamiento y contexto se refieren al modelo base Mistral-7B-Instruct-v0.3 y se indican como derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.3) |
| Parametros totales | Aproximadamente 7,2 mil millones (modelo base); el recuento del repo no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Mistral-7B-Instruct-v0.3) |
| Tipos de cuantizacion | NVFP4 (W4A16_NVFP4 via ModelOpt); pesos en 4 bits, activaciones en 16 bits, `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible en la informacion proporcionada (el modelo base soporta principalmente ingles y frances, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 4.463 GB) |
| Tamano del repositorio | 4.5 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | mistralai/Mistral-7B-Instruct-v0.3 (revision `c170c708c4`) |
| Descargas | 206 |
| Likes | 0 |
| Fecha de creacion | 2026-12-13 |
| Fecha de actualizacion | 2026-12-20 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, un transformer decoder-only de aproximadamente 7,2 mil millones de parametros con atencion por ventana deslizante (sliding window attention) y contexto de 32.768 tokens. La cuantizacion se ha realizado con NVIDIA ModelOpt en el esquema W4A16_NVFP4: los pesos de las capas lineales se representan en NVFP4 (4 bits en punto flotante con escalas compartidas por bloque), mientras que las activaciones y el computo se mantienen en 16 bits. Las capas mas sensibles a la cuantizacion (`embed_tokens`, `lm_head` y las layer norms) se conservan en BF16 para preservar la fidelidad de la salida.

No se dispone de informacion sobre el proceso de cuantizacion en detalle (calibracion, dataset utilizado, numero de muestras), ni sobre el entrenamiento original del modelo base, que no se documenta en la informacion proporcionada. La evaluacion de precision publicada por el autor se realizo en una NVIDIA H200 con PyTorch y `transformers 5.27.0`, comparando frente a BF16 en WikiText-2, datos de chat y texto reservado, con metricas de divergencia KL y coincidencia top-1.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Mistral-7B-Instruct-v0.3.
- Razonamiento y respuesta a instrucciones en formato chat (el modelo base usa la plantilla de chat de Mistral con tokens especiales `[INST]` y `[/INST]`).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada para esta version cuantizada (el modelo base v0.3 incorpora soporte de function calling, pero no se confirma en la model card de esta ficha).
- Capacidades multilingues: no disponibles en la informacion proporcionada; el modelo base esta orientado principalmente a ingles y frances.
- Capacidades de vision o audio: no disponibles (modelo exclusivamente de texto).
- Modo de razonamiento extendido (thinking mode): no disponible.

## Casos de uso

- Despliegue en GPU de consumo: la cuantizacion NVFP4 reduce el peso a 4.463 GB, lo que permite cargar el modelo en GPUs consumer con 8 GB o mas de VRAM (por ejemplo, RTX 4070, RTX 3070) siempre que el runtime soporte NVFP4. Es adecuado para prototipos y entornos de desarrollo con recursos limitados.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un contexto de hasta 32.768 tokens (heredado del base), suficiente para incluir historial de cliente, politicas y documentacion de producto en el prompt. La perdida de calidad medida respecto a BF16 es baja (KL de 0.017040 en datos de chat), lo que lo hace viable para respuestas conversacionales.
- Generacion de codigo asistida en local: al ser un modelo de 7B con licencia Apache 2.0, puede integrarse en editores o pipelines de desarrollo sin restricciones de uso comercial, con una huella de memoria que permite ejecutarlo junto a otras herramientas en una sola GPU.
- Clasificacion y extraccion de informacion en lotes: el tamano reducido permite procesar grandes volumenes de texto en una sola GPU con mayor throughput que la version BF16, manteniendo una coincidencia top-1 del 94,46% en texto reservado.
- Servicio de inferencia con vLLM: el autor enlaza una guia de ejecucion en Model Zoo y el repositorio vllm-project/vllm, lo que indica compatibilidad con despliegues de alto rendimiento mediante vLLM (sujeto a soporte de NVFP4 en la version de vLLM utilizada).
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint incluye metricas de KL y top-1 frente a BF16, lo que lo convierte en una referencia util para investigadores que comparan esquemas de cuantizacion (NVFP4, GPTQ, AWQ, etc.) sobre un mismo modelo base.
- Fine-tuning ligero o adaptacion con LoRA: al mantener `embed_tokens`, `lm_head` y layer norms en BF16 y estar en formato safetensors compatible con transformers, es posible aplicar adaptadores sobre el modelo cuantizado, aunque el soporte de entrenamiento con NVFP4 depende del runtime.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a BF16, medidas en NVIDIA H200 con PyTorch y `transformers 5.27.0` (W4A16):

| Metrica | WikiText-2 | Chat | Texto reservado |
|---|---:|---:|---:|
| Divergencia KL | 0.014268 | 0.017040 | 0.012507 |
| Coincidencia top-1 | 94.74% | 94.67% | 94.46% |
| Answer check | 25/33 (BF16: 24/33) | — | — |

| Checkpoint | Tamano |
|---|---:|
| Xylolabs NVFP4 | 4.463 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las metricas anteriores miden la fidelidad respecto al modelo BF16, no el rendimiento absoluto de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB solo para los pesos (4.463 GB). Con overhead de runtime, KV cache y activaciones, se estima un consumo total de entre 6 y 8 GB para contextos moderados; el KV cache crece con la longitud de contexto (hasta 32.768 tokens).
- GPU recomendadas: NVIDIA H200 (utilizada por el autor para las mediciones), H100, A100. Para NVFP4 se requiere soporte de hardware de cuantizacion de 4 bits en punto flotante; las GPUs Blackwell (B100/B200) y Hopper con kernels compatibles son las candidatas naturales, aunque el soporte concreto depende del runtime.
- GPU de consumo: el tamano de pesos (4,5 GB) cabe en GPUs consumer con 8 GB o mas de VRAM, pero la ejecucion en NVFP4 requiere que el runtime y la GPU soporten dicho formato; en GPUs sin soporte nativo de NVFP4 sera necesario de-cuantizar o usar kernels de emulacion, con la penalizacion de rendimiento correspondiente.
- Opciones de despliegue: transformers (libreria declarada), vLLM (el autor enlaza el repositorio vllm-project/vllm y una guia de Model Zoo), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). No se documenta soporte en llama.cpp, Ollama ni TGI en la informacion proporcionada, aunque el tag de TGI sugiere compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor no publica cifras de latencia ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Tamano en disco |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4 | ~7,2B | 32.768 | NVFP4 (W4A16) | Apache 2.0 | 4.463 GB |
| mistralai/Mistral-7B-Instruct-v0.3 (BF16) | ~7,2B | 32.768 | BF16 | Apache 2.0 | ~14,5 GB (estimado) |
| Mistral-7B-Instruct-v0.3 en GPTQ/AWQ (4 bits) | ~7,2B | 32.768 | GPTQ/AWQ 4 bits | Apache 2.0 | ~4,1-4,5 GB (estimado) |

La comparativa se limita al mismo modelo base en distintos formatos, ya que la informacion proporcionada no incluye datos de rendimiento de modelos alternativos. No se dispone de resultados de benchmarks absolutos que permitan comparar frente a otros modelos de 7B (Llama 3.1 8B, Qwen2.5 7B, etc.) en esta ficha. La ventaja diferencial de esta version es el formato NVFP4 con fidelidad medida frente a BF16 (KL inferior a 0.018 en los tres conjuntos evaluados), orientado a hardware NVIDIA con soporte de 4 bits en punto flotante.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar el modelo base, arrastra los sesgos de Mistral-7B-Instruct-v0.3, que no se detallan.
- Riesgo de alucinacion: presente, como en cualquier modelo de 7B; la cuantizacion anade una pequena divergencia respecto a BF16 (KL de hasta 0.017040 en chat), que puede manifestarse en respuestas ligeramente distintas.
- Limitaciones de contexto e idioma: el contexto maximo es de 32.768 tokens (heredado del base); los idiomas soportados no estan documentados en la informacion proporcionada, y el modelo base esta orientado principalmente a ingles y frances.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con atribucion y aviso de licencia; se deben consultar `LICENSE` y `NOTICE` del repositorio.
- Soporte de hardware: NVFP4 requiere kernels y hardware compatibles; en GPUs sin soporte nativo el rendimiento puede degradarse o requerir conversion a otro formato.
- Dependencia de la version de transformers: las mediciones se realizaron con `transformers 5.27.0`; versiones anteriores pueden no cargar correctamente el formato NVFP4.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM; el dato fiable es el tamano del repo (4.5 GB) y el peso del checkpoint (4.463 GB).
- No se documenta soporte de tool calling ni de function calling en esta version cuantizada, aunque el modelo base v0.3 lo incorpora; conviene verificarlo antes de usarlo en pipelines de agentes.
- El modelo tiene muy poca traccion en Hugging Face (206 descargas, 0 likes) y fue publicado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-NVFP4/blob/main/NOTICE
