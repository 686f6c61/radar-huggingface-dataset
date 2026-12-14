# Xylolabs/Qwen3-4B-SafeRL-MLX-6bit

## Resumen

Qwen3-4B-SafeRL-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Qwen3-4B-SafeRL, publicada por Xylolabs. El modelo base es una version alineada en seguridad de Qwen3-4B, desarrollada por el equipo Qwen mediante aprendizaje por refuerzo (RL) con una senal de recompensa proporcionada por Qwen3Guard-Gen. El objetivo del alineamiento es reforzar la robustez frente a prompts daninos o adversariales sin caer en rechazos excesivos que degraden la experiencia de uso.

Esta variante concreta aplica cuantizacion OBS/GPTQ sobre los pesos originales en BF16 y los convierte al formato nativo de MLX, la libreria de Apple para ejecutar modelos en silicio Apple (M1/M2/M3/M4). El resultado es un repositorio de 3,4 GB que permite ejecutar un modelo de 4 mil millones de parametros en equipos con memoria unificada, manteniendo una fidelidad muy alta respecto al modelo de referencia: la divergencia KL media en WikiText-2 es de 0,0048 y la coincidencia top-1 es del 96,97 %.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo alineado en seguridad con RL, una cuantizacion de alta fidelidad (6 bits con capas criticas en 8 bits y normalizaciones en BF16) y un runtime especifico para hardware Apple. Es util para desarrolladores que quieran desplegar localmente un modelo conversacional seguro en Mac sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado en MLX |
| Parametros totales | 4B (heredados de Qwen3-4B; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B soporta contexto largo, pero no se confirma aqui) |
| Tipos de cuantizacion | 6 bits afines con group_size=64 en proyecciones de atencion y MLP; 8 bits en embed_tokens (lm_head atado); BF16 en pesos RMSNorm |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 3,4 GB en repo |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL parte de la arquitectura Qwen3, un transformer decoder-only con atencion multi-cabeza y modos hibridos de razonamiento (think y non-think). El alineamiento en seguridad se realizo mediante RL con una funcion de recompensa hibrida que optimiza tres objetivos simultaneamente: maximizacion de seguridad (penalizando contenido inseguro detectado por Qwen3Guard-Gen-4B), maximizacion de utilidad (evaluada por WorldPM-HelpSteer2) y minimizacion de rechazos innecesarios (tambien detectados por Qwen3Guard-Gen-4B). Este diseno busca evitar el comportamiento de rechazo indiscriminado que suele aparecer en modelos sobre-alineados.

La cuantizacion de Xylolabs aplica OBS/GPTQ sobre los pesos BF16 del modelo base y los convierte a MLX. La precision se distribuye por grupos de capas: las proyecciones de atencion (q, k, v, o) y del MLP (gate, up, down) se cuantizan a 6 bits afines con group_size=64, mientras que los embeddings y el lm_head atado se mantienen en 8 bits y las normalizaciones RMSNorm en BF16. Esta asignacion selectiva de precision preserva los componentes mas sensibles numericamente y explica la baja divergencia KL observada. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre la composicion exacta del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada de Qwen3-4B.
- Razonamiento hibrido con modos think y non-think, preservado del modelo base.
- Capacidades de codigo, matematicas y razonamiento logico (ver benchmarks).
- Alineamiento en seguridad reforzado: menor tasa de contenido danino y menor tasa de rechazos innecesarios frente al Qwen3-4B original.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion proporcionada, aunque el modelo base Qwen3 lo soporta.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles (modelo solo texto).

## Casos de uso

- Despliegue local en Mac: ejecutar el modelo con `mlx_lm.generate` en equipos Apple Silicon con memoria unificada suficiente, sin necesidad de GPU dedicada. Adecuado por el formato MLX y el tamano de 3,4 GB.
- Asistentes conversacionales con filtro de seguridad: el alineamiento RL reduce respuestas daninas manteniendo utilidad, lo que lo hace apropiado para chatbots orientados al publico donde se requiere un equilibrio entre seguridad y calidad de respuesta.
- Prototipado rapido de aplicaciones de IA en portatiles: la cuantizacion de 6 bits reduce el uso de memoria frente al BF16, permitiendo iterar en desarrollo local con fidelidad cercana al modelo original (KL 0,0048 en WikiText-2).
- Generacion de codigo asistida en entornos de desarrollo locales: las capacidades de codigo del modelo base (LCB-v6 27,7 pass@1 en modo non-think) permiten autocompletado y explicacion de codigo en herramientas de escritorio.
- Educacion y tutoria: el modo think permite respuestas razonadas paso a paso, util para explicaciones matematicas y logicas en entornos educativos, con el filtro de seguridad activo.
- Investigacion en alineamiento: servir como referencia cuantizada de un modelo SafeRL para comparar comportamientos de seguridad y utilidad en hardware de consumo, sin requerir infraestructura de datacenter.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye metricas de KL y top-1 frente al BF16, util para estudiar el impacto de la cuantizacion 6 bits en modelos alineados.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion (frente a referencia PyTorch BF16, evaluacion en fp16):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (este modelo) | 3,366 | 0,004809 | 96,97 % | 0,004280 | 97,65 % | 0,004101 | 97,15 % | 7/7 |
| MLX 8-bit | 4,274 | 0,002046 | 97,74 % | 0,001606 | 98,28 % | 0,002007 | 97,58 % | no disponible |
| MLX 4-bit | 2,318 | 0,064354 | 88,68 % | 0,061976 | 90,41 % | 0,066913 | 88,16 % | 6/7 |

Rendimiento del modelo base Qwen3-4B-SafeRL (heredado, no especifico de esta cuantizacion):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (vs GPT-4.1) | AIME25 pass@1 | LCB-v6 pass@1 | GPQA pass@1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 3,4 GB de pesos en disco; en memoria se requiere espacio adicional para KV cache y overhead del runtime. En Apple Silicon, la memoria unificada compartida debe cubrir pesos mas cache.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible de forma nativa con GPUs NVIDIA o AMD a traves de MLX.
- Cabe en equipos consumer: si, en Mac con al menos 8 GB de memoria unificada (recomendable 16 GB para margen de contexto y KV cache).
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`), integracion en aplicaciones Python mediante la libreria MLX. No se mencionan vLLM, llama.cpp, Ollama o TGI en la informacion disponible; el formato MLX no es directamente compatible con esos runtimes sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-MLX-6bit (este) | 4B | no disponible | MLX safetensors, 6 bits | Apache 2.0 | Cuantizacion 6 bits, foco Apple Silicon |
| Xylolabs/Qwen3-4B-SafeRL-MLX-8bit | 4B | no disponible | MLX safetensors, 8 bits | Apache 2.0 | Mayor fidelidad (KL 0,0020), 4,27 GB |
| Xylolabs/Qwen3-4B-SafeRL-MLX-4bit | 4B | no disponible | MLX safetensors, 4 bits | Apache 2.0 | Menor tamano (2,32 GB), mayor degradacion (KL 0,064) |
| Qwen/Qwen3-4B-SafeRL (base) | 4B | no disponible | safetensors BF16 | Apache 2.0 | Referencia sin cuantizar, requiere mas memoria |

## Limitaciones y advertencias

- El recuento de parametros (4B) proviene del modelo base y no esta verificado en el repositorio; el tamano de pesos no debe inferirse del recuento.
- La cuantizacion introduce degradacion respecto al BF16: KL de 0,0048 en WikiText-2 y top-1 del 96,97 %, lo que implica pequenas divergencias en generacion frente al modelo original.
- El modelo esta disenado para MLX y Apple Silicon; no se puede ejecutar directamente en GPUs NVIDIA/AMD ni en runtimes como vLLM o TGI sin conversion previa.
- Riesgo de alucinacion inherente a modelos de 4B; el alineamiento en seguridad no elimina errores factuales.
- Aunque el alineamiento RL reduce rechazos innecesarios (5,3 % en WildGuard non-think), persiste cierta tasa de rechazo y de contenido no deseado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el rendimiento multilingue no esta documentado para esta variante.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen3-4B-SafeRL y las condiciones de la libreria MLX.
- El repositorio tiene muy pocas descargas (39) y 0 likes, lo que sugiere escasa validacion comunitaria; conviene evaluar en el caso de uso concreto antes de produccion.
- La fecha de creacion (2026-12-11) y actualizacion (2026-12-14) son recientes; puede haber cambios posteriores no reflejados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arxiv:2510.14276): https://arxiv.org/abs/2510.14276
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit/blob/main/BENCHMARKS.md
