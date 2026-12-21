# tahamajs/llava-qwen-0.5b-salt-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-salt-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una técnica de "cirugía de atención" denominada SALTAttention (familia SVD), publicada dentro del proyecto NeuralOps del autor tahamajs. El modelo combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas y 0,5B parámetros, y sustituye las proyecciones lineales de atención en 18 de las 24 capas por módulos SALTLinear comprimidos.

El objetivo del checkpoint no es competir en rendimiento con modelos frontera, sino demostrar un flujo de compresión y destilación de conocimiento sobre un VLM pequeño: el artefacto de pesos serializado ocupa 46,40 MB frente a los 1,66 GB del modelo base en FP16 (una reducción del 97,3 %). Se ha evaluado en el subconjunto con imágenes de ScienceQA (split de validación), donde obtiene un 33,12 % de exactitud y una perplejidad de 3,04.

Su relevancia es experimental y metodológica: sirve como referencia reproducible de cómo aplicar técnicas de atención eficiente y destilación a un VLM de 0,5B, con telemetría completa de entrenamiento (295 pasos, 120,4 s, 16,5 GB de VRAM pico en una RTX 3090).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con módulos SALTAttention en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5B (el artefacto delta serializado contiene 606 tensores y pesa 46,40 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos delta en FP16 safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, delta quirúrgico en FP16) + `surgical_manifest.json` (schema `neuralops.surgery/v2`) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, una arquitectura LLaVA interleaved con torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim de 64. La intervención quirúrgica sustituye las proyecciones lineales estándar de atención por módulos SALTLinear en 18 de las 24 capas, siguiendo un patrón `hybrid_3_1`: se conservan 6 capas de atención cuadrática como anclas en los índices [3, 7, 11, 15, 19, 23]. Los componentes modificados y guardados son las `self_attn` de esas 18 capas y los layernorms del decodificador entrenados; el resto (torre de visión, proyector, MLPs y embeddings) permanece congelado y excluido del artefacto.

El entrenamiento se realizó en dos etapas de destilación de conocimiento (133 y 162 pasos, 295 en total) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 16.489 MB de VRAM y una duración total de 120,4 segundos. La técnica SALTAttention emplea SVD ponderado por Fisher, gamma sensible a la atención y rango adaptativo (variante SALT-F), según la model card. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA`, en su subconjunto con imágenes del split de validación. El autor reporta una mejora tras la destilación: la exactitud pasa del 31,25 % en zero-shot al 33,12 % final (+1,87 puntos) y la perplejidad baja de 14,07 a 3,04.

## Capacidades

- Generación de texto condicionada a imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual básico sobre figuras, diagramas y preguntas de opción múltiple del dominio ScienceQA.
- Formato conversacional con plantilla de chat incluida (`chat_template.json`).
- Procesamiento de imagen mediante preprocesador SigLIP configurado en el repositorio.
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni vídeo.

## Casos de uso

- Evaluación reproducible de técnicas de atención eficiente: el checkpoint permite comparar directamente el efecto de SALTAttention frente al modelo base en un benchmark controlado (ScienceQA con imágenes), gracias a la telemetría y al manifiesto quirúrgico incluidos.
- Prototipado de asistentes educativos STEM en inglés: puede responder preguntas de opción múltiple sobre figuras y diagramas científicos, aunque con una exactitud del 33,12 % que lo limita a demostraciones y no a producción.
- Investigación en compresión de VLMs: el artefacto delta de 46,40 MB (97,3 % menor que el base en FP16) sirve como caso de estudio para pipelines de destilación y cirugía de pesos en modelos de 0,5B.
- Pruebas de integración de la librería NeuralOps: el repositorio incluye el flujo `load_surgeried_model` y el manifiesto `neuralops.surgery/v2`, útil para validar herramientas de carga de checkpoints quirúrgicos.
- Experimentos académicos sobre destilación de conocimiento en modelos pequeños: la comparativa teacher (63,75 % de exactitud) frente a student (33,12 %) documenta la brecha de rendimiento tras la cirugía y el ajuste.
- Inferencia en entornos con recursos muy limitados: al ser un modelo de 0,5B con pesos delta pequeños, es viable en GPUs de consumo para tareas de demostración de VQA en inglés.

## Benchmarks y rendimiento

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Exactitud ScienceQA (%) | 63,75 | 31,25 | 33,12 | +1,87 |
| Perplejidad | 2,45 | 14,07 | 3,04 | -11,03 |

Los resultados corresponden al subconjunto con imágenes de ScienceQA (`derek-thomas/ScienceQA`, split de validación) y están declarados por el autor en el `model-index` de la model card, con el campo `verified: false`. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- El entrenamiento se realizó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 16.489 MB de VRAM y 120,4 segundos de duración total (295 pasos).
- Al tratarse de un modelo base de 0,5B con pesos delta de 46,40 MB, la inferencia en FP16 debería caber holgadamente en GPUs de consumo (RTX 3060, RTX 4060, RTX 4090), aunque no se publican cifras exactas de VRAM para inferencia.
- Opciones de despliegue: la model card documenta la API pública de NeuralOps (`neuralops.hub.load_surgeried_model`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay variantes GGUF publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-salt-attention-scienceqa` | ~0,5B (delta de 46,40 MB) | No disponible | 33,12 % exactitud (validación, subconjunto con imágenes) | MIT | Hugging Face, librería NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | ~0,5B | No disponible | No disponible en la información proporcionada | No disponible en la información proporcionada | Hugging Face |
| Teacher baseline citado por el autor | No disponible | No disponible | 63,75 % exactitud | No disponible | No disponible |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoría (por ejemplo, otros VLMs de 0,5B) más allá del modelo base y el teacher reportado por el autor.

## Limitaciones y advertencias

- Exactitud baja: 33,12 % en ScienceQA, muy por debajo del teacher (63,75 %), lo que descarta su uso en producción para tareas STEM reales.
- Solo inglés: el modelo está etiquetado únicamente con `en`; no hay evidencia de capacidades multilingües.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado explícitamente; en un VLM de 0,5B con destilación agresiva es esperable un riesgo elevado, pero no hay mediciones publicadas.
- Restricciones de licencia: MIT, permite uso comercial según la licencia, aunque el modelo base y el dataset ScienceQA tienen sus propias condiciones que deben verificarse por separado.
- Caveat de producción: el checkpoint es un artefacto delta quirúrgico (`attention_only_fp16`) que requiere cargarse con la librería NeuralOps y el manifiesto `surgical_manifest.json`; no es un checkpoint autónomo estándar de Transformers.
- Longitud de contexto no documentada, lo que impide planificar escenarios de contexto largo.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-salt-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación SALTAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/salt_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
