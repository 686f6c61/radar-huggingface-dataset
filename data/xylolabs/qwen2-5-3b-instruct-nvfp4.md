# Xylolabs/Qwen2.5-3B-Instruct-NVFP4

## Resumen

Qwen2.5-3B-Instruct-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo Qwen/Qwen2.5-3B-Instruct, publicada por Xylolabs. Se trata de un modelo conversacional de 3.000 millones de parametros orientado a generacion de texto e instrucciones, pensado para ejecutarse en GPUs con poca memoria dedicada mediante la cuantizacion de pesos en 4 bits con metadatos de escala compatibles con ModelOpt.

La relevancia de esta ficha reside en que comprime los pesos a 2,18 GB (un unico shard safetensors), lo que permite servirlo con vLLM usando `--quantization modelopt_fp4` y un contexto declarado de 32.768 tokens en un entorno de 8 GB de VRAM. Segun la model card, la perdida de fidelidad frente al modelo en BF16 es moderada: KL media de 0,05021 y 90,98 % de acuerdo top-1 sobre ventanas de 512 tokens.

La principal cautela es la licencia Qwen Research License, que restringe el uso a fines no comerciales, y el hecho de que la cuantizacion es especifica para el backend NVFP4 de vLLM, por lo que no es directamente portable a otros formatos como GGUF. Los idiomas soportados no se especifican en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (base); recuento sin verificar en la model card |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuracion de referencia con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A16) con ModelOpt; capas `embed_tokens`/`lm_head` atadas y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Research License (uso no comercial) |
| Formato de pesos | safetensors (1 shard, 2,18 GB) |
| Libreria / backend | transformers, text-generation-inference, vLLM con `--quantization modelopt_fp4` |
| Revision base | `aa8e72537993ba99e69dfaafa59ed015b17504d1` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento de Qwen/Qwen2.5-3B-Instruct: la arquitectura es la del transformer decoder-only de Qwen2.5, sin cambios estructurales, con los pesos cuantizados en NVFP4 mediante ModelOpt W4A16. Los `embed_tokens`/`lm_head` permanecen atados y las layer norms se mantienen en BF16 para preservar estabilidad numerica. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base, ya que el autor no ha publicado esa informacion.

La innovacion tecnica relevante es el esquema de cuantizacion: las capas que vLLM fusiona comparten una misma escala, lo que reduce el error de cuantizacion. La model card reporta la fidelidad frente a BF16 usando las escalas que vLLM aplica al servir el modelo. Ademas, el 2026-12-23 se reemplazo `model.safetensors`, por lo que las descargas anteriores a esa fecha estan desactualizadas.

## Capacidades

- Generacion de texto y conversacion multiturno en modo instruct.
- Sigue instrucciones complejas y mantiene contexto largo (hasta 32.768 tokens en la configuracion de referencia).
- Generacion de codigo y formula de respuestas tecnicas (heredado del modelo base Qwen2.5-3B-Instruct).
- Razonamiento de multiples pasos y mathematical problem-solving, en la medida de un modelo de 3B.
- Soporte de tool calling y function calling en su base Qwen2.5-Instruct (no certificado en la model card cuantizada).
- Capacidades multilingues: no especificadas en la informacion disponible.
- Modo thinking y vision/audio: no disponibles en esta variante (es un modelo solo de texto).

## Casos de uso

- Servicio de inferencia de bajo coste en GPUs de 8 GB: util para desplegar un asistente conversacional en una unica GPU consumer o en un nodo DGX Spark, con hasta 32K tokens de contexto.
- Prototipado de agentes ligeros: la ventana de 32K y las capacidades instruct permiten construir agentes de multiples pasos en entornos con recursos limitados.
- Generacion de codigo asistida en entornos locales: adecuado para autocompletado o revision en IDE con memoria reducida, aunque conviene validar calidad frente al base BF16.
- Clasificacion y extraccion de informacion de documentos largos: el contexto de 32K y el bajo tamaño de pesos permiten procesar contratos o informes en una sola pasada.
- Soporte tecnico en memoria de un espacio a otro: util para portar una arquitectura de inferencia vLLM standalone con `modelopt_fp4` y medir el impacto de la cuantizacion en produccion.
- Benchmarking de cuantizacion NVFP4 frente a BF16: el autor publica KL y perplejidad, por lo que es un caso de estudio para evaluar perdida de calidad de W4A16.
- Educao y experimentation: el tamaño de 2,2 GB facilita su uso en laboratorios academicos con presupuesto de memoria reducido.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente a BF16 sobre 80 ventanas de WikiText-2, 39 de chat y 40 de held-out de 512 tokens:

| Metrica | Valor |
|---|---|
| Tamano | 2,18 GB |
| KL WikiText-2 | 0,03435 |
| KL Chat | 0,08575 |
| KL Held-out | 0,03055 |
| KL Media | 0,05021 |
| Acuerdo Top-1 | 90,98 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 (DGX Spark) | solo pesos | 13,4 | 11,3 |
| BF16 (DGX Spark) | - | 13,1 | 11,2 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,2 GB de pesos + 1,2 GB de cache para 32K de contexto + buffers de vLLM; planificar 8 GB de GPU.
- GPUs recomendadas: NVIDIA DGX Spark (entorno donde se valido la configuracion de referencia); cualquier GPU NVIDIA compatible con NVFP4 en vLLM.
- GPU consumer: cabe en GPUs de 8 GB si el backend soporta NVFP4 (no se especifica compatibilidad con RTX 4090 u otras consumer en la informacion proporcionada).
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`), transformers, text-generation-inference.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Version probada: vLLM 0.35.0rc1.dev499 en NVIDIA DGX Spark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-NVFP4 | 3B | 32.768 | NVFP4 (W4A16) | Qwen Research (no comercial) | Hugging Face, 833 descargas |
| Qwen/Qwen2.5-3B-Instruct (BF16) | 3B | 32.768 | BF16 | Qwen Research / Apache segun version | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.5B | 32.768 | BF16 / cuantizaciones de terceros | Qwen Research | Hugging Face |

La ventaja de la variante NVFP4 es el tamaño (2,18 GB frente a aproximadamente 6 GB en BF16 para el mismo modelo) con perdida modesta de fidelidad. La desventaja es que la cuantizacion es especifica de vLLM y ModelOpt, por lo que no es directamente portable a GGUF ni a llama.cpp.

## Limitaciones y advertencias

- Licencia Qwen Research License: uso no comercial. Cualquier despliegue en produccion con animo de lucro requiere revisar los terminos del LICENSE y NOTICE.
- La cuantizacion introduce perdida de fidelidad: KL media 0,05021 y acuerdo top-1 90,98 %, con degradacion especialmente en dominio chat (KL 0,08575).
- El archivo `model.safetensors` se reemplazo el 2026-12-23; descargas anteriores son obsoletas.
- Compatibilidad limitada: NVFP4 no es un formato universal; no se garantiza funcionamiento en backends distintos de vLLM con `modelopt_fp4` o transformers compatible.
- Idiomas soportados no documentados; no asumir cobertura multilingue completa.
- Modelo de 3B: propenso a alucinaciones en tareas de conocimiento factual y razonamiento complejo; validar en produccion con datasets propios.
- El autor no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), solo metricas de fidelidad de la cuantizacion.
- El recuento de parametros no esta verificado por el autor de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/NOTICE
