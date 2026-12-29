# Xylolabs/clairic-flash-NVFP4

## Resumen
clairic-flash-NVFP4 es una versión cuantizada en NVFP4 de Cloudflare/clairic-flash, un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Cloudflare y cuantizado por Xylolabs. El modelo está pensado para tareas que combinan entrada de imagen y texto, con foco en conversación, razonamiento y respuesta visual, manteniendo un tamaño de pesos de 9,4 GB que permite su despliegue en GPUs de consumo alto y en plataformas como NVIDIA DGX Spark.

La cuantización se ha realizado con ModelOpt en formato NVFP4, usando OBS/GPTQ en grupos de 16 pesos, mientras que los pesos de visión y el proyector mantienen precisión BF16. Según la model card, el modelo cuantizado conserva un 93,05 % de acuerdo top-1 con BF16 y una divergencia KL media de 0,02664 sobre ventanas de 512 tokens, con una perplejidad en WikiText-2 de 17,7 frente a 17,1 en BF16.

Es relevante ahora porque permite servir el modelo base con vLLM en un entorno de 16 GB de VRAM y con una ventana de contexto de hasta 32 768 tokens, manteniendo precisión razonable y compatibilidad directa con el ecosistema vLLM mediante `--quantization modelopt_fp4`. El modelo base sigue la arquitectura `qwen3_5` y está licenciado bajo Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer multimodal; detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 32 768 tokens (usado en el ejemplo de vLLM; contexto máximo del modelo base no disponible) |
| Tipos de cuantización | NVFP4 W4A16 con ModelOpt, cuantización en grupos de 16 pesos; visión y proyector en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de la revisión fijada aguas arriba) |
| Formato de pesos | safetensors cuantizados (NVFP4, modelopt) |
| Tamaño de pesos | 9,4 GB (shards safetensors); repositorio de 9,4 GB |
| Pipeline | image-text-to-text |
| Modelo base | Cloudflare/clairic-flash (revisión 36ad68b99956) |
| Librería | transformers |
| Relación con el modelo base | cuantizado |
| Etiquetas | nvfp4, quantized, conversational, endpoints_compatible, 8-bit, modelopt, region:us |

## Arquitectura y entrenamiento
El modelo base Cloudflare/clairic-flash emplea la arquitectura `qwen3_5` y es un modelo multimodal de entrada imagen-texto y salida texto. La versión NVFP4 mantiene los pesos de visión y el proyector en BF16 y cuantiza únicamente los pesos del modelo de lenguaje en formato NVFP4 (W4A16, 4 bits en pesos y 16 bits en activaciones), usando OBS/GPTQ en grupos de 16 pesos mediante ModelOpt. Los shards de pesos proporcionados contienen solo los pesos del modelo de lenguaje, sin `clair_head.safetensors` ni `clairic_runtime`, tal como se indica en la model card.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni sobre innovaciones técnicas del entrenamiento original. La cuantización se validó comparando la versión NVFP4 con BF16 mediante divergencia KL y acuerdo top-1 en 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas reservadas de 512 tokens, aplicando las escalas de peso que usa vLLM. Los datos completos de otros cuantizados y los números sin redondear están en `BENCHMARKS.md` y `accuracy-by-size.csv` del repositorio.

## Capacidades
- Generación de texto multimodal a partir de entradas de imagen y texto (pipeline image-text-to-text).
- Razonamiento conversacional multi-turno, etiquetado como `conversational`.
- Modo de razonamiento: la model card menciona que en 25 de 243 preguntas sobre imágenes el modelo cuantizado no dio respuesta final porque se detuvo justo después de su razonamiento, lo que indica que el modelo emite etiquetas think durante el proceso.
- Respuesta a preguntas visuales en contexto largo (hasta 32 768 tokens en el ejemplo de vLLM).
- Compatibilidad con endpoints (`endpoints_compatible`), lo que facilita su integración en infraestructura de inferencia estándar.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada, aunque la model card incluye un flujo de arranque pensado para agentes de código.

## Casos de uso
- Atención al cliente con soporte visual: el modelo acepta imagen y texto y permite conversaciones multi-turno, por lo que puede gestionar consultas en las que el usuario adjunta capturas, recibos o fotos de producto con un contexto de hasta 32 768 tokens.
- Análisis documental con imágenes: extracción de información de capturas, gráficos o documentos escaneados en un pipeline `image-text-to-text` servido en vLLM, aprovechando la ventana de 32K para procesar múltiples páginas por sesión.
- Preguntas y respuestas sobre imágenes en producción: integración como endpoint compatible con la API de vLLM, con respuesta en formato conversacional y control de longitud máxima mediante `--max-num-batched-tokens` y `--max-model-len`.
- Despliegue en entornos con VRAM limitada: sustitución del modelo BF16 por esta versión de 9,4 GB cuando se dispone de 16 GB de GPU, con una caída de perplejidad controlada (17,7 frente a 17,1 en WikiText-2).
- Evaluación rápida de modelos multimodales para investigadores: la model card publica métricas KL y top-1 frente a BF16 por tamaño, lo que permite reproducir la comparativa de cuantizados con `accuracy-by-size.csv` y `BENCHMARKS.md`.
- Automatización asistida por agente de código: el repositorio incluye un prompt para agentes que lanzan el modelo en vLLM siguiendo la sección "Slowstart for humans", apropiado para flujos de desarrollo que levantan el servidor de forma reproducible.
- Prototipado en NVIDIA DGX Spark: la configuración de vLLM indicada está probada en una DGX Spark con memoria compartida entre CPU y GPU, útiles para espacios de trabajo con memoria unificada.

## Benchmarks y rendimiento

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 9,36 GB | 0,02256 | 0,02516 | 0,03219 | 0,02664 | 93,05 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 17,7 | 16,1 |
| BF16, NVIDIA DGX Spark | - | 17,1 | 15,9 |
| NVFP4 con activaciones también en 4 bits, DGX Spark | - | 18,3 | 16,7 |

Métricas de la model card: la comparación KL y top-1 se realizó frente a BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas reservadas de 512 tokens, usando las escalas de peso que aplica vLLM. En 25 de 243 preguntas sobre imágenes el modelo NVFP4 no ofreció respuesta final, frente a 11 de 243 en BF16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Los pesos ocupan 9,4 GB y la caché KV para un contexto de 32K consume 1,1 GB; sumando los buffers de vLLM, la model card recomienda planificar para una GPU de 16 GB.
- Consumer GPU: cabe en GPUs de 16 GB o más; no se especifican modelos concretos en la información disponible.
- GPU recomendadas: NVIDIA DGX Spark (verificado por el autor con el comando de vLLM indicado); para otras GPU no hay detalle en la información disponible.
- Despliegue: vLLM con `--quantization modelopt_fp4`, `--max-model-len 32768`, `--max-num-batched-tokens 8192` y `--gpu-memory-utilization 0.8` en DGX Spark. En GPUs con memoria dedicada se puede omitir la última opción. Compatible con `transformers` (librería declarada) y etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia | Estado |
|---|---|---:|---|---|---|
| Xylolabs/clairic-flash-NVFP4 | NVFP4 (W4A16, safetensors) | 9,4 GB | 32 768 en ejemplo de vLLM | Apache 2.0 | disponible |
| Cloudflare/clairic-flash (BF16) | BF16 safetensors | no disponible | no disponible | Apache 2.0 | disponible |
| Otras versiones cuantizadas de clairic-flash | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | no disponible |

No hay en la información proporcionada comparativas con modelos de otros autores de la misma categoría.

## Limitaciones y advertencias
- La cuantización NVFP4 introduce pérdida de precisión: top-1 del 93,05 % y KL media de 0,02664 sobre BF16, con perplejidad de 17,7 frente a 17,1 en WikiText-2.
- Riesgo de no terminar la respuesta: en 25 de 243 preguntas sobre imágenes el modelo no dio respuesta final, mayoritariamente por detenerse tras el razonamiento; conviene controlar los tokens de salida o aplicar ajustes de generación.
- Los archivos contienen solo los pesos del modelo de lenguaje, sin `clair_head.safetensors` ni `clairic_runtime`; los usuarios que necesiten esos componentes deben obtenerlos del modelo base.
- Los pesos de visión y el proyector permanecen en BF16, por lo que el beneficio de reducción de tamaño es parcial frente a una cuantización completa.
- Licencia: Apache 2.0 heredada de la revisión fijada del modelo base; la model card indica que la licencia viene de la revisión fijada aguas arriba.
- Sesgos conocidos: no disponibles. Riesgo de alucinación: no disponible en la información proporcionada más allá de las métricas publicadas.
- Idiomas soportados: no disponibles.
- El 2026-12-23 se reemplazaron los shards 1 y 2 de 3 porque las capas que vLLM fusiona comparten una escala y los archivos no incluyen escalas de activación; si tu descarga es anterior, debes volver a descargar los archivos.
- El ejemplo de vLLM se validó en vLLM 0.35.0rc1.dev499 sobre NVIDIA DGX Spark; otras versiones o GPUs no están verificadas como disponibles.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-NVFP4
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Revisión fijada del modelo base: https://huggingface.co/Cloudflare/clairic-flash/tree/36ad68b999560f56b57ef16a22180f8cb83c6d77
- Model card del modelo base: https://huggingface.co/Cloudflare/clairic-flash/blob/36ad68b999560f56b57ef16a22180f8cb83c6d77/README.md
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/clairic-flash-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/blob/main/accuracy-by-size.csv
- Gráfica de KL media: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Gráfica de top-1: https://huggingface.co/Xylolabs/clairic-flash-NVFP4/resolve/main/accuracy-top1-dark.png
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
