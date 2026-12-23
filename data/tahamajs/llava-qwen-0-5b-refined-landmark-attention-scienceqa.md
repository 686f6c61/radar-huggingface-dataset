# tahamajs/llava-qwen-0.5b-refined-landmark-attention-scienceqa

## Resumen

`llava-qwen-0.5b-refined-landmark-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se construye sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas de atención) y aplica una cirugía de atención que sustituye el mecanismo cuadrático por el operador `RefinedLandmarkAttention` (familia híbrida, también denominado LEKAv3) en 18 de las 24 capas del decodificador.

El objetivo del modelo no es competir en capacidades generales, sino servir como artefacto experimental reproducible para investigar la sustitución de atención cuadrática por atención lineal con landmarks puntuados por valor, junto con destilación de conocimiento desde el modelo profesor. Se evalúa sobre el subconjunto con imagen de ScienceQA (validación), donde alcanza un 41,88 % de precisión y una perplejidad de 3,13 tras la destilación.

Su relevancia actual es metodológica: demuestra que es posible reemplazar la atención en la mayor parte de las capas de un VLM de 0,5B manteniendo un rendimiento razonable, con un artefacto de pesos de solo 73,24 MB (frente a 1,66 GB del modelo base en FP16), lo que facilita experimentación en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved (SigLIP vision tower + MLP projector + Qwen2 decoder de 24 capas) con atencion hibrida `RefinedLandmarkAttention` en 18/24 capas |
| Parametros totales | ~0,5B (heredados del base `llava-hf/llava-interleave-qwen-0.5b-hf`); el artefacto publicado contiene solo los pesos quirurgicos de atencion y layernorms entrenados (732 tensores) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, `weights_format=attention_only_fp16`) |

Otras especificaciones relevantes: dimension del decodificador D=1024, H=16 cabezas, head_dim=64; torre de visión SigLIP de 27 capas congelada; capas de anclaje cuadráticas en los índices [3, 7, 11, 15, 19, 23]; huella en disco del artefacto de pesos 73,24 MB (76.802.532 bytes); tamano total del paquete 88,45 MB; tamano del repo 0,1 GB.

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas. Sobre esa base se aplica una cirugía de atención selectiva: 18 de las 24 capas del decodificador sustituyen la self-attention cuadrática habitual por `RefinedLandmarkAttention`, un operador de atención lineal en tiempo (LEKAv3, "Linear-time Efficient Kernel Attention with Value-Scored Landmarks") que pertenece a la familia híbrida. Las 6 capas restantes ([3, 7, 11, 15, 19, 23]) conservan atención cuadrática como anclas. La torre de visión, el proyector multimodal, los MLP del decodificador y los embeddings permanecen congelados y excluidos del artefacto publicado.

El entrenamiento combina destilación de conocimiento desde el modelo profesor con ajuste en dos etapas sobre el dataset `derek-thomas/ScienceQA` (subconjunto con imagen, validación). Se realizaron 273 pasos de optimización (etapa 1: 116 pasos; etapa 2: 157 pasos) en una NVIDIA GeForce RTX 3090 de 24 GB, con un tiempo total de 120,3 segundos y un pico de VRAM de 13.489 MB. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`): responde preguntas sobre figuras e imágenes.
- Razonamiento visual de tipo STEM sobre preguntas de opción múltiple (ScienceQA).
- Capacidad conversacional básica según el chat template incluido (`chat_template.json`).
- Salida en formato de opción múltiple cuando se le indica explícitamente en el prompt.
- Atención lineal en 18/24 capas del decodificador, lo que reduce el coste computacional del mecanismo de atención frente al modelo base.
- Soporte multilingüe: limitado a inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Investigación en atención lineal: el modelo sirve como banco de pruebas reproducible para comparar `RefinedLandmarkAttention` frente a atención cuadrática en un VLM pequeño, con artefacto de 73 MB que cabe en cualquier GPU de consumo.
- Destilación de conocimiento en VLMs: útil como caso de estudio de cómo recuperar precisión tras una cirugía agresiva de atención (de 33,75 % a 41,88 % con KD).
- Evaluación de preguntas visuales de ciencias: puede usarse como línea base para experimentos en ScienceQA con un modelo de 0,5B y prompt en formato de opción múltiple.
- Prototipado educativo de VLMs: por su tamaño reducido y licencia MIT, es adecuado para enseñar cómo se ensambla un LLaVA (torre SigLIP + proyector + Qwen2) y cómo se modifica su atención.
- Benchmarking de operadores de atención: permite medir perplejidad y precisión en un subconjunto controlado para validar implementaciones alternativas de atención lineal.
- Despliegue en entornos con memoria muy limitada: el artefacto de pesos de 73 MB y el pico de VRAM de entrenamiento de ~13,5 GB indican que la inferencia es viable en GPUs consumer de gama media, aunque requiere cargar la base para reconstruir el modelo completo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre ScienceQA (subconjunto con imagen, split de validación):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precision (%) | 63,75 | 33,75 | 41,88 | +8,13 |
| Perplejidad (PPL) | 2,45 | 3,74 | 3,13 | -0,61 |

Nota: estos resultados no están verificados (`verified: false` en el model-index) y proceden únicamente del autor. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento con destilación alcanzó un pico de 13.489 MB en RTX 3090 (24 GB), por lo que la inferencia en FP16 debería ser sensiblemente inferior.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (usada por el autor para el entrenamiento); cualquier GPU con >=16 GB de VRAM es un punto de partida razonable.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3090, RTX 4080/4090 y GPUs con >=16 GB; no se documenta el requisito mínimo exacto.
- Opciones de despliegue: la model card muestra el uso mediante la API `neuralops.hub.load_surgeried_model`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El artefacto de pesos en disco es de 73,24 MB, con un ahorro del 95,7 % (23,23x menor) frente a los 1,66 GB del modelo base en FP16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-refined-landmark-attention-scienceqa` | ~0,5B | no disponible | 41,88 % (validación, subconjunto con imagen) | MIT | Hugging Face (42 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base/profesor) | ~0,5B | no disponible | 63,75 % (profesor, mismo subconjunto) | no disponible | Hugging Face |
| Otros VLMs de ~0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | no disponible | no disponible | variable | Hugging Face |

El modelo publicado es una variante quirúrgica del base; la comparación directa con el profesor muestra una pérdida de 21,87 puntos de precisión en ScienceQA tras la cirugía de atención y la destilación.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 41,88 % frente a 63,75 % en ScienceQA (validación), lo que lo hace inadecuado para uso en producción sin validación adicional.
- Entrenado y evaluado únicamente en inglés y sobre ScienceQA; no hay evidencia de generalización a otros dominios ni idiomas.
- El artefacto publicado contiene solo los pesos de atención modificados y layernorms (732 tensores, 73,24 MB); para inferencia completa hay que cargar el modelo base y aplicar la cirugía, no es un checkpoint autónomo estándar.
- Requiere la librería `neuralops` y su API específica (`load_surgeried_model`), lo que limita la portabilidad frente a stacks estándar como transformers, vLLM o llama.cpp.
- Riesgo de alucinación no cuantificado; al ser un modelo de 0,5B con atención lineal, la fidelidad factual en preguntas STEM puede degradarse.
- Resultados de benchmarks no verificados (`verified: false`), declarados por el autor.
- Licencia MIT: permite uso comercial, pero el modelo base subyacente puede tener condiciones adicionales que conviene revisar.
- No se documentan longitudes de contexto máximas ni comportamiento con entradas largas.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-refined-landmark-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `RefinedLandmarkAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/refined_landmark_attention.py
- Licencia MIT (NeuralOps): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
