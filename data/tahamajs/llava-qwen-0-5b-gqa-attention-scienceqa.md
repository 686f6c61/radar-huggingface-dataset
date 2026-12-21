# tahamajs/llava-qwen-0.5b-gqa-attention-scienceqa

## Resumen

`llava-qwen-0.5b-gqa-attention-scienceqa` es un checkpoint multimodal de tipo vision-language (image-text-to-text) publicado por el usuario tahamajs dentro del ecosistema NeuralOps, una librería experimental de "attention surgery" y destilación de representaciones. El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas) y sustituye las capas de auto-atención en 18 de las 24 capas del decodificador por un operador Grouped-Query Attention (`gqa_attention`) con un patrón híbrido 3:1.

El objetivo declarado es reducir el coste de almacenamiento e inferencia del modelo base mediante cirugía de atención y destilación de conocimiento offline, manteniendo el rendimiento en preguntas visuales de tipo STEM. El artefacto serializado ocupa 147,61 MB (frente a 1,66 GB del base en FP16, una reducción del 91,3 %) y reporta un 65,00 % de accuracy en el subconjunto con imagen de ScienceQA (validación), ligeramente por encima del 63,75 % del profesor.

Es relevante ahora como ejemplo reproducible de compresión agresiva de VLMs pequeños: demuestra que es posible destilar un modelo de 0,5B parámetros en una GPU de consumo (RTX 3090, 24 GB) con 224 pasos de optimización y 120,6 segundos de entrenamiento, aunque con la advertencia de que los resultados no están verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre visual SigLIP (27 capas, congelada) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con auto-atención sustituida por Grouped-Query Attention (patrón `hybrid_3_1`) |
| Parametros totales | no disponible (modelo base de 0,5B; el artefacto publicado son pesos delta de 147,61 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) + `surgical_manifest.json`, `config.json`, tokenizer BPE |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA interleaved de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre visual SigLIP de 27 capas congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención de dimensión 64. Sobre esa base, NeuralOps aplica una "cirugía de atención": reemplaza el módulo `self_attn` en 18 de las 24 capas del decodificador por un operador Grouped-Query Attention (`gqa_attention`, familia `modern`, con soporte de SDPA y conciencia de KV-cache), dejando 6 capas "ancla" cuadráticas en los índices `[3, 7, 11, 15, 19, 23]` bajo el esquema `hybrid_3_1`. También se entrenan las layer norms del decodificador. Permanecen congelados y excluidos del artefacto la torre visual, el proyector, los MLP del decodificador y los embeddings.

El entrenamiento se realizó mediante destilación de conocimiento offline con la arquitectura de caché de representaciones de NeuralOps (§21.1), sin cargar el profesor en VRAM (0 MB de VRAM del teacher). Se ejecutaron 224 pasos de optimización (84 en la etapa 1 y 140 en la etapa 2) durante 120,6 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de VRAM de 17 886 MB. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA`, en su subconjunto con imagen de tipo STEM. No se especifica el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en inglés.
- Respuesta a preguntas visuales de razonamiento STEM (ciencia, matemáticas, ciencias naturales) del estilo de ScienceQA, incluyendo selección de opción por letra.
- Razonamiento multimodal de un solo turno orientado a QA; el pipeline declarado es `image-text-to-text`.
- Soporte de conversación básica mediante plantilla de chat (`chat_template.json` incluido).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso explícito.
- No se documenta modo de razonamiento extendido ni etiquetas think.
- No se documenta visión de vídeo, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Evaluación de preguntas visuales de ciencias en entornos educativos: el modelo puede recibir una figura de un examen de primaria o secundaria y devolver la letra de la opción correcta, aprovechando su ajuste específico sobre ScienceQA (65 % de accuracy en el subconjunto con imagen de validación).
- Prototipado de asistentes de estudio con imágenes: integrado en una aplicación de tutoría, permite responder preguntas de un alumno sobre diagramas de ciencias con un coste de cómputo muy bajo (0,5B parámetros, 147,61 MB de pesos delta).
- Investigación en compresión de VLMs: sirve como referencia reproducible para comparar técnicas de sustitución de atención (GQA frente a atención cuadrática) manteniendo el resto de la red congelada, con un manifiesto quirúrgico (`surgical_manifest.json`) que documenta la topología exacta.
- Benchmarking de destilación offline: el pipeline de caché de representaciones con 0 MB de VRAM del profesor se puede replicar en GPUs de consumo (RTX 3090) para validar metodologías de destilación sin memoria adicional.
- Clasificación visual de opción múltiple en pipelines de datos: para filtrar o etiquetar automáticamente preguntas STEM con imagen en conjuntos de datos educativos, usando la salida de letra de opción como etiqueta auxiliar.
- Despliegue en entornos con restricciones de memoria: al ocupar menos de 150 MB en disco, el checkpoint puede cargarse en dispositivos edge o en servidores con múltiples instancias concurrentes, siempre que se disponga de la librería NeuralOps para aplicar los pesos delta sobre el modelo base.
- Validación de robustez de operadores de atención: el checkpoint permite medir el impacto de GQA en tareas de razonamiento visual frente a la línea base cuadrática (63,75 % de accuracy del profesor).

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validación) | 63,75 | 32,50 | 65,00 | +32,50 |
| Perplejidad (PPL) en ScienceQA (subconjunto con imagen, validación) | 2,45 | 5,12 | 2,14 | -2,98 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,5B parámetros y el artefacto delta ocupa 147,61 MB en FP16, por lo que la inferencia completa (base + delta) debería caber holgadamente en GPUs de consumo de 8 GB o menos, aunque no se documenta una cifra exacta.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 17 886 MB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060/4060 y superiores, dado el tamaño del modelo base (0,5B) y del artefacto (147,61 MB), aunque no hay medición publicada.
- Opciones de despliegue: la model card solo documenta la API pública de NeuralOps (`neuralops.hub.load_surgeried_model`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos delta probablemente requiera aplicar la cirugía sobre el modelo base antes de usar esos motores.
- Latencia y throughput: no disponibles. El entrenamiento (224 pasos) tardó 120,6 s en RTX 3090, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-gqa-attention-scienceqa` | 0,5B (base) + delta de 147,61 MB | no disponible | 65,00 % accuracy en ScienceQA (subconjunto con imagen, validación), PPL 2,14 | MIT | Hugging Face, librería NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | no disponible | 63,75 % accuracy en ScienceQA según la model card del checkpoint | no disponible en la información proporcionada | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen pequeñas) | ~0,5B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para una comparativa más amplia con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los resultados de benchmarks (65,00 % de accuracy, PPL 2,14) están declarados por el autor y marcados como no verificados (`verified: false`); no deben tratarse como cifras contrastadas de forma independiente.
- El modelo solo soporta inglés (`en`); no hay evidencia de capacidades multilingües.
- El ajuste se realizó exclusivamente sobre `derek-thomas/ScienceQA` en el subconjunto con imagen de tipo STEM; el rendimiento fuera de ese dominio (conversación general, OCR, descripción de imágenes abiertas) no está documentado y probablemente sea limitado.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad ni de tasas de alucinación; en preguntas visuales abiertas el modelo puede generar respuestas plausibles pero incorrectas.
- La longitud de contexto no está documentada, lo que impide garantizar el comportamiento en conversaciones largas o con muchas imágenes.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el enlace de licencia apunta al repositorio de GitHub de NeuralOps (`github.com/tahamajs/NeuralOps`), no a un fichero LICENSE del propio repositorio de Hugging Face; conviene verificar los términos exactos antes de uso comercial.
- El artefacto publicado son pesos delta quirúrgicos, no un modelo completo autocontenido: requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la librería NeuralOps para reconstruir el modelo, lo que limita su portabilidad a otros ecosistemas (transformers estándar, vLLM, llama.cpp).
- La torre visual, el proyector, los MLP y los embeddings están congelados y excluidos del artefacto; cualquier cambio en esos componentes respecto al base invalidaría la compatibilidad.
- No se documenta el número de tokens de entrenamiento ni la composición completa del dataset, lo que dificulta evaluar sesgos de los datos de ajuste.
- El modelo tiene muy poca tracción en Hugging Face (54 descargas, 0 likes en el momento de la consulta), por lo que el soporte de la comunidad y la madurez del ecosistema NeuralOps son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-gqa-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador GQA: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/gqa_attention.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
