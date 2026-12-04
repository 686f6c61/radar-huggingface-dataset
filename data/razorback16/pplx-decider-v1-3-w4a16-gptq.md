# razorback16/pplx-decider-v1.3-W4A16-GPTQ

## Resumen

pplx-decider-v1.3-W4A16-GPTQ es una cuantización de pesos a int4 del modelo pplx-decider-v1.3 de Perplexity, un modelo de clasificación y decisión de 27B parámetros construido sobre Qwen3.8-27B. El checkpoint, publicado por el usuario razorback16, reduce el peso de 49 GiB en bf16 a aproximadamente 15 GiB, permitiendo ejecutar el modelo completo con su ventana de contexto de 32.768 tokens en una única GPU de 24 GB, como una RTX 3090. El objetivo es claro: hacer viable en hardware de consumo un modelo de decisión de gran tamaño que de otro modo requeriría GPU profesionales o configuraciones multi-GPU.

La tarea del modelo es la clasificación y la decisión sobre conjuntos de opciones: recibe un estado o contexto y una o varias preguntas con entre 1 y 255 opciones cada una, y devuelve la opción elegida junto con su probabilidad. No es un modelo generativo de texto al uso, sino un cabezal de secuencia para clasificación (`D3ForSequenceClassification`) con atención no causal completa. El checkpoint se sirve con vLLM 0.34 mediante el runner de pooling y el formato compressed-tensors `pack-quantized`, empleando el kernel int4 Marlin en Ampere y arquitecturas posteriores.

La relevancia de esta ficha radica en que documenta una cuantización GPTQ calibrada específicamente sobre los prompts del propio modelo (no sobre texto de chat), con una pérdida de fidelidad medida frente a la referencia bf16. Según el autor, el modelo cuantizado mantiene el 97,7% de coincidencia en la respuesta principal frente a bf16, con una desviación media de probabilidad de 0,014, y conserva la temperatura original de Perplexity sin necesidad de reajuste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (64 capas de lenguaje, 16 de atención completa y Gated DeltaNet), con torre de visión; cabezal de clasificación de secuencia (`D3ForSequenceClassification`) |
| Parámetros totales | 26.085.330.160 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (entrenado hasta 30.720 tokens) |
| Tipos de cuantización | int4 GPTQ (pesos simétricos por grupos de 128, activaciones en bf16); el autor compara también int8 SmoothQuant, FP8, AutoRound int4 y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` (GPTQ int4) |

## Arquitectura y entrenamiento

El modelo base es pplx-decider-v1.3 de Perplexity, derivado de Qwen3.8-27B, con 27B parámetros y una arquitectura híbrida que combina 16 capas de atención completa con capas Gated DeltaNet, más una torre de visión para entradas multimodales. El modelo opera con atención no causal completa y produce una distribución de probabilidad sobre un conjunto de opciones, no texto libre. Esta cuantización concreta cuantiza todas las capas lineales de las 64 capas de lenguaje (MLPs, proyecciones de las 16 capas de atención completa y proyecciones Gated DeltaNet, salvo las pequeñas `in_proj_a` e `in_proj_b`), mientras mantiene en bf16 la torre de visión, los embeddings y `readout.safetensors`.

El proceso de cuantización emplea GPTQ con llm-compressor 0.15: pesos int4 simétricos en grupos de 128, orden de activación estático y dampening de 0,01. La calibración se realizó sobre 420 secuencias (92.000 tokens) construidas con el protocolo del propio modelo en modo `separate` (estado más una pregunta, con marcador `<|fim_suffix|>`) a partir de splits públicos de entrenamiento, ejecutadas con la atención no causal completa del modelo. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Clasificación y decisión sobre conjuntos de opciones: responde preguntas con entre 1 y 255 opciones cada una, devolviendo la opción elegida y su probabilidad.
- Procesamiento de estados o contextos largos: soporta estados de 8.000 a 26.000 tokens en las pruebas del autor, con ventana máxima de 32.768 tokens.
- Entrada multimodal: acepta imágenes junto con el estado textual (torre de visión en bf16), por ejemplo una imagen de 1,6 MP con un estado de 1.000 tokens.
- Preguntas múltiples por petición: gestiona peticiones de 2 a 8 preguntas sobre un mismo estado, leyendo el estado una sola vez (layout aislado de OpenJev).
- Servicio compatible con OpenAI: expone endpoints `/v1/decisions` de estilo OpenAI y `/v1/systemone` mediante OpenJev 1.0 sobre vLLM.
- Integración con vLLM: runner de pooling y kernel int4 Marlin en Ampere y posteriores.
- No incluye la capacidad Locate (extracción de spans), cuyo adaptador se entrenó sobre el backbone en bf16.

## Casos de uso

- Enrutamiento y clasificación de consultas en producción: el modelo puede decidir entre un conjunto acotado de intents o rutas (hasta 255 opciones) a partir de un estado de conversación, con latencias de 236 ms para estados de 100 tokens en una RTX 3090.
- Moderación y etiquetado de contenido: dado un texto o imagen y un conjunto de categorías, devuelve la categoría más probable con su probabilidad, lo que permite umbrales de confianza ajustables.
- Respuesta a preguntas de opción múltiple sobre documentación larga: con estados de hasta 32.768 tokens, puede leer un documento extenso y responder varias preguntas (2 a 8) sobre él en una sola pasada.
- Evaluación automática de calidad en pipelines de datos: clasificar pares pregunta-respuesta o muestras de un dataset según criterios predefinidos, aprovechando el formato de decisión con probabilidades.
- Asistentes con selección de herramienta o acción: dado el estado de una tarea y un catálogo de acciones disponibles, el modelo elige la acción más probable, integrándose en flujos de agentes mediante el endpoint `/v1/decisions`.
- Análisis de documentos con imágenes: clasificar o decidir sobre capturas, formularios o gráficos junto con texto de contexto, gracias a la torre de visión conservada en bf16.
- Despliegue en estaciones de trabajo con una sola GPU de 24 GB: prototipado y pruebas de integración sin necesidad de GPU profesionales, con el modelo completo y contexto de 32k.

## Benchmarks y rendimiento

El autor publica una comparación de fidelidad frente a la referencia bf16 de Perplexity sobre 730 respuestas (JevBench público, muestras de validación de datasets públicos, peticiones de 2 a 8 preguntas, estados de 8k a 26k tokens e imágenes):

| Pesos | GPUs | Tamaño | Respuesta principal = referencia | Media \|Δp\| | JevBench público (231) |
|---|---|---|---|---|---|
| bf16 | RTX PRO 6000 | 49 GiB | 98,4% | 0,006 | 90,9% |
| int8 pesos y activaciones (SmoothQuant) | 2x RTX 3090 | 27 GiB | 98,6% | 0,009 | 90,5% |
| FP8 | RTX PRO 6000 | 31 GiB | 98,2% | 0,008 | 90,5% |
| int4 GPTQ (este checkpoint) | 1x RTX 3090 | 15 GiB | 97,7% | 0,014 | 89,6% |
| int4 AutoRound, mismas capas y calibración | 1x RTX 3090 | 15 GiB | 94,5% | 0,029 | 89,2% |
| int4 pesos, int8 activaciones (SmoothQuant, round-to-nearest) | 1x RTX 3090 | 15 GiB | 96,2% | 0,020 | 90,0% |
| NVFP4 pesos (round-to-nearest) | 1x RTX 3090 | 16 GiB | 96,0% | 0,023 | 89,6% |

Con la configuración de 32.768 tokens, este checkpoint responde las 730 peticiones con un 97,5% de coincidencia (0,014). Las diferencias se concentran en respuestas de margen bajo. El autor advierte que, si la aplicación depende de valores exactos de probabilidad, conviene validarla sobre tráfico propio.

Rendimiento medido con OpenJev 1.0 sobre vLLM 0.34 en una RTX 3090, con tres preguntas por petición (latencia mediana de una petición a la vez · peticiones por segundo con 16 simultáneas):

| Estado | 100 tokens | 1k | 4k | 16k | 1k + imagen 1,6 MP |
|---|---|---|---|---|---|
| 1x RTX 3090 (este checkpoint) | 236 ms · 4,6/s | 717 ms · 1,4/s | 2,37 s · 0,42/s | 12,1 s · 0,09/s | 1,58 s · 0,63/s |
| 2x RTX 3090 NVLink (int8, comparación) | 114 ms · 11/s | 323 ms · 3,1/s | 1,1 s · 0,9/s | 5,0 s · 0,2/s | 764 ms · 1,4/s |

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GiB de pesos int4 más caché de estado; el autor recomienda fijar `OPENJEV_KV_CACHE_BYTES=800000000` (0,8 GB) para 8 secuencias en una GPU de 24 GB.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo principal; cualquier GPU Ampere o posterior con al menos 24 GB (RTX 4090, RTX A6000, L40S, RTX PRO 6000). Las capas de atención completa no mantienen caché KV; el estado Gated DeltaNet de 8 secuencias cabe en 0,8 GB.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 4090 (24 GB). Sin la caché fija, el autor sugiere bajar el límite a 24.576 tokens.
- Opciones de despliegue: vLLM 0.34 con runner de pooling, o el contenedor `razorback16/openjev:1.0.0` (OpenJev 1.0), que añade los endpoints `/v1/decisions` y `/v1/systemone`. El paquete `pplx_decider` de Perplexity solo carga pesos bf16 y se incluye por su protocolo de prompts.
- Latencia y throughput: ver tabla de rendimiento; de 236 ms por petición con estados de 100 tokens a 12,1 s con estados de 16k tokens en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| pplx-decider-v1.3-W4A16-GPTQ (este) | 26,1B | 32.768 | GPTQ int4, compressed-tensors | Apache 2.0 | 1x GPU 24 GB |
| pplx-decider-v1.3 (bf16, Perplexity) | 27B | 32.768 | bf16 safetensors | Apache 2.0 | 49 GiB, GPU profesional o multi-GPU |
| Variante int8 SmoothQuant del mismo modelo | 27B | 32.768 | int8 pesos y activaciones | Apache 2.0 | 2x RTX 3090 (27 GiB) |
| Variante FP8 del mismo modelo | 27B | 32.768 | FP8 | Apache 2.0 | 31 GiB, RTX PRO 6000 |

No se dispone de información sobre otros modelos de decisión o clasificación comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La capacidad Locate (extracción de spans) no está incluida: su adaptador se entrenó sobre el backbone en bf16.
- La calibración de la cuantización usó solo texto; las peticiones con imagen se midieron (están entre las 730 respuestas) pero no se calibraron sobre ellas.
- Límites heredados del modelo original: entre 1 y 255 opciones por pregunta y entrenamiento sobre secuencias de hasta 30.720 tokens.
- La fidelidad frente a bf16 es del 97,7% en la respuesta principal, con desviación media de probabilidad de 0,014; las diferencias se concentran en respuestas de margen bajo, por lo que aplicaciones que dependan de probabilidades exactas deben validarse sobre tráfico propio.
- El layout aislado de OpenJev cambia por sí solo alrededor del 1,6% de las respuestas principales, incluso en bf16 (Perplexity reporta 1,5-2,2%), lo que fija un techo de fidelidad para cualquier cuantización.
- El checkpoint escribe la versión 2 de `decision_config.json` con el protocolo de prompt versión 4; vLLM directo lee la versión 1, por lo que la construcción de prompts y la aceptación de la versión 2 requieren el plugin de OpenJev.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos en la documentación disponible; al ser un modelo de clasificación sobre opciones acotadas, el riesgo de generar contenido fuera de las opciones es bajo, pero la selección puede ser incorrecta en casos ambiguos.
- Licencia Apache 2.0, igual que el modelo base; el autor declara no estar afiliado a Perplexity ni a Qwen. Se debe conservar `LICENSE` y `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/razorback16/pplx-decider-v1.3-W4A16-GPTQ
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Repositorio OpenJev: https://github.com/razorback16/openjev
- llm-compressor: https://github.com/vllm-project/llm-compressor
- Modelo Qwen3.8-27B (origen): https://huggingface.co/Qwen/Qwen3.8-27B
