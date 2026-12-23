# Xylolabs/Pine-1-MLX-8bit

## Resumen

Pine-1-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo multimodal Pine-1-Preview, desarrollada por Xylolabs. Pine-1-Preview es un modelo MoE de 35B de parámetros totales con 3B activos (35B-A3B), afinado a partir de Qwen4-35B-A3B para razonamiento, programación y uso de herramientas, con soporte adicional de coreano. Esta variante está empaquetada específicamente para Apple Silicon mediante MLX y conserva el codificador de visión en BF16 sin pérdida, las tablas n-gram PLE y un drafter MTP nativo para decodificación especulativa.

El modelo resuelve el problema de ejecutar un MoE multimodal de 35B en hardware Apple con memoria unificada limitada: el checkpoint cuantizado ocupa 61,15 GB frente al tamaño del modelo base en BF16, y ofrece mecanismos de offload SSD para las tablas PLE cuando el checkpoint supera el 70 % de la memoria unificada. Es relevante ahora porque combina cuantización con preservación de precisión (KL de 0,021 en WikiText-2 y 93,76 % de acuerdo top-1 frente a BF16), soporte multimodal y decodificación especulativa integrada en un único repositorio listo para `mlx-lm` y `oMLX`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 40 capas Gated DeltaNet + Sparse Attention, 256 expertos, encoder de visión, MTP nativo |
| Parametros totales | 35B (modelo base Pine-1-Preview) |
| Parametros activos | 3B (35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con group_size=64 y OBS (routed experts, atención densa, DeltaNet, shared experts, tablas PLE, embeddings y lm_head); normas, routers, tensores de control y visión en BF16/FP32 |
| Idiomas soportados | no disponible en la model card de la cuantización; el modelo base menciona soporte de coreano además de inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con `model-vision.safetensors`, `model-mtp.safetensors` y shards `shards.0..127` |

## Arquitectura y entrenamiento

Pine-1-Preview es un MoE multimodal de 35B de parámetros totales y 3B activos, afinado desde Qwen4-35B-A3B. Su arquitectura combina 40 capas híbridas de Gated DeltaNet y Sparse Attention, 256 expertos enrutados y una tabla n-gram PLE de 20B de parámetros. Incluye un encoder de visión y un drafter MTP (multi-token prediction) nativo entrenado de 31 tensores, empaquetado en este repositorio en layout affine 8-bit de oMLX (`model-mtp.safetensors`, 912,9 MB, 76 tensores). El encoder de visión se conserva íntegro en BF16 (`model-vision.safetensors`, 893,2 MB, 333 tensores).

La cuantización se realizó con OBS sobre los pesos del modelo base (`bd1102e0ff9f1270dd4465a753223bed6655dea4`), dejando en BF16/FP32 las normas, routers, tensores de control y pesos de visión. La model card reporta métricas de fidelidad frente a BF16 medidas en `mlx-lm` sobre WikiText-2, chat y texto reservado. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el afinado del modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Programación: generación de código y resolución de problemas de código (LiveCodeBench v6, HumanEval+).
- Matemáticas: resolución de problemas de competición (AIME 2026).
- Capacidades multimodales de visión: el encoder de visión se incluye en el repositorio, aunque requiere `oMLX >= 0.8.6rc1` para su uso.
- Uso de herramientas y automatización: evaluado en AutomationBench (Zapier 60Q).
- Decodificación especulativa mediante drafter MTP nativo (Lightning MTP en oMLX).
- Soporte multilingüe con énfasis en coreano (CLIcK, KMMLU-Pro, KoBALT) y control de fuga CJK (KoBALT-700 CJK Leak).
- Etiquetas think para modo de razonamiento según la model card del modelo base.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX 8-bit permite ejecutar un MoE de 35B en equipos con memoria unificada amplia, con offload SSD de las tablas PLE cuando el checkpoint supera el 70 % de la memoria disponible.
- Asistentes de programación en local: el modelo obtiene 78,7 % en HumanEval+ y 57,7 % en LiveCodeBench v6, y puede integrarse en flujos de autocompletado y revisión de código ejecutados íntegramente en el portátil.
- Automatización de tareas con herramientas: con 26,7 % en AutomationBench (Zapier 60Q), es adecuado para prototipos de agentes que encadenan llamadas a APIs en entornos controlados.
- Atención al cliente en coreano: los resultados en CLIcK (79,8 %), KMMLU-Pro (70,2 %) y KoBALT (55,1 %) lo hacen utilizable en despliegues orientados a usuarios coreanohablantes.
- Análisis de documentos con imágenes: el encoder de visión en BF16 permite tareas de pregunta-respuesta sobre capturas y documentos escaneados usando oMLX.
- Aceleración de inferencia interactiva: el drafter MTP incluido permite decodificación especulativa para reducir la latencia en generación de texto largo.
- Evaluación y experimentación en investigación: la licencia Apache 2.0 y la disponibilidad de métricas de fidelidad frente a BF16 facilitan reproducir experimentos de cuantización y comparar configuraciones.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16 (medidas en `mlx-lm`):

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 61,15 GB |
| WikiText-2 KL | 0,021141 |
| WikiText-2 top-1 | 93,76 % |
| Chat KL | 0,027666 |
| Held-out KL | 0,020919 |
| Held-out top-1 | 94,16 % |
| 7-Q check | 7/7 |

Benchmarks del modelo base Pine-1-Preview (la model card advierte de correcciones de puntuación en HumanEval+, BFCL, HLE y MBPP+ de hasta 12,2, 3,6, 2,0 y 0,5 puntos por errores de evaluación):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3 % / 86,4 % | 90,0 % / 86,9 % | 93,3 % / 80,3 % | 93,3 % / 85,1 % |
| MMLU-Pro / SuperGPQA | 83,6 % / 64,8 % | 82,7 % / 59,8 % | 80,4 % / 59,8 % | 84,6 % / 66,5 % |
| LiveCodeBench v6 / HumanEval+ | 57,7 % / 78,7 % | 66,3 % / 80,5 % | 55,4 % / 78,7 % | 56,6 % / 91,8 % |
| IFEval (EN) / IFBench | 90,4 % / 50,9 % | 96,3 % / 86,9 % | 86,7 % / 81,1 % | 89,6 % / 45,9 % |
| CLIcK / KMMLU-Pro / KoBALT | 79,8 % / 70,2 % / 55,1 % | 90,8 % / 75,6 % / 65,4 % | 84,9 % / 72,5 % / 58,9 % | 82,7 % / 72,2 % / 60,1 % |
| AutomationBench (Zapier 60Q) | 26,7 % | 13,3 % | 1,7 % | 46,7 % |
| KoBALT-700 CJK Leak (menor es mejor) | 8,7 % | 13,7 % | 28,1 % | 59,4 % |

En el examen CSAT 2027 (preguntas de texto, sobre 352,5 puntos): Solar 327,7; Mi:dm 303,7; Qwen4 296,6; Pine-1-Preview 283,2.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 61 GB para el checkpoint en 8-bit; en Macs donde el checkpoint supera el 70 % de la memoria unificada se recomienda activar `qwen4_ple_ssd_offload` para descargar las tablas PLE a SSD.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (el formato MLX no está pensado para GPUs NVIDIA).
- GPU consumer: no aplica en el sentido habitual; el despliegue es sobre chips Apple M-series. No hay datos de ejecución en RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: `mlx-lm >= 0.32.3` con soporte Qwen4 para inferencia de texto; `oMLX >= 0.8.6rc1` para visión multimodal, offload SSD de PLE y decodificación especulativa Lightning MTP (`mtp_enabled = true`).
- Requisito de librería: `mlx >= 0.32.5`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pine-1-MLX-8bit | 35B-A3B | no disponible | Apache 2.0 | Hugging Face (MLX) | Cuantización 8-bit de Pine-1-Preview para Apple Silicon |
| Pine-1-Preview | 35B-A3B | no disponible | Apache 2.0 | Hugging Face | Modelo base multimodal en BF16 |
| Qwen4-35B-A3B | 35B-A3B | no disponible | no disponible | Hugging Face | Modelo origen del afinado; mejor HumanEval+ (91,8 %) y AutomationBench (46,7 %) |
| Solar Mini 4.5 | 34B-A3B | no disponible | no disponible | no disponible | Mejor en AIME 2026, IFEval, IFBench y pruebas en coreano |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | no disponible | no disponible | Mayor tamaño; mejor AIME 2026 (93,3 %) |

## Limitaciones y advertencias

- El modelo es una cuantización: introduce divergencia respecto a BF16 (KL de 0,021 en WikiText-2 y 0,028 en chat), por lo que puede degradar tareas sensibles a precisión numérica.
- La model card del modelo base reconoce errores de evaluación en HumanEval+, BFCL, HLE y MBPP+ de hasta 12,2, 3,6, 2,0 y 0,5 puntos, y posibles errores en LiveCodeBench; las comparativas deben tomarse con cautela.
- El soporte multimodal de visión requiere `oMLX >= 0.8.6rc1`; con `mlx-lm` solo se dispone de inferencia de texto.
- La cuantización está orientada exclusivamente a Apple Silicon (MLX); no es directamente utilizable en GPUs NVIDIA ni en despliegues con vLLM o TGI.
- El checkpoint de 61 GB exige equipos con memoria unificada muy amplia; en configuraciones ajustadas es necesario el offload SSD de PLE, con impacto en latencia.
- La model card de la cuantización no declara la lista de idiomas soportados; la información sobre coreano proviene del modelo base.
- No se dispone de datos sobre sesgos, tasa de alucinación ni longitud de contexto máxima en la información proporcionada.
- Aunque la licencia es Apache 2.0, conviene revisar el archivo NOTICE por las atribuciones del modelo base y de Qwen4-35B-A3B antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo origen del afinado: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-preview-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de Xylolabs: https://xylolabs.com/en/
