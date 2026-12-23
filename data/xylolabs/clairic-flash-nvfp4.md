# Xylolabs/clairic-flash-NVFP4

## Resumen

clairic-flash-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal Cloudflare/clairic-flash (revisión 36ad68b99956), publicada por Xylolabs. Se trata de una compresión de los pesos del modelo de lenguaje a 4 bits (W4A16) mediante cuantización OBS/GPTQ en grupos de 16 pesos, mientras que los pesos de visión y el proyector mantienen precisión BF16. El resultado es un checkpoint de 9,36 GB que reduce el peso del modelo original aproximadamente a la mitad, pensado para servir el modelo con vLLM sobre GPUs Blackwell (NVFP4).

La relevancia de esta ficha radica en que permite ejecutar un modelo image-text-to-text de contexto largo (32.768 tokens configurados en el ejemplo de despliegue) en hardware de gama profesional con un coste de precisión medido y documentado: una divergencia KL media de 0,02664 frente a BF16 y un acuerdo top-1 del 93,05 % sobre ventanas de 512 tokens. El modelo hereda la arquitectura qwen3_5 del modelo base, aunque la model card del cuantizado no detalla el número de parámetros ni la composición del entrenamiento.

Es importante señalar que este repositorio contiene únicamente los pesos del modelo de lenguaje: no incluye `clair_head.safetensors` ni `clairic_runtime`, por lo que no es un paquete autónomo para ejecución fuera del entorno de vLLM documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal image-text-to-text); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; máximo del modelo base no disponible) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos en 4 bits, activaciones en 16 bits), grupos de 16 pesos, OBS/GPTQ; pesos de visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (ModelOpt NVFP4), 9,36 GB |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clairic-flash, un modelo multimodal de tipo image-text-to-text con arquitectura qwen3_5 según las etiquetas del repositorio. La model card del cuantizado no proporciona detalles sobre el número de capas, dimensión oculta, mecanismos de atención ni sobre el proceso de entrenamiento del modelo original (tokens, composición del dataset, RLHF/DPO), por lo que esos datos deben consultarse en la model card upstream enlazada.

La innovación técnica de esta versión es el esquema de cuantización: pesos cuantizados a NVFP4 con cuantización OBS/GPTQ en grupos de 16 pesos, manteniendo visión y proyector en BF16. La actualización del 23 de diciembre de 2026 eliminó las escalas de activación porque el redondeo de activaciones degradaba demasiado la precisión en GPUs Blackwell; ahora solo se redondean los pesos. Las capas que vLLM fusiona comparten una única escala. El despliegue documentado usa `--quantization modelopt_fp4` en vLLM 0.35.0rc1.dev499 sobre una NVIDIA DGX Spark.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Procesamiento multimodal image-text-to-text: respuesta a preguntas sobre imágenes (la evaluación incluye 243 preguntas de imagen).
- Razonamiento de múltiples pasos con modo de razonamiento: la model card menciona que el modelo puede detenerse justo después de su razonamiento sin emitir respuesta final (25 de 243 preguntas de imagen en esta versión frente a 11 de 243 en BF16), lo que implica un modo de pensamiento con etiquetas think.
- Contexto largo de hasta 32.768 tokens en la configuración de vLLM documentada.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas de error, fotos de producto) gracias a su pipeline image-text-to-text y a la ventana de 32.768 tokens configurada en vLLM, que permite mantener historiales largos de conversación.
- Análisis de documentos con imágenes en producción: integrado vía vLLM con `--quantization modelopt_fp4`, puede servir cargas batcheadas de preguntas sobre capturas, diagramas o páginas escaneadas; el formato NVFP4 reduce el peso a 9,36 GB, lo que abarata el despliegue en GPUs Blackwell.
- Asistente de razonamiento con modo think: para tareas que requieren cadena de razonamiento previa a la respuesta, aunque conviene monitorizar los casos en que el modelo se detiene tras el razonamiento sin emitir respuesta final (10,3 % de las preguntas de imagen en la evaluación).
- Evaluación comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv con KL y perplejidad frente a BF16, útil para equipos que deciden entre servir el modelo en BF16 o en NVFP4 según el presupuesto de VRAM.
- Despliegue en DGX Spark o estaciones de trabajo con GPU Blackwell: el caso de uso validado por el autor es servir el modelo con vLLM en una única NVIDIA DGX Spark con `--max-model-len 32768 --max-num-batched-tokens 8192`.
- Prototipado de pipelines de visión-lenguaje: al mantener visión y proyector en BF16, es adecuado para experimentar con entrada de imágenes sin la pérdida de calidad que supondría cuantizar también el encoder visual.
- Integración en endpoints compatibles: la etiqueta `endpoints_compatible` facilita su exposición como servicio HTTP compatible con APIs de chat.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16 (KL divergence y acuerdo top-1 sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 9,36 GB | 0,02256 | 0,02516 | 0,03219 | 0,02664 | 93,05 % | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 17,7 | 16,1 |
| BF16, NVIDIA DGX Spark | - | 17,1 | 15,9 |

Con activaciones también en 4 bits, la perplejidad en DGX Spark fue de 18,3 y 16,7 en lugar de 17,7 y 16,1, motivo por el que se retiraron las escalas de activación. En 25 de 243 preguntas de imagen este archivo no dio respuesta final (frente a 11 de 243 en BF16), mayoritariamente por detenerse justo después del razonamiento.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 9,36 GB en NVFP4; con caché KV para 32.768 tokens y el resto de estructuras de vLLM, se necesita margen adicional no cuantificado en la model card.
- GPU recomendadas: NVIDIA DGX Spark (validado por el autor); en general, GPUs Blackwell con soporte NVFP4 y vLLM 0.35.0rc1.dev499 o superior.
- GPU de consumo: no disponible; NVFP4 requiere hardware Blackwell, por lo que no se documenta ejecución en RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (comando documentado: `vllm serve Xylolabs/clairic-flash-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --max-num-batched-tokens 8192`). llama.cpp, Ollama o TGI no están documentados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-NVFP4 | no disponible | 32.768 (config. vLLM) | NVFP4 W4A16, 9,36 GB | apache-2.0 | Hugging Face, 683 descargas |
| Cloudflare/clairic-flash (BF16) | no disponible | no disponible | BF16 | apache-2.0 | Hugging Face (upstream) |
| Otras cuantizaciones de clairic-flash | no disponible | no disponible | no disponible (referenciadas en BENCHMARKS.md) | apache-2.0 | Hugging Face |

La comparativa se limita al propio modelo base y sus cuantizaciones alternativas, ya que la información disponible no identifica modelos de terceros directamente comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la model card solo reporta la degradación de fidelidad frente a BF16 (KL media 0,02664, top-1 93,05 %).
- Modo de razonamiento: en el 10,3 % de las preguntas de imagen evaluadas (25/243) el modelo no emitió respuesta final, frente al 4,5 % (11/243) en BF16; conviene añadir mecanismos de recuperación en producción.
- El repositorio contiene solo los pesos del modelo de lenguaje: no incluye `clair_head.safetensors` ni `clairic_runtime`, por lo que no funciona como paquete autónomo fuera del flujo de vLLM documentado.
- Requiere hardware Blackwell y vLLM 0.35.0rc1.dev499 o posterior para el formato modelopt_fp4; no hay soporte documentado en llama.cpp, Ollama o TGI.
- Idiomas soportados no documentados en esta ficha; debe consultarse la model card upstream.
- Licencia apache-2.0 heredada de la revisión upstream fijada; las notas incluidas acreditan al modelo upstream y a Xylolabs.
- Los parámetros totales y activos no están disponibles; no deben inferirse del tamaño de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Revisión fijada del modelo base: https://huggingface.co/Cloudflare/clairic-flash/tree/36ad68b999560f56b57ef16a22180f8cb83c6d77
- Model card upstream: https://huggingface.co/Cloudflare/clairic-flash/blob/36ad68b999560f56b57ef16a22180f8cb83c6d77/README.md
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
