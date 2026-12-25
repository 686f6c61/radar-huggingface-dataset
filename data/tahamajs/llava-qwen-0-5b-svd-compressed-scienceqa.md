# tahamajs/llava-qwen-0.5b-svd-compressed-scienceqa

## Resumen
`tahamajs/llava-qwen-0.5b-svd-compressed-scienceqa` es un checkpoint derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` (LLaVA-Qwen de 0,5B de parámetros con torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas, dimensión 1024, 16 cabezas y head_dim 64). Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps como parte de su "Attention Surgery Zoo" para modelos multimodales, aplicando una cirugía de atención con compresión SVD (operador `svd_compressed`, familia `svd`) y destilación de conocimiento sobre ScienceQA.

El modelo sustituye la atención cuadrática en 18 de las 24 capas del decodificador por proyecciones truncadas SVD con adaptadores LoRA entrenables, GQA, RoPE y residuales dispersos opcionales, manteniendo como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23. El resultado es un artefacto de pesos de solo 58,79 MB (frente a los 1,66 GB del modelo base FP16, un -96,5 %) que alcanza un 43,75 % de accuracy en el subconjunto con imágenes de ScienceQA (validación), 20 puntos por debajo del profesor original (63,75 %) pero con una mejora de +4,37 puntos respecto al estado pre-destilación (39,38 %).

Es relevante porque demuestra que es posible comprimir agresivamente la atención de un VLM pequeño mediante SVD y recuperar parcialmente la calidad con destilación en hardware de consumo (una RTX 3090, 167 pasos, 120,6 segundos). Se trata, por tanto, de un modelo de investigación y evaluación de técnicas de compresión, no de un asistente visual listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atención SVD comprimida (`SVDCompressedAttention`) |
| Parámetros totales | 0,5B (indicado en el nombre del modelo; no se desglosa el número exacto en la model card) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; pesos guardados en FP16 (`weights_format=attention_only_fp16`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, 58,79 MB; 426 tensores; delta modular solo de atención, sin torre de visión ni proyector) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura LLaVA Interleave con un backbone de lenguaje Qwen2 de 0,5B (24 capas, D=1024, H=16, head_dim=64) y una torre de visión SigLIP de 27 capas congelada, más un proyector MLP de dos capas que traduce los embeddings visuales al espacio del decodificador. Sobre esta base se aplica una "cirugía" de atención restringida a 18 de las 24 capas (esquema `hybrid_3_1`): las capas 3, 7, 11, 15, 19 y 23 se mantienen cuadráticas como anclas, y en las 18 restantes se sustituye la atención estándar por `SVDCompressedAttention`, que usa proyecciones truncadas SVD, adaptadores LoRA entrenables, GQA, RoPE y residuales dispersos opcionales. Solo se modifican y guardan los módulos `self_attn` de esas capas más los layernorm del decodificador; la torre de visión, el proyector, los MLP y los embeddings permanecen congelados y excluidos del artefacto.

El entrenamiento se realizó en dos etapas mediante destilación de conocimiento sobre el dataset `derek-thomas/ScienceQA` (subconjunto con imágenes, split de validación). Se ejecutaron 167 pasos optimización (64 en la etapa 1 y 103 en la etapa 2) en una NVIDIA GeForce RTX 3090 de 24 GB, con una duración de 120,6 segundos y un pico de VRAM de 16.872 MB. No se especifican en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF/DPO.

## Capacidades
- Generación de texto condicionada a imagen (pipeline `image-text-to-text`), orientada a preguntas visuales de tipo STEM (ciencia, tecnología, ingeniería y matemáticas).
- Razonamiento visual básico sobre figuras y diagramas del estilo ScienceQA.
- Formato conversacional (incluye `chat_template.json` en el repositorio).
- Respuesta a instrucciones en inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido (etiquetas think), visión adicional, audio ni capacidades multilingües más allá del inglés.

## Casos de uso
- Investigación en compresión de atención: servir como base para estudiar el impacto de sustituir atención cuadrática por proyecciones truncadas SVD en VLMs pequeños, comparando directamente contra el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`.
- Benchmarking de destilación de conocimiento: usar los datos de la model card (39,38 % pre-KD frente a 43,75 % post-KD) como línea base reproducible para evaluar estrategias de KD sobre arquitecturas comprimidas.
- Experimentos académicos de bajo coste: el artefacto de 58,79 MB y el entrenamiento de 120,6 s en una RTX 3090 lo hacen adecuado para prototipos rápidos en entornos de laboratorio con recursos limitados.
- Validación de pipelines de carga de modelos con cirugía de atención: integrarse en flujos de la librería NeuralOps (`neuralops.hub.load_surgeried_model`) para verificar la compatibilidad de checkpoints modulares con manifiestos `surgical_manifest.json`.
- Educación e I+D en visión-lenguaje: generar explicaciones y respuestas sobre preguntas STEM con imágenes en entornos de investigación, siempre con supervisión humana dado el bajo rendimiento absoluto.
- Evaluación de modelos multimodales en entornos de baja memoria: desplegar en GPUs de consumo como banco de pruebas de técnicas de cuantización y compresión sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

Los datos declarados por el autor en la model card (no verificados por terceros) son los siguientes:

| Métrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imágenes, validación) | 63,75 | 39,38 | 43,75 | +4,37 |
| Perplejidad (PPL) | 2,45 | 4,36 | 3,13 | -1,23 |

| Tarea | Dataset | Split | Métrica | Valor | Verificado |
|---|---|---|---|---:|---|
| Visual question answering | `derek-thomas/ScienceQA` (subconjunto con imágenes STEM) | validation | Accuracy (%) | 43,75 | No |
| Visual question answering | `derek-thomas/ScienceQA` (subconjunto con imágenes STEM) | validation | Perplexity | 3,13 | No |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- El artefacto de pesos ocupa 58,79 MB (`attention_weights.safetensors`) y el paquete completo 73,99 MB; al combinarse con el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16) el consumo de memoria en inferencia es el del modelo completo, no solo el delta.
- Entrenamiento observado en la model card: NVIDIA GeForce RTX 3090 (24 GB) con pico de 16.872 MB, 167 pasos y 120,6 s. No se detalla el hardware mínimo necesario para la inferencia.
- Por el tamaño del modelo base (0,5B), cabría esperar despliegue en GPUs de consumo como RTX 3090, RTX 4090 o inferiores, pero no hay datos publicados que confirmen el requisito exacto de VRAM.
- Opciones de despliegue: la model card solo documenta la librería `neuralops` (`neuralops.hub.load_surgeried_model`). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta el tiempo de entrenamiento (120,6 s para 167 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-svd-compressed-scienceqa` | 0,5B (delta de atención de 58,79 MB) | No disponible | 43,75 % accuracy, PPL 3,13 (validation, subconjunto con imágenes) | MIT | Hugging Face (36 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` | 0,5B | No disponible en la información proporcionada | 63,75 % accuracy, PPL 2,45 según datos del autor | No especificada en la información | Hugging Face |
| Otros modelos de la Attention Surgery Zoo de NeuralOps | No disponible | No disponible | No disponible | MIT (proyecto) | No disponible |

## Limitaciones y advertencias
- Rendimiento absoluto bajo: 43,75 % de accuracy en ScienceQA, frente al 63,75 % del modelo base; una caída de 20 puntos porcentuales respecto al profesor.
- Las métricas están declaradas por el autor y figuran como no verificadas (`verified: false`); deben tomarse como orientativas.
- El artefacto es un delta modular (solo los módulos de atención modificados y los layernorm del decodificador) y requiere cargarse con la librería `neuralops`; no es un checkpoint directamente compatible con `transformers`, vLLM o llama.cpp.
- No hay datos publicados sobre sesgos, tasa de alucinación, longitud de contexto real ni robustez fuera del dominio ScienceQA.
- Solo admite inglés; no hay soporte multilingüe documentado.
- No se documenta soporte de tool calling, razonamiento multi-paso ni agentes; usarlo en producción para tareas de razonamiento complejo no está justificado por los datos disponibles.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación fuera del dataset de validación de ScienceQA desaconseja desplegarlo en entornos productivos sin una validación adicional.
- El prompt de ejemplo de la model card está truncado (`model.genera`); no se ofrece un script de inferencia completo y funcional.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-compressed-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación `svd_compressed`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_compressed.py
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
