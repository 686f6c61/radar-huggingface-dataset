# tahamajs/llava-qwen-0.5b-qcqa-attention-scienceqa

## Resumen

llava-qwen-0.5b-qcqa-attention-scienceqa es un checkpoint multimodal de vision-lenguaje publicado por tahamajs dentro del proyecto NeuralOps, obtenido a partir del modelo base llava-hf/llava-interleave-qwen-0.5b-hf. La intervención consiste en una "cirugía de atención" (attention surgery) que sustituye el mecanismo de atención cuadrática original por el operador QCQAAttention (Quality and Capacity-Aware Grouped Query Attention) en 18 de las 24 capas del decodificador, conservando 6 capas cuadráticas como anclas y congelando por completo la torre de visión SigLIP, el proyector MLP y los embeddings.

El objetivo declarado es reducir drásticamente el peso en disco del artefacto (370,67 MB frente a los 1,66 GB del base en FP16, un 78,2 % menos) manteniendo o mejorando el rendimiento en razonamiento visual STEM, medido sobre el subconjunto con imagen de ScienceQA (validación). Según el autor, el modelo alcanza un 68,12 % de accuracy y una perplejidad de 2,38, frente al 63,75 % y 2,45 del propio modelo base antes de la intervención, tras un proceso de destilación de conocimiento de 292 pasos ejecutado en 120,6 s sobre una RTX 3090.

Su relevancia práctica es doble: por un lado, demuestra que es posible recomponer un VLM de 0,5 B con un operador de atención alternativo sin perder capacidades en una tarea concreta; por otro, publica el delta quirúrgico con manifiesto de verificación, lo que facilita reproducir la auditoría de pesos. La licencia MIT y el formato safetensors favorecen su uso experimental en investigación aplicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-Interleave: torre de vision SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención QCQAAttention en 18/24 capas (esquema híbrido 3:1) y 6 capas cuadráticas ancla [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es de ~0,5 B y el artefacto quirúrgico serializa 750 tensores (370,67 MB en FP16) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible; el checkpoint publicado está en FP16 (weights_format=attention_only_fp16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, delta quirúrgico FP16) con manifiesto surgical_manifest.json (schema_version=neuralops.surgery/v2), tokenizer.json y vocabulario BPE de Qwen |

## Arquitectura y entrenamiento

El modelo parte de llava-hf/llava-interleave-qwen-0.5b-hf, un VLM que combina un codificador visual SigLIP de 27 capas, un proyector MLP de dos capas y un decodificador de lenguaje Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y head_dim de 64. La cirugía sustituye las capas de self-attention de 18 de esas 24 capas por el operador QCQAAttention (familia "modern" del registro de NeuralOps), dejando como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23, lo que da un patrón híbrido 3:1. También se reentrenan los layernorm del decodificador. Permanecen congelados la torre de visión, el proyector, los MLP del decodificador y los embeddings, y no se modifica ninguno de esos pesos en el delta publicado.

El ajuste se realizó mediante destilación de conocimiento (knowledge distillation) con la "Offline Representation Caching Architecture" de NeuralOps, que permite entrenar sin tener el profesor residente en GPU (0 MB de VRAM de profesor). Se ejecutaron 292 pasos optimizados (127 en la etapa 1 y 165 en la etapa 2) en 120,6 segundos sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 16.091 MB. El estado pre-destilación del operador sufría una caída severa (31,87 % de accuracy y PPL 5,22), que la destilación recupera y supera respecto al profesor (68,12 % y PPL 2,38). El conjunto de evaluación es el subconjunto con imagen de ScienceQA (validación), de derek-thomas/ScienceQA. No se detalla el volumen de tokens de entrenamiento ni la composición completa del dataset más allá de ScienceQA, ni se menciona RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline image-text-to-text) en inglés.
- Respuesta a preguntas visuales con razonamiento STEM, específicamente del dominio de ScienceQA (ciencia, matemáticas y tecnología).
- Conversación multimodal de un turno o varios mediante chat_template incluido en el repositorio.
- Formato interleave de LLaVA: intercalado de imágenes y texto en la entrada, heredado del modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el checkpoint está optimizado para razonamiento visual de pregunta-respuesta.
- Capacidades multilingües: limitadas al inglés (`language: en`).
- Capacidades especiales: el mecanismo QCQAAttention se describe como "Quality and Capacity-Aware Grouped Query Attention", pero no se aportan detalles sobre su funcionamiento interno ni sobre modos de pensamiento o de visión/audio adicionales.

## Casos de uso

- Evaluación comparativa de operadores de atención: sirve para medir directamente, sobre ScienceQA, cuánto accuracy se pierde o se gana al intercambiar atención cuadrática por QCQAAttention en un VLM pequeño, gracias al par de métricas accuracy/perplexity publicado y reproducible con el manifiesto quirúrgico.
- Prototipado de asistentes educativos STEM en inglés: con 68,12 % de accuracy en el subconjunto con imagen de ScienceQA, el modelo es adecuado para demos de preguntas y respuestas sobre diagramas y figuras de ciencias, no para producción sin validación humana.
- Despliegue en entornos con memoria muy limitada: el artefacto de 370,67 MB en FP16 frente a los 1,66 GB del base permite cargar el modelo en GPUs de gama media o incluso entornos de investigación con poca memoria, siempre que se use el runtime de NeuralOps.
- Investigación sobre destilación offline: el repositorio documenta un flujo de destilación sin profesor residente en GPU (0 MB de VRAM del profesor, 16.091 MB de pico en una RTX 3090) reproducible como referencia para experimentos de compresión de VLMs.
- Auditoría y trazabilidad de pesos: el par surgical_manifest.json + attention_weights.safetensors (750 tensores, esquema neuralops.surgery/v2) permite verificar qué subconjunto exacto de capas fue modificado en un pipeline de validación de modelos.
- Benchmark interno de robustez de VLMs pequeños: usar el checkpoint como línea base negativa o positiva en estudios de ablación de la atención en tareas con imagen, complementando ScienceQA con otros conjuntos de razonamiento visual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente). Todos sobre ScienceQA (Image-Bearing STEM Subset, validation):

| Modelo / estado | Accuracy (%) | Perplexity | Delta vs. profesor |
|---|---:|---:|---|
| Profesor (llava-interleave-qwen-0.5b-hf, baseline) | 63,75 | 2,45 | — |
| Operador QCQAAttention antes de destilación (pre-KD / zero-shot) | 31,87 | 5,22 | -31,88 pp / +2,77 PPL |
| llava-qwen-0.5b-qcqa-attention-scienceqa (post-KD) | 68,12 | 2,38 | +4,37 pp / -0,07 PPL |

Según la model card, la destilación supone un delta de +36,25 % de accuracy y -2,84 de perplejidad respecto al estado pre-KD. Telemetría de entrenamiento declarada: RTX 3090 (24 GB), 292 pasos, 120,6 s, pico de VRAM de 16.091 MB. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el modelo base tiene ~0,5 B de parámetros y un artefacto en FP16 de 1,66 GB; el delta quirúrgico ocupa 370,67 MB en FP16, pero para inferencia completa hacen falta el resto de componentes (torre SigLIP, proyector, embeddings, tokenizer), por lo que el consumo realista de memoria se sitúa en el orden de 1,5-2 GB en FP16, más overhead de activaciones y KV cache.
- GPU recomendadas: el autor entrenó y evaluó en una NVIDIA GeForce RTX 3090 (24 GB), con un pico de 16.091 MB durante la destilación. Para inferencia es previsible que quepa en RTX 3060 / 4060 (8-12 GB), RTX 4080/4090 y en GPUs de datacenter (A100, H100) sin necesidad de cuantización.
- Cabe en GPU de consumo: sí, razonablemente en cualquier GPU con 6-8 GB o más, siempre que se complete con los pesos congelados del modelo base.
- Opciones de despliegue: el checkpoint está empaquetado para la librería neuralops (`load_surgeried_model("tahamajs/llava-qwen-0.5b-qcqa-attention-scienceqa")`), por lo que la vía natural es el runtime de NeuralOps. No consta soporte nativo de vLLM, llama.cpp, Ollama o TGI en la información proporcionada, ya que el formato "attention_only_fp16" es un delta quirúrgico, no un checkpoint estándar de transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada (solo se conocen 120,6 s para 292 pasos de destilación, no inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark (ScienceQA img, val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-qcqa-attention-scienceqa | ~0,5 B | No disponible | Accuracy 68,12 %, PPL 2,38 | MIT | Hugging Face (neuralops) |
| llava-hf/llava-interleave-qwen-0.5b-hf (base / profesor) | ~0,5 B | No disponible | Accuracy 63,75 %, PPL 2,45 | No disponible en la información | Hugging Face (llava-hf) |
| Otros VLM de ~0,5 B (p. ej. variantes Qwen-VL pequeñas) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa solo es posible frente al modelo base, que es el único con métricas declaradas en la misma evaluación. Frente a otros VLMs de tamaño comparable no hay datos en la información proporcionada.

## Limitaciones y advertencias

- Diseñado y evaluado exclusivamente en inglés; no hay evidencia de calidad en castellano ni en otros idiomas.
- Solo se proporciona evaluación en ScienceQA (subconjunto con imagen, validación); no hay benchmarks generales de conversación, OCR, grounding ni código, por lo que el rendimiento fuera de STEM visual no está acotado.
- Las métricas del model-index tienen `verified: false`: proceden del autor y no han sido reproducidas por terceros.
- El artefacto publicado es un delta quirúrgico "attention_only_fp16", no un modelo autónomo: requiere cargar junto al modelo base mediante el flujo de NeuralOps; no se distribuyen los pesos congelados del SigLIP, proyector, MLPs ni embeddings.
- Riesgo de alucinación relevante por el tamaño del decodificador (Qwen2 de 24 capas y ~0,5 B): las respuestas pueden ser plausibles pero incorrectas, especialmente en preguntas de múltiples pasos o con figuras complejas.
- El esquema de atención híbrido 3:1 con anclas en capas concretas puede comportarse de forma no uniforme frente a entradas fuera de la distribución de ScienceQA; conviene validar antes de usar en tareas distintas.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso; no es adecuado para pipelines de agentes sin ingeniería adicional.
- Licencia MIT: permite uso comercial, pero la licencia del modelo base (llava-hf/llava-interleave-qwen-0.5b-hf) no consta en la información proporcionada y debería verificarse antes de un uso comercial en producción, así como la de la torre SigLIP subyacente.
- El checkpoint tiene pocas descargas (44) y ningún "like" en el momento de la consulta, lo que indica una comunidad de uso muy reducida y ausencia de validación externa acumulada.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/tahamajs/llava-qwen-0.5b-qcqa-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Implementación del operador QCQAAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/qcqa_attention.py
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (derek-thomas/ScienceQA): https://huggingface.co/datasets/derek-thomas/ScienceQA
