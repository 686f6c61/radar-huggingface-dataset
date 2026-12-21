# Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-4bit es una cuantización en 4 bits para el framework MLX del modelo multimodal DeepSeek-V4.1-Flash-1214, publicada por Xylolabs. El modelo base, desarrollado por DeepSeek AI, es una versión mejorada de DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017, con arquitectura de mezcla de expertos (MoE) y capacidad de procesamiento de imagen y texto, orientada a tareas de razonamiento, agentes y programación.

Esta cuantización reduce el checkpoint original de 510,30 GB a 432,03 GB en 48 shards, manteniendo los pesos de los expertos enrutados, las proyecciones densas y los pesos MTP en precisión MXFP4/MXFP8 sin pérdida, mientras que las tablas Engram usan cuantización afín de 4 bits con `group_size=32`. Está pensada para ejecutarse en hardware Apple Silicon mediante la librería oMLX, que soporta la arquitectura `deepseek_v41` y MTP.

El modelo es relevante porque permite ejecutar un modelo de 129.060.546.354 parámetros en equipos con memoria unificada de Apple, algo inviable con el checkpoint original en BF16, manteniendo una calidad muy cercana al original (KL medio de 0,0497 y 92,72 % de acuerdo top-1 en las evaluaciones publicadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con arquitectura `deepseek_v41`, capas Engram y MTP (multi-token prediction) |
| Parametros totales | 129.060.546.354 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX): expertos enrutados, proyecciones densas y MTP en MXFP4/MXFP8; `attn.wo_a`, visión y normas en BF16; tablas Engram en 4 bits afín (`group_size=32`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato oMLX (`omlx_deepseek_v41` v1), 48 shards, 432,03 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con capas Engram y pesos de predicción multi-token (MTP), según se desprende de la descripción de la cuantización. La model card indica que los expertos enrutados del backbone, las proyecciones densas y los pesos MTP se mantienen en precisión MXFP4/MXFP8 del checkpoint original, mientras que `attn.wo_a`, el módulo de visión y las normas se conservan en BF16. Las tablas Engram se cuantizan a 4 bits con `group_size=32`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del modelo base menciona que esta versión (1214) aborda sistemáticamente limitaciones de versiones anteriores (V4.1-Flash y V4.1-Flash-1017), pero no detalla los cambios técnicos concretos. La cuantización fue realizada por Xylolabs (Copyright 2026 Jiyong Youn y Xylolabs Inc.) y requiere la librería oMLX 0.8.6rc2 o superior con soporte para `deepseek_v41` y MTP activado.

## Capacidades

- Generación de texto y conversación multi-turno.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que implica capacidades de visión.
- Razonamiento y resolución de problemas matemáticos y científicos (evaluado en THU-ResearchMath y Terminal-Bench Science).
- Programación y tareas de agente de código (evaluado en Terminal-Bench, SWE-sweep y OSWorld).
- Uso de agentes y razonamiento multi-paso, con soporte para entornos de escritorio y terminal (OSWorld, Terminal-Bench).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento: la evaluación menciona 40 prompts greedy, de los cuales 7 son de razonamiento, lo que sugiere soporte de modo de razonamiento o etiquetas think.
- Predicción multi-token (MTP) para acelerar la decodificación.

## Casos de uso

- Agentes de programación autónomos: el modelo obtiene 61,1 en Terminal-Bench 4.1 y 13,1 en SWE-sweep, por lo que es adecuado para agentes que resuelven tareas de terminal y parches de código en entornos controlados, integrándose en pipelines de CI/CD mediante tool calling.
- Automatización de tareas de escritorio: con 83,3 en OSWorld V2.1, puede operar interfaces gráficas y flujos de trabajo de escritorio en un Mac con Apple Silicon, usando la cuantización MLX para ejecución local.
- Asistente de investigación matemática y científica: con 65,7 en THU-ResearchMath y 46,5 en Terminal-Bench Science 0.1, es útil para exploración de problemas matemáticos y experimentos científicos asistidos por agente.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas y documentos escaneados en flujos de atención al cliente o revisión documental.
- Desarrollo local en Apple Silicon: gracias a la cuantización 4 bits MLX (432 GB en 48 shards), equipos con memoria unificada elevada (Mac Studio con 512 GB o superior) pueden ejecutar el modelo sin depender de GPUs NVIDIA.
- Evaluación comparativa de cuantizaciones: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, lo que permite a investigadores medir el impacto de la cuantización frente al checkpoint original en WikiText-2, chat y texto held-out.
- Prototipado de asistentes conversacionales con razonamiento: el modo de razonamiento (7 de 40 prompts de evaluación) permite construir asistentes que explican su cadena de pensamiento en tareas complejas.

## Benchmarks y rendimiento

Evaluación de la cuantización frente al checkpoint original (2x NVIDIA H200, PyTorch 2.15.0+cu132, 8.176 tokens por split, 40 prompts greedy):

| Split | KL vs original | Acuerdo top-1 | Perplejidad | PPL original |
|---|---|---|---|---|
| WikiText-2 | 0,065227 | 92,41 % | 3,1926 | 3,1291 |
| Chat | 0,032442 | 93,71 % | 6,4191 | 6,4227 |
| Held-out | 0,051416 | 92,04 % | 8,1653 | 8,1447 |
| Media | 0,049695 | 92,72 % | - | - |

Verificación de respuestas greedy: 40/40.

Benchmarks del modelo base DeepSeek-V4.1-Flash-1214 frente a modelos comparables (según la model card del modelo base):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---|---|---|---|---|---|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | 13,1 | 4,9 | 3,9 | 2,9 | 11,6 | 10,1 |
| OSWorld V2.1 | 83,3 | 74,9 | 80,0 | 79,6 | 75,5 | 87,2 |
| THU-ResearchMath | 65,7 | 42,7 | 44,3 | 53,9 | 86,2 | 81,3 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 432,03 GB en 48 shards; se necesita memoria unificada de al menos ~432 GB para cargar los pesos en 4 bits, más overhead de contexto y activaciones.
- GPU recomendadas: no aplica para MLX (solo Apple Silicon). La evaluación de la cuantización se realizó en 2x NVIDIA H200 con PyTorch, pero la ejecución del checkpoint MLX requiere Apple Silicon.
- Cabe en GPU de consumo: no. El tamaño (432 GB) supera la VRAM de cualquier GPU de consumo (RTX 4090 con 24 GB, etc.). En Apple Silicon, requiere configuraciones de memoria unificada muy alta (Mac Studio con 512 GB o superior).
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2+ o HEAD con soporte `deepseek_v41` y MTP activado. No es compatible con `mlx-lm` estándar (sin capas Engram) ni con `mlx-vlm` (layout de hiperconexión diferente). Existen otras cuantizaciones de Xylolabs en GGUF, NVFP4 y MLX-3bit para otros entornos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-4bit (esta ficha) | 129.060.546.354 | no disponible | MIT | Hugging Face (Xylolabs) | Cuantización 4 bits MLX, 432 GB, solo Apple Silicon con oMLX |
| DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) | Checkpoint original 510,30 GB, precisión MXFP4/MXFP8 |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | MIT | Hugging Face (deepseek-ai) | Versión anterior; peor rendimiento en Terminal-Bench (39,2 vs 61,1) |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible | Comparado en benchmarks del modelo base |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | Comparado en benchmarks del modelo base |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio de 0,0497 y 92,72 % de acuerdo top-1 frente al original; la perplejidad en WikiText-2 sube de 3,1291 a 3,1926.
- Requiere oMLX 0.8.6rc2+ o HEAD; no funciona con `mlx-lm` ni `mlx-vlm` estándar, lo que limita la portabilidad.
- Solo ejecutable en Apple Silicon con memoria unificada muy elevada (~432 GB), lo que excluye la mayoría de equipos de consumo.
- El modelo base todavía queda por detrás de modelos propietarios líderes en varios benchmarks (por ejemplo, THU-ResearchMath: 65,7 frente a 86,2 de GPT 6.2 Sol).
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia MIT: permite uso comercial, pero el empaquetado de la cuantización tiene copyright de Jiyong Youn y Xylolabs Inc.; revisar `LICENSE` y `NOTICE` del repo.
- La model card del modelo base está truncada en la información proporcionada, por lo que faltan detalles sobre entrenamiento y evaluación completos.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Cuantización GGUF: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Cuantización NVFP4: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-NVFP4
- Cuantización MLX-3bit: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-3bit
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-mlx-4bit/
- Repositorio oMLX: https://github.com/jundot/omlx
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-MLX-4bit/blob/main/accuracy-by-size.csv
- Página de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Hugging Face de DeepSeek AI: https://huggingface.co/deepseek-ai
- Twitter de DeepSeek: https://twitter.com/deepseek_ai
