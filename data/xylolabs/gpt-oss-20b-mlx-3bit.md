# Xylolabs/gpt-oss-20b-MLX-3bit

## Resumen

`Xylolabs/gpt-oss-20b-MLX-3bit` es una cuantizacion a 3 bits en formato MLX del modelo `openai/gpt-oss-20b`, desarrollado por Xylolabs. El modelo base es un transformer de mezcla de expertos (MoE) de OpenAI con 21.000 millones de parametros totales y 3.600 millones activos, disenado para razonamiento, tareas agenticas y casos de uso generales de desarrollador. Esta version cuantizada aplica una precision mixta (3 bits en los expertos del MoE, 6 bits en atencion y `lm_head`, 8 bits en embeddings y router, BF16 en RMSNorms y biases) mediante OBS/GPTQ, reduciendo el peso a 9,981 GB.

La relevancia de esta ficha radica en que permite ejecutar el modelo base en equipos con Apple Silicon mediante `mlx-lm`, con un coste de calidad medido frente a la referencia (KL de 0,0968 en WikiText-2 y 80,40 % de top-1 en held-out). Es una alternativa de bajo consumo de memoria para inferencia local del `gpt-oss-20b`, manteniendo la licencia Apache 2.0 del modelo original. El contexto, los idiomas y la arquitectura exacta no estan detallados en la informacion proporcionada para esta cuantizacion concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`); cuantizacion MLX con precision mixta |
| Parametros totales | 21B (modelo base, segun la model card de OpenAI) |
| Parametros activos | 3,6B (modelo base, segun la model card de OpenAI) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine (gs=64) en expertos MoE; 6-bit affine en atencion y `lm_head`; 8-bit affine en embeddings y router; BF16 en RMSNorms, attention sinks y biases |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repo | 10,0 GB |
| Libreria | mlx (`mlx-lm`) |
| Modelo base | `openai/gpt-oss-20b` (relacion: quantized) |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer de mezcla de expertos (MoE) con 21B parametros totales y 3,6B activos, entrenado por OpenAI sobre su formato de respuesta `harmony`. Segun la model card del modelo base, los pesos de los expertos MoE fueron post-entrenados con cuantizacion MXFP4, lo que permite ejecutar el modelo original dentro de 16 GB de memoria. El modelo base soporta razonamiento configurable (low, medium, high), cadena de pensamiento completa y capacidades agenticas nativas.

Esta version concreta de Xylolabs aplica una cuantizacion OBS/GPTQ con precision mixta sobre los pesos del modelo base: los expertos MoE (`gate_proj`, `up_proj`, `down_proj`) se cuantizan a 3 bits affine con group size 64; las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`) y `lm_head` a 6 bits; los embeddings y el router a 8 bits; y los RMSNorms, attention sinks y biases se mantienen en BF16 sin perdida. El resultado es un repo de 9,981 GB (10,0 GB en total) orientado a entornos con memoria limitada. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento con esfuerzo configurable (low, medium, high) y cadena de pensamiento completa, segun la model card del modelo base.
- Capacidades agenticas: function calling, navegacion web, ejecucion de codigo Python y Structured Outputs, segun la model card del modelo base.
- Formato de respuesta `harmony` obligatorio: el modelo base debe usarse con este formato o no funcionara correctamente.
- Fine-tuning completo de parametros, segun la model card del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cuantizado a 3 bits ocupa 9,981 GB y se ejecuta con `mlx_lm.generate`, lo que permite desplegar el `gpt-oss-20b` en Macs con memoria unificada limitada sin depender de GPU dedicadas.
- Asistentes de codigo en local: el modelo base soporta ejecucion de Python y function calling, por lo que puede integrarse en flujos de desarrollo para generar, revisar y ejecutar codigo en un entorno controlado sin salida a la nube.
- Agentes multi-paso con herramientas: gracias a las capacidades agenticas nativas del modelo base (browsing, Python, Structured Outputs), puede orquestar tareas que requieran llamadas a herramientas y razonamiento intermedio.
- Prototipado rapido de aplicaciones conversacionales: el tag `conversational` y el pipeline `text-generation` permiten montar un chatbot local con `mlx-lm` para validar ideas antes de pasar a un despliegue en produccion.
- Evaluacion de cuantizacion en pipelines de investigacion: al incluir metricas KL y top-1 frente a la referencia, este checkpoint sirve para comparar el impacto de la cuantizacion a 3 bits frente a las variantes de 4, 6 y 8 bits del mismo autor.
- Despliegue en entornos con restricciones de memoria: el modelo esta explicitamente orientado a "memory-limited use" (menos de 4,5 bits por peso), adecuado para portatiles o servidores pequenos donde no cabe la version BF16 ni la MXFP4 original.
- Fine-tuning ligero sobre el checkpoint cuantizado: la licencia Apache 2.0 y el soporte de `mlx` permiten adaptar el modelo a dominios concretos en equipos Apple, aunque la cuantizacion a 3 bits puede limitar la calidad del ajuste.

## Benchmarks y rendimiento

Metricas de fidelidad frente a la referencia (expertos MXFP4 nativos, capas no-expertas en BF16) medidas en `mlx-lm` sobre WikiText-2 (80x512), chat (37x512) y held-out (40x512), mas una comprobacion greedy de 7 preguntas (la referencia obtiene 7/7):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (esta ficha) | 9,981 | 0,096789 | 77,58 % | 0,173936 | 74,75 % | 0,102711 | 80,40 % | 7/7 |
| Xylolabs MLX 4-bit | 11,468 | 0,090175 | 78,58 % | 0,140215 | 77,64 % | 0,098732 | 82,03 % | 7/7 |
| Xylolabs MLX 6-bit | 11,772 | 0,063642 | 83,55 % | 0,086693 | 84,29 % | 0,065725 | 86,83 % | 7/7 |
| Xylolabs MLX 8-bit | 12,076 | 0,050752 | 86,03 % | 0,070100 | 85,93 % | 0,051645 | 88,58 % | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta cuantizacion concreta.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 10 GB para los pesos (repo de 10,0 GB; 9,981 GB segun la tabla de benchmarks); el modelo base `gpt-oss-20b` esta disenado para ejecutarse dentro de 16 GB de memoria.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada); no se proporcionan recomendaciones para GPU NVIDIA o AMD en la informacion disponible.
- Cabe en consumer GPU: no aplica directamente, ya que MLX se ejecuta sobre Apple Silicon; en ese caso cabe en equipos con al menos 16 GB de memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate --model Xylolabs/gpt-oss-20b-MLX-3bit --prompt "Hello"`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (KL WikiText-2 / top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-MLX-3bit | 21B totales, 3,6B activos (base) | no disponible | 0,096789 / 77,58 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/gpt-oss-20b-MLX-4bit | 21B totales, 3,6B activos (base) | no disponible | 0,090175 / 78,58 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/gpt-oss-20b-MLX-6bit | 21B totales, 3,6B activos (base) | no disponible | 0,063642 / 83,55 % | Apache 2.0 | Hugging Face (MLX) |
| Xylolabs/gpt-oss-20b-MLX-8bit | 21B totales, 3,6B activos (base) | no disponible | 0,050752 / 86,03 % | Apache 2.0 | Hugging Face (MLX) |
| openai/gpt-oss-20b (base) | 21B totales, 3,6B activos | no disponible | referencia | Apache 2.0 | Hugging Face |

No se dispone de datos de comparativas frente a modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits introduce una degradacion medible frente a la referencia: KL de 0,0968 en WikiText-2 y 0,1739 en chat, con top-1 de 74,75 % en chat, inferior a las variantes de 4, 6 y 8 bits.
- El modelo base debe usarse con el formato de respuesta `harmony`; segun la model card, no funcionara correctamente si se usa otro formato.
- La cadena de pensamiento completa no esta pensada para mostrarse a usuarios finales, segun la model card del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Limitaciones de contexto e idioma: no disponibles; no se especifica la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin copyleft, pero el modelo base proviene de OpenAI y se recomienda revisar los terminos del modelo original.
- El checkpoint esta orientado explicitamente a entornos con memoria limitada (menos de 4,5 bits por peso); para calidad maxima se recomienda la variante de 8 bits.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-3bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Variante 8-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gpt-oss-20b-MLX-4bit
- Paper (arXiv:2508.10925): https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Repositorio de OpenAI gpt-oss: https://github.com/openai/gpt-oss
- Formato harmony: https://github.com/openai/harmony
- Guias de OpenAI Cookbook: https://cookbook.openai.com/topic/gpt-oss
- Sitio del modelo: https://gpt-oss.com
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
