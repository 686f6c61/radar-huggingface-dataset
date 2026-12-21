# tahamajs/llava-qwen-0.5b-svd-linear-attention-scienceqa

## Resumen

llava-qwen-0.5b-svd-linear-attention-scienceqa es un checkpoint experimental de vision-lenguaje derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una técnica de "cirugía de atención" (attention surgery) que sustituye la atención cuadrática estándar por una atención lineal factorizada con SVD (`SVDLinearAttention`, con gating de decaimiento exponencial opcional). Lo publica el autor tahamajs dentro del proyecto NeuralOps, una librería y "zoo" de operadores de atención alternativos.

El modelo no es un VLM completo autocontenido: el repositorio almacena únicamente los pesos delta de las capas de atención modificadas (`attention_weights.safetensors`, 80,71 MB) junto con el manifiesto quirúrgico, la configuración y el tokenizador. Para ejecutarlo hay que cargarlo con la API de NeuralOps (`load_surgeried_model`), que reconstruye el modelo a partir del checkpoint base congelado.

Su relevancia es fundamentalmente metodológica: demuestra que es posible reemplazar 18 de las 24 capas de atención del decoder Qwen2 por atención lineal SVD y recuperar buena parte del rendimiento perdido mediante destilación de conocimiento (de 31,87 % a 50,62 % de accuracy en ScienceQA), reduciendo el artefacto de pesos en un 95,3 % respecto al base en FP16. Es un caso de estudio de compresión y eficiencia de atención, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con 18/24 capas de atención sustituidas por SVDLinearAttention (esquema híbrido `hybrid_3_1`) |
| Parametros totales | No disponible de forma explícita; el modelo base es Qwen2 de 0,5B (aprox. 500M en el decoder) más el vision tower SigLIP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos delta se serializan en FP16; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta de atención en FP16, `attention_weights.safetensors`, 426 tensores) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre de visión SigLIP congelada, proyector MLP de dos capas y decoder Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y head_dim 64. La intervención quirúrgica reemplaza las capas de self-attention en 18 de las 24 capas del decoder (patrón `hybrid_3_1`), dejando 6 capas de atención cuadrática como anclas en los índices [3, 7, 11, 15, 19, 23]. La nueva operación, `SVDLinearAttention`, es una atención lineal factorizada mediante SVD con gating de decaimiento exponencial opcional. Se congelan el vision tower, el proyector, los MLP del decoder, los embeddings y las capas ancla; solo se entrenan las atenciones modificadas y los layernorms del decoder.

El entrenamiento se hizo en dos etapas de destilación de conocimiento sobre el subconjunto de ScienceQA con imágenes (split de validación), con 293 pasos totales (133 en etapa 1, 160 en etapa 2), 120,1 segundos de duración y un pico de VRAM de 16264 MB en una RTX 3090. El resultado: la accuracy pasa de 31,87 % en zero-shot previo a la destilación a 50,62 % tras ella (delta de +18,75 puntos), y la perplejidad cae de 607,29 a 2,73 (delta de -604,56). El profesor de referencia alcanza 63,75 % de accuracy y 2,45 de perplejidad, por lo que el estudiante queda a unos 13 puntos del techo del profesor. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset más allá de ScienceQA.

## Capacidades

- Respuesta a preguntas visuales (VQA) sobre imágenes con contenido STEM, orientada al formato de ScienceQA (pregunta + opciones, respuesta con letra de opción).
- Generación de texto condicionada a imagen mediante el pipeline `image-text-to-text`.
- Razonamiento multimodal básico sobre figuras y diagramas científicos, limitado por el tamaño del modelo (0,5B) y por el entrenamiento específico en ScienceQA.
- Soporte de conversación multi-turno según la plantilla de chat incluida (`chat_template.json`), aunque no hay evidencia de evaluación en diálogo abierto.
- Capacidad multilingüe: solo inglés declarado.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explícito (etiquetas think), audio ni agentes multi-paso.

## Casos de uso

- Investigación en eficiencia de atención: comparar el rendimiento de `SVDLinearAttention` frente a atención cuadrática en un VLM pequeño usando ScienceQA como banco de pruebas reproducible, con el manifiesto quirúrgico y las métricas de entrenamiento incluidos en el repo.
- Prototipado de compresión de modelos multimodales: evaluar el impacto de sustituir 18/24 capas de atención por una variante lineal factorizada y medir la recuperación vía destilación de conocimiento, partiendo del delta de 80,71 MB frente a los 1,66 GB del base.
- Experimentos académicos de atención lineal en visión-lenguaje: usar el checkpoint como línea base para estudiar el compromiso entre coste computacional y precisión en tareas STEM con imagen.
- Evaluación de pipelines de carga quirúrgica: probar la API `load_surgeried_model` de NeuralOps y el formato `neuralops.surgery/v2` para validar flujos de reconstrucción de modelos a partir de pesos delta.
- Docencia y demostraciones sobre destilación de conocimiento: ilustrar con cifras concretas (31,87 % → 50,62 % de accuracy; PPL 607,29 → 2,73) cómo la KD recupera capacidad tras una cirugía agresiva de arquitectura.
- Benchmarking de operadores de atención en el "attention zoo": comparar `svd_linear_attention` con otros operadores del mismo zoo bajo el mismo protocolo de evaluación en ScienceQA.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (base) | Zero-shot pre-KD | Final post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (subconjunto STEM con imagen, validación) | 63,75 | 31,87 | 50,62 | +18,75 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validación) | 2,45 | 607,29 | 2,73 | -604,56 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento usó un pico de 16264 MB en una RTX 3090 (24 GB). Al tratarse de un modelo de 0,5B con torre de visión SigLIP, la inferencia en FP16 debería caber holgadamente en GPUs consumer de 8-12 GB, aunque el dato no está documentado.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para inferencia en FP16; el autor entrenó en NVIDIA GeForce RTX 3090.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 (8 GB) o superiores, si bien no hay mediciones publicadas.
- Opciones de despliegue: la única vía documentada es la API de NeuralOps (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y al ser pesos delta sobre un modelo base no son directamente cargables por esos motores.
- Latencia y throughput: no disponibles. El único dato de telemetría es el tiempo de entrenamiento (120,1 s para 293 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-svd-linear-attention-scienceqa | ~0,5B (decoder) + SigLIP | No disponible | 50,62 % accuracy (validación, subconjunto con imagen) | MIT | Hugging Face (delta de pesos, requiere NeuralOps) |
| llava-hf/llava-interleave-qwen-0.5b-hf (base/profesor) | ~0,5B (decoder) + SigLIP | No disponible | 63,75 % accuracy (mismo split, según el autor) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B (p. ej. variantes LLaVA-Qwen pequeñas) | ~0,5B | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se han proporcionado datos de otros VLM comparables en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene un modelo completo: solo incluye los pesos delta de atención (80,71 MB) y metadatos; es imprescindible descargar el checkpoint base `llava-hf/llava-interleave-qwen-0.5b-hf` y usar la librería NeuralOps para reconstruirlo.
- Rendimiento muy por debajo del profesor: 50,62 % frente a 63,75 % de accuracy en ScienceQA, una brecha de unos 13 puntos que limita su uso en aplicaciones reales.
- Entrenado y evaluado exclusivamente en ScienceQA (subconjunto STEM con imagen); no hay evidencia de generalización a otras tareas visuales o dominios.
- Solo inglés declarado; no hay soporte multilingüe documentado.
- Riesgo de alucinación no cuantificado; al ser un modelo de 0,5B con entrenamiento específico, la fiabilidad fuera de distribución es baja.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`).
- No se documenta la longitud de contexto, lo que impide planificar despliegues con entradas largas.
- La licencia MIT aplica al artefacto publicado; deben revisarse las condiciones del modelo base y del dataset ScienceQA para uso comercial en producción.
- No hay soporte documentado de tool calling ni de integración con motores de inferencia estándar (vLLM, llama.cpp, TGI), lo que complica su despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-svd-linear-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/svd_linear_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
