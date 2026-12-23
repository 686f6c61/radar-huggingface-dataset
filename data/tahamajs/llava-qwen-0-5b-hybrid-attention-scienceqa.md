# tahamajs/llava-qwen-0.5b-hybrid-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-hybrid-attention-scienceqa` es un checkpoint experimental de visión-lenguaje derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante la técnica de "attention surgery" del proyecto NeuralOps. El autor sustituye el mecanismo de atención estándar por una variante híbrida denominada `HybridAttention` (softmax + atención lineal con fusión dinámica por cabeza) en 18 de las 24 capas del decodificador Qwen2, manteniendo 6 capas cuadráticas como anclas. El modelo se ha destilado sobre el subconjunto con imágenes de ScienceQA para responder preguntas visuales de tipo STEM.

El resultado es un artefacto muy compacto: los pesos serializados ocupan 180,79 MB en safetensors FP16, frente a los 1,66 GB del modelo base completo (una reducción del 89,4 %). Es relevante como prueba de concepto de que es posible aplicar cirugía de atención y destilación de conocimiento sobre un VLM pequeño en una única GPU de consumo (RTX 3090, 24 GB) y obtener una precisión del 58,75 % en ScienceQA (validation), partiendo de un 33,12 % en zero-shot y con un techo de profesor del 63,75 %.

El modelo está pensado para investigación y experimentación en eficiencia de atención multimodal, no como un VLM de propósito general listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención híbrida en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de ~0,5B y los pesos serializados son 180,79 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta quirúrgico en FP16) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`: un VLM con torre de visión SigLIP congelada, proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y `head_dim` de 64. La cirugía reemplaza la auto-atención en 18 de las 24 capas por `HybridAttention`, que combina atención softmax con atención lineal y una fusión dinámica con compuerta por cabeza. Las 6 capas restantes (`[3, 7, 11, 15, 19, 23]`) se mantienen cuadráticas como anclas. La torre de visión, el proyector, los MLP del decodificador y los embeddings permanecen congelados; solo se modifican y guardan las capas `self_attn` intervenidas y los layernorms del decodificador.

El entrenamiento se realizó mediante destilación offline con la arquitectura de caché de representaciones de NeuralOps, sobre el dataset `derek-thomas/ScienceQA` (subconjunto con imágenes, split de validación). Se ejecutaron 175 pasos de optimización (5 en la etapa 1 y 170 en la etapa 2) en 120,2 segundos, con un pico de VRAM de 22 236 MB en una NVIDIA GeForce RTX 3090. El autor reporta 0 MB de VRAM del profesor en GPU gracias a la caché offline de representaciones.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre contenidos STEM con imágenes, en el dominio de ScienceQA.
- Generación de texto conversacional en inglés con formato de chat (`chat_template.json` incluido).
- Razonamiento multimodal básico de opción múltiple: el prompt de ejemplo pide responder con la letra de la opción.
- Capacidad de atención híbrida (softmax + lineal con compuerta dinámica por cabeza) en 18 capas, orientada a eficiencia computacional.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento ni capacidades de audio.

## Casos de uso

- Investigación en eficiencia de atención: el modelo sirve como banco de pruebas para comparar `HybridAttention` frente a atención cuadrática estándar en tareas VQA, midiendo precisión y perplejidad sobre ScienceQA.
- Evaluación de destilación de conocimiento: permite reproducir el experimento de destilación offline con caché de representaciones y medir la brecha frente al profesor (58,75 % vs. 63,75 %).
- Prototipado de VLM de bajo coste: con solo 180,79 MB de pesos, cabe en entornos con poca VRAM y sirve para validar pipelines de imagen-texto antes de escalar a modelos mayores.
- Educación asistida en ciencias: respuesta a preguntas de opción múltiple con apoyo de figuras, útil como demostración de VQA STEM en inglés.
- Benchmarking de cirugía de atención: comparar variantes del zoo de NeuralOps (`hybrid_3_1`, etc.) sobre el mismo dataset y hardware.
- Despliegue en GPU de consumo para experimentos: entrenamiento e inferencia caben en una RTX 3090 y, presumiblemente, en GPUs con 12-16 GB en FP16.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split de validación:

| Metrica | Profesor (baseline) | Zero-shot / pre-KD | Final / post-KD | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 33,12 | 58,75 | +25,63 |
| Perplejidad | 2,45 | 6,30 | 2,28 | -4,02 |

Telemetría de entrenamiento reportada: 175 pasos, 120,2 s, pico de 22 236 MB de VRAM en RTX 3090.

## Requisitos de hardware

- Pesos serializados: 180,79 MB en FP16 (`attention_weights.safetensors`), más tokenizador y configuración (paquete total de 195,98 MB).
- VRAM de inferencia: no disponible de forma explícita; al derivar de un modelo de ~0,5B, la inferencia en FP16 debería requerir del orden de 1-2 GB, aunque el dato no está confirmado por el autor.
- Entrenamiento: documentado en NVIDIA GeForce RTX 3090 (24 GB) con pico de 22 236 MB.
- GPU recomendadas: RTX 3090 para entrenamiento; para inferencia, cualquier GPU con suficiente VRAM para un VLM de ~0,5B (no se especifican modelos concretos).
- Cabe en GPU de consumo: sí, según la telemetría de entrenamiento en RTX 3090.
- Opciones de despliegue: el autor usa la librería `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-hybrid-attention-scienceqa` | ~0,5B (delta de 180,79 MB) | No disponible | 58,75 % accuracy (validation) | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0,5B | No disponible | 63,75 % accuracy (profesor, según el autor) | No disponible en la información | Hugging Face |
| Otras variantes del zoo NeuralOps | No disponible | No disponible | No disponible | MIT (según el repo NeuralOps) | No disponible |

## Limitaciones y advertencias

- El modelo está especializado en ScienceQA (subconjunto con imágenes) y en inglés; su rendimiento fuera de ese dominio no está evaluado.
- Los resultados de benchmarks son declarados por el autor y están marcados como `verified: false`; no han sido verificados de forma independiente.
- El checkpoint es un delta quirúrgico: requiere cargarse con la librería `neuralops` y el modelo base; no es un paquete autónomo estándar de transformers.
- La atención híbrida solo se aplica en 18 de 24 capas; el comportamiento en contextos largos no está documentado.
- Riesgo de alucinación inherente a un VLM de ~0,5B; no se han publicado evaluaciones de sesgo ni de robustez.
- Licencia MIT, pero el enlace de licencia apunta al repositorio NeuralOps; conviene verificar los términos del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` antes de uso comercial.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines de producción complejos.
- El modelo se creó en noviembre de 2026 y se actualizó en diciembre de 2026; el ecosistema de la librería `neuralops` es poco conocido y puede afectar a la mantenibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-hybrid-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de HybridAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/hybrid_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
