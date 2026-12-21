# tahamajs/llava-qwen-0.5b-split-head-hybrid-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-split-head-hybrid-scienceqa` es un checkpoint experimental de un modelo vision-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro de su proyecto NeuralOps ("Multimodal Attention Surgery Zoo"). El modelo no es un entrenamiento completo desde cero, sino una intervención quirúrgica sobre la arquitectura de atención: se sustituye el mecanismo de self-attention cuadrático en 18 de las 24 capas del decodificador Qwen2 por un operador híbrido denominado `SplitHeadHybridAttention` (AEGIS-Attention V5), manteniendo 6 capas de anclaje cuadráticas en los índices [3, 7, 11, 15, 19, 23].

El objetivo del repositorio es evaluar el impacto de esta cirugía de atención combinada con destilación de conocimiento (knowledge distillation) sobre una tarea concreta de razonamiento visual STEM: ScienceQA (subconjunto con imágenes, split de validación). El resultado declarado por el autor es una precisión del 43,75 % y una perplejidad de 3,23, frente a un baseline docente (teacher) de 63,75 % y PPL 2,45.

Es relevante ahora porque ejemplifica una línea de investigación de compresión y eficiencia en VLMs pequeños (0,5B de parámetros) mediante operadores de atención híbridos, con un artefacto de pesos de solo 91,93 MB (frente a 1,66 GB del modelo base completo, una reducción del 94,6 %). El modelo está orientado exclusivamente a inglés y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con self-attention sustituida por `SplitHeadHybridAttention` en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de ~0,5B. El artefacto serializado contiene 372 tensores y 91,93 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, solo pesos de atención modificados) + `surgical_manifest.json` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim 64. La intervención quirúrgica reemplaza la self-attention estándar en 18 de las 24 capas por `SplitHeadHybridAttention` (familia `hybrid`, esquema `hybrid_3_1`), dejando 6 capas cuadráticas como anclaje en los índices [3, 7, 11, 15, 19, 23]. Los componentes congelados y excluidos del guardado son la torre de visión SigLIP completa, el proyector multimodal, las 6 capas cuadráticas de anclaje, los MLP del decodificador y los embeddings.

El entrenamiento consistió en una fase de destilación de conocimiento (KD) sobre ScienceQA, dividida en dos etapas (Stage 1: 31 pasos; Stage 2: 63 pasos; total 94 pasos de optimización), con una duración de 121,3 s y un pico de VRAM de 13.504 MB en una NVIDIA GeForce RTX 3090 (24 GB). El autor reporta que, antes de la destilación, el modelo quirúrgico tenía una precisión del 41,25 % con PPL 111,11, y tras la KD alcanzó 43,75 % de precisión y PPL 3,23, frente a un baseline docente de 63,75 % y PPL 2,45. No se especifican detalles sobre el dataset de entrenamiento más allá de `derek-thomas/ScienceQA`, ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Razonamiento visual sobre preguntas de ciencia y STEM con imágenes (evaluado en ScienceQA).
- Respuesta a preguntas de opción múltiple en formato conversacional (la model card muestra un prompt con etiqueta `<image>` y solicitud de letra de opción).
- Soporte multilingüe: solo inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio, etc.): no disponible.

## Casos de uso

- Evaluación de investigación en atención híbrida: el checkpoint sirve para reproducir y comparar el efecto de `SplitHeadHybridAttention` frente a atención cuadrática completa en un VLM de 0,5B, usando ScienceQA como banco de pruebas controlado.
- Prototipado de VLM ligeros en entornos con recursos limitados: al ocupar solo 91,93 MB en disco (frente a 1,66 GB del base), permite iterar rápidamente en una RTX 3090 o GPU consumer con 24 GB durante experimentos de destilación.
- Clasificación visual de preguntas STEM en entornos educativos: puede integrarse en un pipeline que reciba una imagen de un diagrama científico y una pregunta de opción múltiple y devuelva la letra de la opción, con la advertencia de que la precisión declarada es del 43,75 %.
- Benchmark de compresión de modelos multimodales: útil como referencia para medir el coste de sustituir capas de atención por operadores híbridos en términos de precisión y perplejidad.
- Estudio de destilación de conocimiento en VLMs pequeños: el repositorio incluye `training_metrics.json` y telemetría de entrenamiento (94 pasos, 121,3 s, 13.504 MB de VRAM pico) que sirven como caso reproducible de KD sobre un modelo de 0,5B.
- Base para experimentos de "attention surgery" en otros dominios: el manifiesto quirúrgico (`surgical_manifest.json`, schema `neuralops.surgery/v2`, 372 tensores) documenta qué componentes se modificaron, lo que facilita adaptar la técnica a otros datasets o arquitecturas.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Teacher baseline | Pre-KD / Zero-shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imágenes, validation) | 63,75 | 41,25 | 43,75 | +2,50 |
| Perplejidad (PPL) en ScienceQA (subconjunto con imágenes, validation) | 2,45 | 111,11 | 3,23 | -107,88 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento reportado usó un pico de 13.504 MB en una RTX 3090 (24 GB). Al ser un modelo de ~0,5B en FP16, la inferencia debería caber holgadamente en GPUs consumer, pero no se dan cifras exactas.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) es la GPU usada por el autor para el entrenamiento; no se especifican recomendaciones para inferencia.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8-16 GB o más, aunque no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: la model card usa la librería `neuralops` (`neuralops.hub.load_surgeried_model`); no se mencionan vLLM, llama.cpp, Ollama ni TGI. El formato de pesos es safetensors con un manifiesto quirúrgico propio, por lo que el despliegue estándar con esas herramientas no está documentado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-split-head-hybrid-scienceqa` | ~0,5B (artefacto de 91,93 MB) | No disponible | 43,75 % accuracy / PPL 3,23 (declarado, no verificado) | MIT | Hugging Face (53 descargas, 0 likes) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B (1,66 GB en FP16) | No disponible | No disponible como teacher en la model card (63,75 % reportado como baseline docente) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa más amplia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Precisión limitada: el 43,75 % en ScienceQA es sustancialmente inferior al baseline docente (63,75 %), lo que indica una degradación notable tras la cirugía de atención y la destilación.
- Resultados no verificados: las métricas declaradas tienen `verified: false` en el model-index; no hay evidencia independiente de reproducción.
- Idioma: solo inglés; no hay soporte multilingüe documentado.
- Contexto: no se especifica la longitud de contexto, lo que impide planificar usos con prompts largos o conversaciones multi-turno extensas.
- Licencia MIT: permite uso comercial, pero el repositorio depende de la librería `neuralops` y de un formato de pesos quirúrgico propio (`attention_weights.safetensors` + `surgical_manifest.json`), no de un checkpoint completo estándar; esto puede complicar la integración en pipelines de producción con herramientas convencionales.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad ni de tasas de alucinación; al ser un modelo de 0,5B con precisión baja en la tarea objetivo, el riesgo es alto en aplicaciones sensibles.
- Sesgos: no se documentan análisis de sesgos; el entrenamiento se limita a ScienceQA, por lo que la generalización a otros dominios es incierta.
- Caveat de producción: el artefacto guarda solo los pesos de atención modificados (372 tensores), no el modelo completo; requiere cargar el modelo base y aplicar el manifiesto quirúrgico mediante `neuralops`, lo que añade una dependencia externa y un paso de reconstrucción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-split-head-hybrid-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps (licencia): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de `SplitHeadHybridAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/split_head_hybrid_attention.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
