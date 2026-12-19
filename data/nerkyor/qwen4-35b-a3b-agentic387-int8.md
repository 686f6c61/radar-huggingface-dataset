# nerkyor/Qwen4-35B-A3B-Agentic387-INT8

## Resumen

Qwen4-35B-A3B-Agentic387-INT8 es una cuantización en INT8 (en dos variantes, W8A8 y W8A16) del modelo Qwen4-35B-A3B-Agentic387, un modelo MoE multimodal de tipo image-text-to-text con 56,85 mil millones de parámetros totales almacenados (35B activos en el tronco MoE más 20,48B de embeddings estáticos PLE en la capa 2), publicado por el usuario nerkyor bajo licencia Apache-2.0. El modelo base es un fine-tuning de Qwen4-35B-A3B orientado a razonamiento agéntico y tareas de agente, con soporte de etiquetas think, tool calling y entrada de imágenes.

La relevancia de esta variante INT8 radica en su posicionamiento para hardware Ampere (SM80/SM86: A100 80GB, A800, RTX A6000, RTX 3090), que carece de Tensor Cores FP8 nativos pero dispone de Tensor Cores INT8 de tasa completa y kernels Marlin INT8×BF16. El autor reporta que la variante W8A8 obtiene 698/798 en un protocolo congelado de 798 preguntas (GPQA-Diamond, MMLU-Pro y LiveCodeBench), superando a la variante W8A16 (687/798) y situándose al 99,7% de paridad con la versión estática Block128-FP8. El repositorio ocupa 127,4 GB y está orientado a despliegue con SGLang y vLLM mediante compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP y PLE estático en capa 2 |
| Parametros totales | 56,85B almacenados (35B tronco MoE activo/ruteado + 20,48B PLE estático) |
| Parametros activos | 3B (según nomenclatura A3B del modelo) |
| Longitud de contexto | 102.400 tokens (ventana usada en la evaluación del autor) |
| Tipos de cuantizacion | INT8 W8A8 y INT8 W8A16 (Marlin), con PLE en 16 bits |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer de mezcla de expertos (MoE) con 56,85B de parámetros totales almacenados, de los cuales 35B corresponden al tronco MoE activo/ruteado y 20,48B a un módulo PLE (probablemente positional/layer embedding) estático en la capa 2. Incluye decodificación especulativa nativa mediante MTP (Multi-Token Prediction) con K=1, que el autor emplea en las evaluaciones con SGLang. La variante INT8 mantiene el PLE en 16 bits BF16 para preservar precisión, mientras que el tronco MoE se cuantiza a INT8 en dos esquemas: W8A8 (activaciones y pesos en INT8, con acumulación INT32/FP32 exacta) y W8A16 (pesos INT8 con activaciones BF16 mediante kernels Marlin).

El autor documenta un hallazgo empírico relevante: W8A8 supera a W8A16 en las tres suites de evaluación (+3 GPQA, +5 MMLU, +3 LCB) porque W8A8 acumula productos internos en INT32 exacto (IMMA) y FP32 (Triton int8_w8a8 MoE) con escalas float32 en el epílogo, mientras que Marlin WNA16 requiere convertir las escalas de canal de 256 expertos de FP32 a BF16 (de 23 a 7 bits de mantisa) y usa reducciones atómicas BF16 split-K, lo que introduce deriva residual acumulada en 40 capas y más de 35K tokens de razonamiento (11 truncamientos a 94K en W8A16 frente a 6 en W8A8). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tuning Agentic387.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con modo de razonamiento extendido (etiquetas think) y `reasoning_effort=xhigh` en la evaluación.
- Entrada multimodal image-text-to-text: el pipeline declarado es image-text-to-text.
- Soporte de tool calling y function calling, orientado a flujos agénticos.
- Capacidades de código y matemáticas, evaluadas mediante LiveCodeBench (100 preguntas) y MMLU-Pro (500 preguntas).
- Decodificación especulativa nativa mediante MTP K=1, compatible con SGLang.
- Capacidades multilingües limitadas a inglés y chino (en, zh).
- Compatibilidad con endpoints y despliegue en SGLang y vLLM mediante compressed-tensors y kernels Marlin.

## Casos de uso

- Razonamiento científico y técnico de alta precisión: el modelo obtiene 85,86% en GPQA-Diamond (170/198) en W8A8, lo que lo hace adecuado para asistentes de investigación que requieren razonamiento profundo con hasta 21K tokens de cadena de pensamiento (P90 de 21.332 tokens en GPQA).
- Agentes autónomos con tool calling: el fine-tuning Agentic387 y el soporte de function calling permiten integrar el modelo en pipelines de agentes que ejecutan herramientas externas y requieren planificación multi-paso con contexto de hasta 102.400 tokens.
- Generación y revisión de código en producción: con 78% en LiveCodeBench (78/100) en W8A8 y soporte de MTP para throughput alto (hasta 2.946,7 tok/s a C=64), es viable para asistentes de código integrados en CI/CD que necesitan razonamiento sobre fragmentos largos (P90 de 37.360 tokens en LCB).
- Atención al cliente y análisis documental multimodal: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o diagramas junto con texto en conversaciones multi-turno con ventana de 102.400 tokens.
- Despliegue en infraestructura Ampere existente: la cuantización INT8 con kernels Marlin está diseñada específicamente para A100 80GB, A800, RTX A6000 y configuraciones 2×RTX 3090, permitiendo servir el modelo en flotas sin Tensor Cores FP8.
- Evaluación comparativa y benchmarking interno: el repositorio incluye curvas de throughput y resúmenes de la evaluación de 798 preguntas en el directorio `evaluation/`, útil para equipos que necesitan reproducir el protocolo congelado (seed=20260519) y comparar variantes de cuantización.
- Procesamiento de consultas en chino e inglés: los dos idiomas soportados cubren casos de atención bilingüe o análisis de documentación técnica en ambos idiomas.

## Benchmarks y rendimiento

Protocolo congelado de 798 preguntas (GPQA-Diamond 198 + MMLU-Pro 500 + LiveCodeBench 100), contexto de 102.400 tokens, generación máxima de 94.208 tokens, `reasoning_effort=xhigh`, seed=20260519, SGLang con MTP K=1:

| Modelo / Cuantización | GPQA-Diamond (198) | MMLU-Pro (500) | LiveCodeBench (100) | Total (798) | Media macro 3 suites | Decode TPS C=1 → C=64 |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B Base oficial (FP8 dinámico) | 168/198 (84,85%) | 443/500 (88,60%) | 80/100 (80,00%) | 691/798 (86,59%) | 84,48% | — |
| Agentic387 FP8 dinámico | 176/198 (88,89%) | 453/500 (90,60%) | 82/100 (82,00%) | 711/798 (89,10%) | 87,16% | 248,2 → 3.412+ tok/s |
| Agentic387 Block128-FP8 estático | 172/198 (86,87%) | 448/500 (89,60%) | 80/100 (80,00%) | 700/798 (87,72%) | 85,49% | 253,8 → 3.520+ tok/s |
| Agentic387-INT8 W8A8 (este repo) | 170/198 (85,86%) | 450/500 (90,00%) | 78/100 (78,00%) | 698/798 (87,47%) | 84,62% | 213,6 → 2.946,7 tok/s |
| Agentic387-INT8 W8A16 (este repo) | 167/198 (84,34%) | 445/500 (89,00%) | 75/100 (75,00%) | 687/798 (86,09%) | 82,78% | 222,8 → 3.067,5 tok/s |

Distribución de longitud de tokens de razonamiento (P50 / P70 / P90 y truncamientos a 94K):

| Suite | FP8 dinámico | INT8 W8A8 + MTP | INT8 W8A16 + MTP |
|---|---|---|---|
| GPQA-Diamond (198) | 1.124 / 5.193 / 25.567 | 866 / 3.810 / 21.332 (trunc 2) | 1.006 / 3.442 / 19.398 (trunc 4) |
| MMLU-Pro (500) | 66 / 142 / 513 | 51 / 142 / 470 (trunc 0) | 59 / 145 / 617 (trunc 0) |
| LiveCodeBench (100) | 2.011 / 9.925 / 48.978 | 1.526 / 6.879 / 37.360 (trunc 4) | 1.012 / 6.853 / 35.724 (trunc 7) |

## Requisitos de hardware

- VRAM estimada: el repositorio completo pesa 127,4 GB; la variante W8A8 o W8A16 individual debe caber en torno a 60-70 GB de VRAM para los pesos cuantizados a INT8 (56,85B parámetros a ~8 bits más PLE en 16 bits), aunque el dato exacto de VRAM por variante no está disponible en la información proporcionada.
- GPU objetivo del autor: Ampere SM80/SM86 sin Tensor Cores FP8, es decir A100 80GB, A800 80GB, RTX A6000 48GB y configuraciones 2×RTX 3090 24GB.
- No cabe en una GPU consumer individual de 24 GB (RTX 3090/4090) sin repartir el modelo entre varias tarjetas o recurrir a cuantizaciones más agresivas (GGUF de la repo principal).
- Opciones de despliegue: SGLang con `w8a8_int8` (W8A8) o Marlin `INT8×BF16` (W8A16) y MTP K=1; vLLM con compressed-tensors; también compatible con transformers.
- Latencia y throughput: 213,6 tok/s a C=1 y 2.946,7 tok/s a C=64 para W8A8; 222,8 tok/s a C=1 y 3.067,5 tok/s a C=64 para W8A16 (single-GPU, SGLang con MTP K=1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Total 798 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Base oficial (FP8 dinámico) | 56,85B totales / 3B activos | 102.400 | 691/798 (86,59%) | no disponible | SGLang, FP8 |
| Agentic387 FP8 dinámico | 56,85B totales / 3B activos | 102.400 | 711/798 (89,10%) | Apache-2.0 | Hugging Face, ModelScope |
| Agentic387 Block128-FP8 estático | 56,85B totales / 3B activos | 102.400 | 700/798 (87,72%) | Apache-2.0 | Hugging Face, ModelScope |
| Agentic387-INT8 W8A8 (este repo) | 56,85B totales / 3B activos | 102.400 | 698/798 (87,47%) | Apache-2.0 | Hugging Face, ModelScope |
| Agentic387-INT8 W8A16 (este repo) | 56,85B totales / 3B activos | 102.400 | 687/798 (86,09%) | Apache-2.0 | Hugging Face, ModelScope |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; el modo de razonamiento extendido con cadenas de hasta 37K-49K tokens (P90 en LiveCodeBench) incrementa el coste y puede agotar el límite de 94.208 tokens de generación (se registran truncamientos en GPQA y LCB).
- La variante W8A16 presenta más truncamientos a 94K (11 frente a 6 en W8A8) y menor precisión (687/798 frente a 698/798); el autor recomienda W8A8 para priorizar precisión y W8A16 para priorizar throughput.
- El repositorio ocupa 127,4 GB, lo que exige almacenamiento y ancho de banda considerables; no cabe en GPU consumer individual de 24 GB.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el fine-tuning Agentic387 deben verificarse individualmente para confirmar compatibilidad de licencias en producción.
- El modelo está publicado por un autor individual (nerkyor) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria independiente de los benchmarks reportados.
- El protocolo de evaluación es propio del autor (798 preguntas, seed fijo, SGLang con MTP K=1); los resultados pueden no ser directamente comparables con evaluaciones estándar de terceros.
- El pipeline image-text-to-text sugiere capacidades de visión, pero no se detallan en la información disponible los benchmarks multimodales ni las limitaciones específicas de la entrada de imagen.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387-INT8
- Hugging Face (repo principal): https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
- ModelScope (repo principal): https://modelscope.cn/models/Merkyor/Qwen4-35B-A3B-Agentic387
- ModelScope (repo INT8): https://modelscope.cn/models/Merkyor/Qwen4-35B-A3B-Agentic387-INT8
