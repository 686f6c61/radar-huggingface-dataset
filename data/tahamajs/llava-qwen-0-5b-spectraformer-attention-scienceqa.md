# tahamajs/llava-qwen-0.5b-spectraformer-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-spectraformer-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención (*attention surgery*) que sustituye parte de las capas de auto-atención cuadrática por un operador lineal denominado Spectraformer Attention. El autor es `tahamajs`, dentro del proyecto NeuralOps, y el modelo se publica bajo licencia MIT en Hugging Face.

El modelo está pensado como artefacto de investigación: no es un VLM de propósito general, sino una variante experimental de 0,5B de parámetros evaluada específicamente sobre el subconjunto con imágenes de ScienceQA (STEM, split de validación). Su interés radica en que demuestra una compresión agresiva del artefacto en disco (259,26 MB frente a 1,66 GB del base en FP16, un 84,8 % menos) manteniendo un rendimiento razonable tras destilación de conocimiento.

La arquitectura subyacente combina una torre visual SigLIP congelada, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64). De esas 24 capas, 18 han sido modificadas con Spectraformer Attention en un patrón híbrido `3_1`, dejando 6 capas de anclaje cuadráticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-Qwen (SigLIP vision tower + MLP projector + Qwen2 decoder de 24 capas, D=1024, H=16, head_dim=64) con atención lineal Spectraformer en 18/24 capas |
| Parametros totales | 0,5B (heredados del base `llava-interleave-qwen-0.5b-hf`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16, pesos delta de atención) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM LLaVA con torre visual SigLIP de 27 capas congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas. Sobre esa base se aplica una cirugía de atención que reemplaza la auto-atención cuadrática en 18 de las 24 capas por Spectraformer Attention, un mecanismo de atención lineal en tiempo exacto mediante kernelización con características aleatorias. Las 6 capas restantes (`[3, 7, 11, 15, 19, 23]`) se mantienen como anclas cuadráticas siguiendo el patrón `hybrid_3_1`. Los MLP, embeddings, torre visual y proyector permanecen congelados y excluidos del artefacto guardado.

El entrenamiento se realizó en dos etapas de destilación de conocimiento (KD) sobre el dataset `derek-thomas/ScienceQA`, con 295 pasos totales (129 en la etapa 1 y 166 en la etapa 2) y una duración de 120,2 segundos en una NVIDIA GeForce RTX 3090 (24 GB), con un pico de VRAM de 15.668 MB. El artefacto serializado contiene 516 tensores en `attention_weights.safetensors` (259,26 MB), acompañado de un `surgical_manifest.json` con esquema `neuralops.surgery/v2` y formato `attention_only_fp16`.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) en inglés.
- Respuesta a preguntas visuales sobre contenidos STEM (ScienceQA).
- Razonamiento visual de un solo turno orientado a elegir opciones de respuesta.
- Soporte de conversación multi-turno básica (pipeline `conversational` declarado en los tags).
- No se declara soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se declara soporte de audio ni de visión de vídeo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Evaluación comparativa de mecanismos de atención lineal: el modelo sirve como punto de referencia reproducible para medir el impacto de Spectraformer Attention frente a atención cuadrática en tareas VQA con un presupuesto de VRAM reducido (15,7 GB pico en RTX 3090).
- Investigación en destilación de conocimiento multimodal: el par de métricas pre-KD (42,50 % de accuracy, PPL 200,85) y post-KD (38,12 %, PPL 3,63) permite analizar la recuperación de perplejidad tras sustituir atención cuadrática por lineal.
- Prototipado de sistemas VQA de bajo coste en entornos con GPU consumer: al ocupar 259,26 MB en disco (frente a 1,66 GB del base), es viable cargarlo en portátiles con GPU de 8-12 GB para pruebas de concepto sobre ScienceQA.
- Auditoría de artefactos de compresión: el `surgical_manifest.json` y el `training_metrics.json` permiten verificar la topología de capas modificadas y reproducir la auditoría de pesos delta.
- Experimentos de ablación de capas de anclaje: el patrón `hybrid_3_1` con 6 capas cuadráticas fijas permite estudiar el efecto de la proporción lineal/cuadrática en el rendimiento final.
- Educación asistida en ciencias: con las debidas cautelas por su accuracy del 38,12 %, puede usarse como demostración de asistencia visual en preguntas STEM de opción múltiple.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Teacher baseline | Pre-KD (zero-shot) | Post-KD (final) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) en ScienceQA (Image-Bearing STEM Subset, validation) | 63,75 | 42,50 | 38,12 | -4,38 |
| Perplejidad (PPL) en ScienceQA (Image-Bearing STEM Subset, validation) | 2,45 | 200,85 | 3,63 | -197,22 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento consumió un pico de 15.668 MB en una RTX 3090; la inferencia con pesos FP16 de 0,5B más la torre SigLIP debería situarse por debajo de 4-6 GB, aunque no se han publicado mediciones específicas de inferencia.
- GPU recomendadas: NVIDIA GeForce RTX 3090 (24 GB) fue la GPU usada en el entrenamiento; cualquier GPU con al menos 8 GB debería ser suficiente para inferencia en FP16.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares (dato no verificado experimentalmente).
- Opciones de despliegue: el modelo se carga mediante `neuralops.hub.load_surgeried_model`; no se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy ScienceQA (val, image subset) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-spectraformer-attention-scienceqa` | 0,5B | No disponible | 38,12 % (post-KD) | MIT | Hugging Face (68 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base, teacher) | 0,5B | No disponible | 63,75 % (teacher baseline) | No disponible en la informacion | Hugging Face |
| Variante pre-KD del mismo checkpoint | 0,5B | No disponible | 42,50 % (zero-shot) | MIT | No disponible como repo separado |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La accuracy final (38,12 %) es 25,63 puntos inferior al teacher baseline (63,75 %) y 4,38 puntos inferior al estado pre-KD, lo que indica una pérdida sustancial de capacidad tras la cirugía de atención y la destilación.
- El modelo solo está evaluado en el subconjunto con imágenes de ScienceQA en validación; no hay evidencia de generalización a otras tareas VQA.
- El idioma soportado es únicamente inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación elevado en un modelo de 0,5B con atención lineal: la perplejidad post-KD (3,63) sigue siendo superior a la del teacher (2,45).
- El artefacto guardado contiene únicamente los pesos delta de atención (259,26 MB); es necesario cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el checkpoint completo.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación fuera de ScienceQA desaconseja su despliegue en producción sin validación adicional.
- Los resultados del model-index están marcados como `verified: false`, por lo que no han sido auditados de forma independiente.
- No se declara compatibilidad con ecosistemas estándar de inferencia (vLLM, llama.cpp, Ollama, TGI), lo que limita su integración en pipelines convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-spectraformer-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación SpectraformerAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/spectraformer_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
