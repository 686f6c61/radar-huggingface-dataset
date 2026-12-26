# Xylolabs/Ling-3.3-flash-MLX-4bit

## Resumen

Ling-3.3-flash-MLX-4bit es una cuantización a 4 bits en formato MLX de Ling-3.3-flash, un modelo mixto de expertos (MoE) multimodal nativo desarrollado por inclusionAI (Alibaba). La versión original cuenta con 560.000 millones de parámetros totales, 25.000 millones activos por token y una ventana de contexto de 1M de tokens, con soporte para entradas de texto, imagen y vídeo. Esta cuantización, publicada por Xylolabs, conserva únicamente la capacidad de texto y está pensada para ejecutarse en Apple Silicon mediante mlx-lm.

La relevancia de esta ficha reside en que permite ejecutar localmente un modelo de escala fronteriza en hardware de Apple con 325,7 GB de pesos, frente a los 566,7 GB de la versión FP8 original. La cuantización a 4 bits reduce la divergencia KL en chat un 42% respecto a la variante de 3 bits del mismo autor, con un Top-1 de coincidencia del 93,0% frente al modelo FP8 de referencia. Es, por tanto, una opción práctica para inferencia local en Mac de gama alta cuando no se dispone de clústeres GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal nativo (bailing_moe_v3_vl); en esta cuantización, solo texto |
| Parametros totales | 560B (modelo base Ling-3.3-flash) |
| Parametros activos | 25B por token |
| Longitud de contexto | 1M tokens (modelo base); 32K estimado en esta cuantización para Mac de 512 GB |
| Tipos de cuantizacion | 4 bits (MLX); existe variante de 3 bits del mismo autor |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 325,7 GB |

## Arquitectura y entrenamiento

El modelo base Ling-3.3-flash es un MoE multimodal nativo con 560B de parámetros totales y 25B activos por token, capaz de procesar texto, imagen y vídeo en una ventana de 1M de tokens. La arquitectura declarada en los metadatos es `bailing_moe_v3_vl`, propia de la familia Ling de inclusionAI. Esta cuantización concreta emplea `mlx-lm` y ejecuta código remoto (`ling33_mlx.py`) para cargar la arquitectura, por lo que requiere `--trust-remote-code`.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se reportan mejoras sustanciales respecto a Ling-3.2-flash en razonamiento científico, automatización de flujos y fiabilidad factual, lo que sugiere un entrenamiento orientado a razonamiento y agentes. La cuantización a 4 bits de Xylolabs se evalúa mediante divergencia KL frente a los pesos FP8 originales (no hay versión BF16), con valores de 0,0568 en chat, 0,0321 en WikiText-2, 0,0261 en held-out y 0,0282 en 32K tokens.

## Capacidades

- Generación de texto conversacional y razonamiento de múltiples pasos.
- Modo de razonamiento con etiquetas think, desactivable mediante `enable_thinking: false` en el template de chat.
- Automatización de flujos complejos y uso de herramientas (el modelo base está orientado a agentes; la cuantización conserva el formato de chat).
- Comprensión de documentos profesionales y tareas de razonamiento científico en el modelo base.
- Capacidades multilingües limitadas a inglés y chino.
- En esta cuantización no se soportan entradas de imagen ni vídeo: solo texto.
- Integración con servidor compatible con la API de OpenAI mediante `mlx_lm.server`.

## Casos de uso

- Asistente de razonamiento local en Mac de gama alta: ejecutar el modelo con `mlx_lm.server` para conversaciones con contexto ampliado (hasta 32K en un Mac de 512 GB), aprovechando el modo think para tareas de análisis.
- Automatización de agentes en local: el modelo base está optimizado para flujos multi-paso (AutomationBench-AA 78,7), por lo que puede orquestar llamadas a herramientas en entornos sin GPU dedicada.
- Evaluación de modelos en investigación: comparar el comportamiento de la cuantización 4-bit frente a FP8 mediante la divergencia KL publicada, útil para estudiar el impacto de la cuantización.
- Prototipado de pipelines de texto en inglés y chino: al soportar ambos idiomas, sirve para tareas de generación y resumen bilingüe en local.
- Servidor de inferencia privado: al exponer una API compatible con OpenAI, puede integrarse en aplicaciones internas que requieran confidencialidad sin salida a la nube.
- Docencia y experimentación con MoE: permite inspeccionar el comportamiento de un MoE de 560B/25B activos en hardware de escritorio, con la salvedad del tamaño de pesos.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo base Ling-3.3-flash (no específicamente a la cuantización 4-bit, salvo la tabla de divergencia KL):

| Benchmark | Ling-3.2-flash | Ling-3.3-flash |
|---|---:|---:|
| Artificial Analysis Intelligence Index v5.1.1 | 30 | 41 |
| Terminal-Bench-Science 0.1 | 19,1% | 39,0% |
| HLE Diamond | 18,5 | 37,1 |
| AutomationBench-AA | 64,4 | 78,7 |
| GDP.pdf (tareas cumplidas) | 24,8% | 38,0% |
| AA-Omniscience (tasa de alucinación) | 34,7% | 20,8% |
| AA-Omniscience (precisión) | 31,8% | 34,0% |

Rendimiento de la cuantización (divergencia KL frente a FP8):

| Cuantización | Tamaño | KL chat | KL WikiText-2 | KL held-out | KL 32K | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| MLX 3-bit | 257,2 GB | 0,0974 | 0,0926 | 0,0613 | 0,0837 | 90,1% |
| MLX 4-bit | 325,7 GB | 0,0568 | 0,0321 | 0,0261 | 0,0282 | 93,0% |

## Requisitos de hardware

- VRAM/RAM estimada: 325,7 GB de pesos en 4 bits; para contexto de 32K se estima un Mac de 512 GB con el límite wired por defecto.
- GPU recomendadas: Apple Silicon de gama alta (Mac Studio/Pro con 512 GB unificados). No es ejecutable en GPUs NVIDIA con esta librería.
- No cabe en consumer GPU convencionales (RTX 4090, etc.) por el tamaño de pesos.
- Despliegue: `mlx-lm>=0.32.2` con `mlx_lm.server`; requiere `--trust-remote-code`. También descarga vía `hf download`.
- Latencia y throughput: no disponibles. El autor indica que el modelo no se ha ejecutado aún en un Mac.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ling-3.3-flash (FP8, inclusionAI) | 560B totales / 25B activos | 1M tokens | MIT | Hugging Face (566,7 GB) |
| Ling-3.3-flash-MLX-3bit (Xylolabs) | 560B / 25B (3-bit) | 1M (base) | MIT | Hugging Face (257,2 GB) |
| Ling-3.3-flash-MLX-4bit (esta) | 560B / 25B (4-bit) | 1M (base); 32K estimado en Mac 512 GB | MIT | Hugging Face (325,7 GB) |
| Ling-3.2-flash | No disponible | No disponible | MIT | Hugging Face |

La versión 4-bit ofrece una divergencia KL en chat de 0,0568 frente a 0,0974 de la 3-bit, con un tamaño 68,5 GB mayor. No se dispone de modelos comparables de igual escala bajo MLX en la información proporcionada.

## Limitaciones y advertencias

- El modelo no se ha ejecutado en un Mac según el propio autor; el funcionamiento no está verificado.
- La cuantización solo procesa texto; ha perdido las capacidades multimodales (imagen y vídeo) del modelo base.
- Solo soporta inglés y chino.
- Requiere `--trust-remote-code`, lo que implica ejecutar código Python del repositorio durante la carga.
- El tamaño de 325,7 GB hace inviable su uso en la mayoría de equipos; necesita como mínimo un Mac de 512 GB para 32K de contexto.
- Riesgo de alucinación: el modelo base reduce la tasa a 20,8% en AA-Omniscience, pero sigue siendo relevante en aplicaciones sensibles.
- La divergencia KL indica pérdida de precisión frente al FP8 original; el Top-1 es del 93,0%.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio.

## Enlaces

- Cuantización 4-bit: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-4bit
- Cuantización 3-bit: https://huggingface.co/Xylolabs/Ling-3.3-flash-MLX-3bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Organización inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/models/inclusionAI/Ling-3.3-flash
