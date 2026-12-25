# tahamajs/llava-qwen-0.5b-compressed-attention-scienceqa

## Resumen

`llava-qwen-0.5b-compressed-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el usuario `tahamajs` dentro del proyecto NeuralOps (track "LLaVA-Qwen-0.5B Multimodal Attention Surgery Zoo"). Aplica una cirugía de atención denominada `compressed_attention`, basada en descomposición en valores singulares truncada (SVD) sobre las capas de auto-atención del decoder, y se evalúa en el subconjunto con imagen de ScienceQA (validación).

El modelo parte de una arquitectura LLaVA Interleave: torre de visión SigLIP congelada, proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y `head_dim` de 64. La cirugía afecta a 18 de las 24 capas, dejando seis capas ancla cuadráticas (índices 3, 7, 11, 15, 19 y 23) sin comprimir. Sobre esa base se realizó destilación de conocimiento para recuperar parte de la precisión perdida por la compresión.

La relevancia práctica del artefacto es su tamaño: los pesos serializados ocupan 93,66 MB en `attention_weights.safetensors` (frente a 1,66 GB del modelo base completo en FP16, una reducción del 94,5 %). Es un ejemplo reproducible de cómo comprimir atención en un VLM pequeño y medir el coste en precisión sobre una tarea concreta de razonamiento visual STEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave: torre de visión SigLIP (27 capas, congelada) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con 18/24 capas de atención sustituidas por `CompressedAttentionLayer` (SVD truncado) |
| Parametros totales | No disponible en la información proporcionada (el modelo base se identifica como 0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (FP16); artefacto diferencial `attention_weights.safetensors` de 93,66 MB |

## Arquitectura y entrenamiento

El modelo hereda la topología de `llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado cuyas salidas pasan por un proyector MLP de dos capas y se insertan en el decoder de lenguaje Qwen2. Sobre esa pila, NeuralOps sustituye la auto-atención multi-cabeza de 18 de las 24 capas por una capa de atención comprimida mediante SVD truncado (`CompressedAttentionLayer`, familia `svd`). El patrón de intervención es `hybrid_3_1`: se preservan como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23. Los componentes congelados y excluidos de la cirugía incluyen `vision_tower.*`, `multi_modal_projector.*`, los MLP del decoder, los embeddings y los layernorms del decoder (estos últimos sí se entrenaron).

El entrenamiento combina cirugía de atención y destilación de conocimiento mediante la arquitectura de caché offline de representaciones de NeuralOps, ejecutada en una NVIDIA GeForce RTX 3090 (24 GB) sin VRAM de profesor en GPU. Se realizaron 141 pasos de optimización (47 en la etapa 1 y 94 en la etapa 2) con una duración total de 120,2 s y un pico de VRAM de 16.900 MB. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes con contenido STEM: el artefacto se ha evaluado específicamente en el subconjunto con imagen de ScienceQA.
- Generación de texto condicionada por imagen (`image-text-to-text`) en inglés.
- Formato conversacional: el repositorio incluye `chat_template.json`, lo que indica soporte de plantilla de chat.
- Procesamiento de imágenes con preprocesador propio del pipeline vision-language (`preprocessor_config.json`).
- Razonamiento visual de múltiples pasos: no se documenta explícitamente en la información disponible; el único dato empírico es la precisión en ScienceQA.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y planificación: no disponible.
- Modo thinking, visión aumentada o audio: no disponible en la información proporcionada.

## Casos de uso

- Pruebas de compresión de modelos multimodales: el checkpoint permite medir el coste real de sustituir la atención cuadrática por atención comprimida vía SVD en un VLM de 0,5B, comparando directamente los 63,75 % del profesor, los 33,75 % tras compresión y los 44,38 % tras destilación.
- Investigación en destilación offline: la configuración de caché de representaciones con 0 MB de VRAM del profesor en una RTX 3090 sirve como referencia reproducible para experimentos de destilación sobre modelos visuales pequeños.
- Respuesta a preguntas educativas sobre ciencia con imagen: el modelo aborda preguntas tipo ScienceQA en inglés; su precisión de 44,38 % lo limita a prototipos y experimentos, no a producción en ese dominio.
- Despliegue en entornos con VRAM muy restringida: un artefacto de 93,66 MB en safetensors (108,85 MB con tokenizer y configuraciones) permite cargar la parte quirúrgica en equipos modestos, siempre que se disponga del modelo base para reconstruir la pila completa.
- Estudio de trade-offs de arquitectura híbrida de atención: el patrón `hybrid_3_1` con anclas cuadráticas en las capas 3, 7, 11, 15, 19 y 23 es un punto de partida para comparar configuraciones alternativas de anclaje.
- Validación de pipelines en el ecosistema NeuralOps: el repositorio usa la librería `neuralops` y la API `neuralops.hub.load_surgeried_model`, útil para desarrolladores que quieran integrar checkpoints quirúrgicos en sus flujos de evaluación.
- Análisis de compresión con presupuesto de almacenamiento: la reducción declarada (-94,5 % frente a 1,66 GB) permite estudiar cómo trasladar estas técnicas a modelos mayores dentro de una misma familia.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card y en la tabla de evaluación empírica (métricas marcadas como no verificadas):

| Modelo / estado | Accuracy ScienceQA (%) | Perplexity |
|---|---:|---:|
| Profesor (base line) | 63,75 | 2,45 |
| Pre-KD / zero-shot (tras compresión) | 33,75 | 4,22 |
| Post-KD / final (este checkpoint) | 44,38 | 3,14 |
| Delta Post-KD vs Pre-KD | +10,63 | -1,08 |

Conjunto de evaluación: `derek-thomas/ScienceQA`, subconjunto con imagen (STEM), split `validation`. No hay resultados publicados de otros benchmarks (MMLU, GSM8K, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- Peso serializado del checkpoint: 93,66 MB en `attention_weights.safetensors` (FP16); paquete total de 108,85 MB. Corresponde a los pesos diferenciales de las capas quirúrgicas, no a la pila completa.
- Para ejecutar el modelo completo en inferencia se requiere, además, el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16 según la model card), más la reconstrucción de las capas según `surgical_manifest.json`.
- VRAM estimada para inferencia: no disponible de forma explícita. El entrenamiento ocupó 16.900 MB de pico en una RTX 3090 (24 GB), un valor que no sirve como estimación de inferencia.
- GPU empleada en el proceso de destilación: NVIDIA GeForce RTX 3090 (24 GB).
- GPU recomendadas para inferencia: no documentadas en la información disponible.
- Encaje en GPU de consumo: el tamaño del artefacto (93,66 MB) sugiere que un modelo de 0,5B en FP16 debería caber en GPUs de consumo, pero no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model`; no se documentan exportaciones a vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El único dato temporal es la duración del entrenamiento (120,2 s para 141 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-compressed-attention-scienceqa` | 0,5B (base) | No disponible | 44,38 % (post-KD, declarado por el autor) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % según la model card del derivado | No disponible en la información proporcionada | Hugging Face |
| Checkpoint con compresión sin destilación (Pre-KD) | 0,5B | No disponible | 33,75 % | MIT | Citado en la misma model card |

No se han encontrado en la información proporcionada otros modelos directamente comparables del mismo tamaño o tarea. La única comparación disponible es la del propio artefacto frente a su profesor y a su versión pre-destilación.

## Limitaciones y advertencias

- Precisión reducida: 44,38 % en ScienceQA frente al 63,75 % del profesor, una caída de 19,37 puntos porcentuales. El modelo no reproduce el rendimiento del base y no es adecuado para producción en tareas de razonamiento visual STEM sin validación adicional.
- Métricas no verificadas: el `model-index` marca `verified: false` en accuracy y perplexity, y los números provienen del propio autor.
- Solo inglés: el campo `language` declara únicamente `en`; el comportamiento en castellano no está evaluado y no hay garantía de réplica en ese idioma.
- Contexto no documentado: la longitud de contexto no se especifica en ninguna parte de la información disponible, lo que impide planificar conversaciones largas o documentos extensos.
- Naturaleza diferencial del artefacto: el repositorio contiene los pesos de las 18 capas modificadas y los layernorms entrenados, no una pila independiente. Usarlo exige reconstruir el modelo con `llava-hf/llava-interleave-qwen-0.5b-hf` y respetar el `surgical_manifest.json`.
- Dependencia de la librería `neuralops`: el flujo de carga documentado usa `neuralops.hub.load_surgeried_model`, por lo que la portabilidad a otros runtime (vLLM, transformers estándar) no está garantizada.
- Riesgo de alucinación: no hay evaluación de alucinación ni de calibración; en un modelo de 0,5B comprimido con atención SVD truncada, el riesgo es previsiblemente alto, aunque no hay medidas disponibles.
- Sesgos conocidos: no se documentan análisis de sesgo en la información proporcionada.
- Licencia MIT: permite uso comercial, pero el código y la licencia referencian el repositorio `tahamajs/NeuralOps`; conviene verificar la licencia del modelo base `llava-interleave-qwen-0.5b-hf`, que no se indica en la información disponible.
- Sin datos de benchmarks fuera de ScienceQA: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni en tareas generales de visión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-compressed-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de la capa comprimida: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Dataset de evaluación: https://huggingface.co/datasets/derek-thomas/ScienceQA
