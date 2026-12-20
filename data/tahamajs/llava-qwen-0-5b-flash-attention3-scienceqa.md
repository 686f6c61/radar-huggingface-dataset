# tahamajs/llava-qwen-0.5b-flash-attention3-scienceqa

## Resumen

`llava-qwen-0.5b-flash-attention3-scienceqa` es un checkpoint multimodal de tipo vision-language model (VLM) publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se construye sobre `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas) y aplica una "cirugía de atención" que reemplaza el mecanismo de atención en 18 de las 24 capas del decodificador por una implementación de FlashAttention-3, manteniendo seis capas ancla con atención cuadrática.

El modelo está afinado mediante destilación de conocimiento sobre el subconjunto con imágenes del dataset ScienceQA, orientado a razonamiento visual de preguntas STEM. Su relevancia práctica radica en el enfoque de compresión: el artefacto serializado de pesos ocupa 147,61 MB frente a los 1,66 GB del modelo base en FP16 (una reducción del 91,3 %), lo que permite desplegar un VLM funcional en hardware de consumo. El autor declara una precisión del 60,62 % en el split de validación de ScienceQA, frente al 63,75 % del modelo profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos serializados en FP16 safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), delta quirúrgico en `attention_weights.safetensors` |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM compuesto por una torre de visión SigLIP congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y dimensión de cabeza 64. La intervención quirúrgica reemplaza el mecanismo de atención en 18 de las 24 capas del decodificador por FlashAttention-3 (registro `flash_attention3`, familia `fast_kernels`), empleando un patrón híbrido `hybrid_3_1` en el que se conservan seis capas ancla con atención cuadrática en los índices [3, 7, 11, 15, 19, 23]. Las capas modificadas y serializadas son las `self_attn` de esas 18 capas más los layernorm del decodificador; la torre de visión, el proyector, los MLP del decodificador y los embeddings permanecen congelados y excluidos del artefacto.

El ajuste se realizó mediante destilación de conocimiento offline con la arquitectura de caché de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA`. El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) con 237 pasos de optimización (90 en etapa 1 y 147 en etapa 2), una duración de 120,3 segundos y un pico de VRAM de 17.708 MB. El autor declara que la destilación se hizo con 0 MB de VRAM dedicada al profesor, gracias al esquema de caché offline.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM, especialmente en el formato de opción múltiple de ScienceQA.
- Razonamiento visual multimodal básico sobre figuras y diagramas científicos.
- Conversación multi-turno mediante plantilla de chat (`chat_template.json`).
- Capacidad de ejecución con kernels de atención eficientes (FlashAttention-3) en las capas modificadas.
- No se documentan capacidades de tool calling, function calling, agentes, matemáticas avanzadas, audio ni modo de razonamiento extendido.

## Casos de uso

- Evaluación de técnicas de cirugía de atención: el checkpoint sirve como referencia reproducible para comparar FlashAttention-3 frente a atención cuadrática en un VLM pequeño, gracias al manifiesto quirúrgico y a las métricas de destilación incluidas.
- Tutoría educativa de ciencias: responder preguntas STEM con imagen asociada en el formato de ScienceQA, aprovechando el ajuste específico sobre ese dataset.
- Despliegue en hardware de consumo: al ocupar 147,61 MB en pesos, el modelo puede cargarse en GPUs de gama media o incluso en entornos con poca VRAM para prototipos de VQA.
- Investigación en destilación de conocimiento: el paquete incluye métricas de profesor, pre-KD y post-KD, útil para estudiar la recuperación de precisión tras compresión.
- Clasificación de preguntas visuales de opción múltiple: integrar el modelo en pipelines de evaluación automática de exámenes con figuras.
- Base para fine-tuning posterior: al estar bajo licencia MIT y con un artefacto pequeño, puede usarse como punto de partida para tareas visuales específicas de dominio.
- Pruebas de integración con la librería NeuralOps: validar la API `load_surgeried_model` y el formato de manifiesto quirúrgico en entornos de desarrollo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split de validación:

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 32,50 | 60,62 | +28,12 |
| Perplexity | 2,45 | 5,12 | 2,41 | -2,71 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 147,61 MB en FP16, por lo que la inferencia completa con torre de visión y decodificador debería caber holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con pico de 17.708 MB, pero la inferencia requiere mucho menos.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060 y superiores; no se proporcionan cifras exactas de inferencia.
- Opciones de despliegue: la librería NeuralOps (`neuralops.hub.load_surgeried_model`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-flash-attention3-scienceqa` | ~0,5B | No disponible | 60,62 % accuracy (val, declarado) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % accuracy (profesor, declarado) | No disponible en la información | Hugging Face |
| Otros VLM pequeños (p. ej. familia LLaVA-Qwen 0.5B) | ~0,5B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa se limita al modelo base y a la categoría general de VLM de ~0,5B; no se dispone de datos de benchmarks de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está especializado en ScienceQA; el rendimiento fuera de ese dominio no está evaluado y probablemente sea inferior.
- La precisión post-KD (60,62 %) es inferior a la del profesor (63,75 %), por lo que existe una pérdida de calidad respecto al modelo original.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a modelos de 0,5B, especialmente en preguntas visuales abiertas.
- Los benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor.
- El modelo requiere la librería NeuralOps para cargar el artefacto quirúrgico; no es un checkpoint estándar de transformers y puede no funcionar con herramientas convencionales.
- La licencia MIT se aplica al paquete, pero el modelo base puede tener condiciones adicionales no detalladas en la información disponible.
- No se documentan sesgos específicos, pero al estar entrenado solo con ScienceQA, el sesgo de dominio es relevante para producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-flash-attention3-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de FlashAttention-3 en NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/flash_attention3.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
