# tahamajs/llava-qwen-0.5b-svd-projection-attention-scienceqa

## Resumen

`llava-qwen-0.5b-svd-projection-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención sobre 18 de sus 24 capas del decoder. Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps, una librería experimental de operadores y técnicas de compresión de atención. El modelo resuelve una pregunta muy concreta de ingeniería: qué ocurre cuando se sustituyen las proyecciones lineales de atención multi-cabeza por proyecciones factorizadas vía SVD en un VLM pequeño, y cuánto rendimiento se recupera mediante destilación de conocimiento posterior.

La arquitectura base combina un vision tower SigLIP congelado de 27 capas, un proyector MLP de 2 capas y un decoder Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y head_dim 64. La variante publicada congela el vision tower, el proyector, los MLPs, los embeddings y 6 capas "ancla" cuadráticas (índices 3, 7, 11, 15, 19 y 23), y solo modifica las proyecciones de self-attention de las 18 capas restantes. El artefacto serializado pesa 46,36 MB frente a los 1,66 GB del modelo base en FP16, una reducción del 97,3 %.

Su relevancia es fundamentalmente metodológica: sirve como referencia reproducible de cuánto degrada la factorización SVD de la atención en un VLM de 0,5B y de cómo la destilación de conocimiento recupera parte de esa pérdida (de 30,00 % a 43,75 % de accuracy en ScienceQA), aunque sin alcanzar el baseline del profesor (63,75 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA-interleave: SigLIP vision tower congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas; atención multi-cabeza con proyecciones factorizadas SVD en 18/24 capas (`SVDProjectionAttention`, familia `svd`) |
| Parametros totales | No disponible de forma explícita; el modelo base `llava-interleave-qwen-0.5b-hf` ronda los 0,5B y el artefacto guardado contiene 336 tensores de atención en FP16 (46,36 MB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se guardan en FP16; no se documentan variantes GGUF, AWQ, GPTQ ni INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, `weights_format=attention_only_fp16`), más `surgical_manifest.json`, `config.json`, `training_metrics.json` y ficheros de tokenizer |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM estándar con vision tower SigLIP de 27 capas congelado, proyector MLP de 2 capas y decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64). Sobre esa base se aplica una "cirugía de atención" con esquema `hybrid_3_1`: se sustituyen las proyecciones Q/K/V/O de self-attention en 18 de las 24 capas por proyecciones lineales factorizadas mediante descomposición en valores singulares (`SVDProjectionAttention`). Se conservan sin tocar 6 capas ancla cuadráticas en los índices 3, 7, 11, 15, 19 y 23, además de los MLPs, embeddings, layernorms del vision tower y el proyector multimodal. El checkpoint guardado incluye únicamente las 18 capas modificadas de self-attention más los layernorms del decoder entrenados (336 tensores).

El entrenamiento se realizó en dos etapas de destilación de conocimiento sobre el dataset `derek-thomas/ScienceQA` (subconjunto STEM con imagen, split de validación): 137 pasos en la etapa 1 y 166 en la etapa 2, 303 pasos totales, 120,1 segundos de entrenamiento en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de VRAM de 14.998 MB. La model card documenta correcciones respecto a una versión previa del operador: fallback Triton en `SVDProjectionLinear` para CPU/MPS, eliminación del uso indebido de `dir()` para detectar `is_cross`, eliminación del padding silencioso de salida (ahora lanza `RuntimeError` ante desajuste de formas), eliminación del casteo forzado a FP16 (delegando en autocast) y manejo nativo de GQA por SDPA cuando es posible.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a pregunta-respuesta visual.
- Razonamiento visual de tipo STEM sobre imágenes de ScienceQA (diagramas, figuras científicas, ilustraciones educativas).
- Formato conversacional con plantilla de chat (`chat_template.json` incluido).
- Evaluación declarada en la tarea `visual-question-answering` sobre el subconjunto con imagen de ScienceQA.
- Soporte multilingüe: limitado a inglés según la model card.
- No se documenta soporte de tool calling, function calling, modo agente, modo thinking, audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Evaluación comparativa de operadores de atención: el checkpoint permite medir de forma aislada el impacto de sustituir proyecciones densas por proyecciones SVD factorizadas en un VLM de 0,5B, usando ScienceQA como banco de pruebas reproducible con métricas de accuracy y perplejidad ya publicadas.
- Investigación en compresión de modelos multimodales: sirve como referencia para estudiar cuánto peso de atención puede eliminarse o factorizarse antes de degradar el razonamiento visual, dado que el artefacto guardado ocupa 46,36 MB frente a 1,66 GB del base.
- Destilación de conocimiento sobre modelos pequeños: el par de métricas pre-KD (30,00 % de accuracy) y post-KD (43,75 %) documenta el efecto de 303 pasos de destilación sobre un VLM de 0,5B, útil como línea base para experimentos de KD.
- Prototipado de asistentes educativos de ciencias en inglés: con 43,75 % de accuracy en ScienceQA, el modelo es adecuado para demos internas de QA visual sobre figuras STEM, no para uso en producción con usuarios finales.
- Docencia y reproducción de experimentos: el repositorio incluye `training_metrics.json`, `surgical_manifest.json` y telemetría completa (pasos, tiempo, VRAM pico) que permiten reproducir el pipeline de cirugía y destilación en una única RTX 3090.
- Auditoría de artefactos de compresión: el desglose byte a byte de los ficheros del repo facilita verificar qué componentes se guardan y cuáles se heredan del modelo base, útil en flujos de control de versiones de pesos quirúrgicos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validación) | 63,75 | 30,00 | 43,75 | +13,75 |
| Perplejidad (PPL) | 2,45 | 5,22 | 3,06 | -2,16 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El entrenamiento consumió un pico de 14.998 MB en una RTX 3090 (24 GB); la inferencia del modelo base de 0,5B en FP16 debería caber holgadamente en GPUs de 8-12 GB, pero el dato no está documentado.
- GPU recomendadas: el autor usó una NVIDIA GeForce RTX 3090 (24 GB) para el entrenamiento. No se documentan recomendaciones específicas para inferencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM, dado el tamaño de 0,5B del modelo base, aunque no está confirmado en la model card.
- Opciones de despliegue: el modelo se distribuye con la librería `neuralops` (no con `transformers` estándar); el quick start usa la API pública de NeuralOps Hub (`neuralops.hub`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El único dato temporal es la duración del entrenamiento (120,1 s para 303 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-svd-projection-attention-scienceqa` | ~0,5B (base) | No disponible | 43,75 % accuracy / 3,06 PPL (validación, subconjunto con imagen) | MIT | Hugging Face, librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (teacher) | ~0,5B | No disponible | 63,75 % accuracy / 2,45 PPL (según la model card) | No disponible en la información proporcionada | Hugging Face, `transformers` |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al modelo base del que deriva, que actúa como teacher en el proceso de destilación y supera al checkpoint quirúrgico en 20 puntos de accuracy y 0,61 de perplejidad.

## Limitaciones y advertencias

- Degradación significativa de rendimiento: el modelo pierde 20 puntos de accuracy frente al teacher (43,75 % vs. 63,75 %) y la perplejidad empeora de 2,45 a 3,06; no es apto para producción sin una evaluación adicional.
- Evaluación limitada: solo se reporta un benchmark (ScienceQA, subconjunto con imagen, split de validación) y los resultados están marcados como no verificados (`verified: false`).
- Idioma: únicamente inglés; no hay evidencia de capacidades multilingües.
- Sesgos: no se documentan análisis de sesgos, pero el entrenamiento se limita a ScienceQA, por lo que el modelo puede mostrar sesgos de dominio y vocabulario específicos de ese dataset.
- Riesgo de alucinación: no cuantificado; en un VLM de 0,5B con accuracy del 43,75 % en QA visual, la tasa de respuestas incorrectas es alta por construcción.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero el modelo base y el dataset de entrenamiento pueden tener sus propias condiciones que no se detallan en la información disponible.
- Dependencia de una librería no estándar: el checkpoint requiere `neuralops` y su Hub API; no se garantiza compatibilidad con `transformers`, vLLM u otros runtimes habituales.
- Contexto y cuantizaciones no documentados: no hay información sobre longitud de contexto máxima ni sobre variantes cuantizadas, lo que dificulta planificar despliegues.
- Artefacto parcial: el repositorio solo contiene los pesos de atención modificados (46,36 MB) y los ficheros de configuración; para inferencia es necesario cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el delta quirúrgico.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-projection-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_projection_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA (Hugging Face): https://huggingface.co/datasets/derek-thomas/ScienceQA
