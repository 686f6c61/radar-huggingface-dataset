# tahamajs/llava-qwen-0.5b-full-attention-scienceqa

## Resumen

`llava-qwen-0.5b-full-attention-scienceqa` es un checkpoint multimodal de tipo vision-language model publicado por el usuario `tahamajs` dentro del proyecto NeuralOps, un marco de "attention surgery" que sustituye operadores de atención en modelos preentrenados. El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas y 0,5B de parámetros) y aplica un operador de atención densa estándar (`full_attention`, scaled dot-product attention) sobre 18 de las 24 capas del decodificador, dejando seis capas ancla sin modificar en un patrón `hybrid_3_1`.

El objetivo declarado es evaluar el impacto de la cirugía de atención y la destilación de conocimiento sobre razonamiento visual en el subconjunto con imagen del benchmark ScienceQA. El autor reporta una precisión del 66,88 % y una perplejidad de 2,17 en el split de validación, frente a un 63,75 % del modelo docente de referencia, tras una destilación de 229 pasos ejecutada en una única RTX 3090.

Es relevante ahora porque ilustra una técnica de compresión y especialización agresiva: el artefacto de pesos serializado ocupa 147,61 MB frente a los 1,66 GB del modelo base en FP16 (una reducción del 91,3 %), lo que permite desplegar un VLM funcional en hardware de consumo. No obstante, el modelo está especializado exclusivamente en preguntas de ciencia con imagen y no es un asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); atención densa estándar en 18/24 capas, patrón híbrido 3:1 con capas ancla en [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5B (Qwen2 de 0,5B más torre SigLIP) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos serializados están en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 147,61 MB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LLaVA interleaved: una torre de visión SigLIP congelada de 27 capas que alimenta un proyector MLP de dos capas, seguido de un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y `head_dim` de 64. La cirugía de atención reemplaza las capas `self_attn` de 18 de las 24 capas del decodificador por el operador `full_attention` (scaled dot-product attention estándar, familia densa), preservando seis capas ancla cuadráticas en los índices 3, 7, 11, 15, 19 y 23 según el esquema `hybrid_3_1`. También se entrenan las `layernorm` del decodificador. Permanecen congelados la torre de visión, el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 de 24 GB, con 229 pasos de optimización (87 en la etapa 1 y 142 en la etapa 2), una duración total de 120,1 segundos y un pico de VRAM de 17 678 MB. El conjunto de datos es `derek-thomas/ScienceQA`, en su subconjunto con imagen. No se documenta el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Respuesta a preguntas visuales (visual question answering) sobre imágenes de contenido científico y STEM.
- Generación de texto condicionada a imagen en formato conversacional (`image-text-to-text`).
- Razonamiento multimodal de un solo turno orientado a selección de opción en preguntas tipo test de ScienceQA.
- Soporte de plantilla de chat (`chat_template.json` incluido en el repositorio).
- Capacidad multilingüe limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni otras modalidades.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el checkpoint sirve como referencia reproducible para comparar operadores de atención alternativos dentro del zoo de NeuralOps sobre la misma tarea y el mismo dataset.
- Investigación en destilación de conocimiento multimodal: permite estudiar cómo un estudiante de 0,5B recupera y supera la precisión de su docente (de 32,50 % en zero-shot a 66,88 % tras destilación) con un presupuesto de entrenamiento de 120 segundos en una sola GPU.
- Prototipado de asistentes educativos de ciencias: el modelo puede responder preguntas de opción múltiple sobre figuras y diagramas científicos en inglés, adecuado para demos de bajo coste en aulas o plataformas de e-learning.
- Despliegue en hardware de consumo: con un artefacto de pesos de 147,61 MB, es viable ejecutar inferencia en GPUs de gama media o incluso en entornos con VRAM reducida para experimentos de visión-lenguaje.
- Validación de pipelines de compresión de modelos: el manifiesto quirúrgico (`surgical_manifest.json`) y las métricas de telemetría permiten auditar qué componentes se modificaron y verificar la reproducibilidad del proceso.
- Benchmarking interno de VLMs pequeños: sirve como línea base especializada en ScienceQA para comparar frente a modelos generalistas de tamaño similar en tareas de razonamiento visual STEM.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Docente (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto con imagen, validacion) | 63,75 | 32,50 | 66,88 | +34,38 |
| Perplejidad (PPL) en ScienceQA (subconjunto con imagen, validacion) | 2,45 | 5,12 | 2,17 | -2,95 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,5B y el artefacto de pesos serializado ocupa 147,61 MB en FP16, por lo que la inferencia completa con torre de visión debería caber holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 17 678 MB durante la destilación; para inferencia se espera un requisito muy inferior.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-8 GB de VRAM, dado el tamaño del modelo base (0,5B) y el artefacto de 147,61 MB.
- Opciones de despliegue: el repositorio usa la librería `neuralops` con la API `neuralops.hub.load_surgeried_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-full-attention-scienceqa` | 0,5B (base) | No disponible | 66,88 % accuracy en ScienceQA (subconjunto con imagen, validacion) | MIT | Hugging Face (45 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | 0,5B | No disponible | 63,75 % accuracy en ScienceQA según el autor (docente baseline) | No disponible | Hugging Face |
| Otros VLMs de 0,5B (p. ej. variantes LLaVA-Qwen) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado y evaluado únicamente en el subconjunto con imagen de ScienceQA; su comportamiento fuera de preguntas de ciencia con figura no está documentado.
- Idioma: solo inglés; no hay soporte multilingüe declarado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; en tareas abiertas el riesgo es desconocido.
- Métricas no verificadas: los resultados de accuracy y perplejidad están marcados como `verified: false` en el `model-index`.
- Dependencia de la librería `neuralops`: el checkpoint requiere la API `neuralops.hub.load_surgeried_model` y no es directamente cargable con `transformers` estándar, lo que limita su portabilidad.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que debe verificarse antes de producción.
- Artefacto quirúrgico parcial: los pesos serializados contienen solo el delta de las capas modificadas (18/24 capas de atención y layernorms); es necesario el modelo base para la inferencia completa.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos extensos.
- Sin soporte documentado de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-full-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
