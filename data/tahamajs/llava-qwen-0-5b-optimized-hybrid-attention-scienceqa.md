# tahamajs/llava-qwen-0.5b-optimized-hybrid-attention-scienceqa

## Resumen
`tahamajs/llava-qwen-0.5b-optimized-hybrid-attention-scienceqa` es un checkpoint multimodal de tipo imagen-texto a texto derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor `tahamajs` dentro de su proyecto NeuralOps. El modelo aplica una "cirugía de atención" (*attention surgery*) sobre el decodificador Qwen2 de 0,5 mil millones de parámetros: sustituye la atención cuadrática completa por un operador híbrido denominado OptimizedHybridAttention en 18 de las 24 capas, manteniendo seis capas de anclaje con atención completa. El objetivo es reducir el coste computacional y el tamaño del artefacto de pesos sin perder demasiada precisión en razonamiento visual sobre ScienceQA.

El checkpoint se ha ajustado mediante destilación de conocimiento (*knowledge distillation*) sobre el subconjunto con imágenes de ScienceQA y se distribuye como un delta de pesos de solo atención en FP16 (`attention_weights.safetensors`, 261,94 MB) acompañado de un manifiesto quirúrgico (`surgical_manifest.json`). El autor declara una precisión del 58,13 % en validación, frente al 34,38 % del estado previo a la destilación y al 63,75 % del modelo profesor, lo que supone una recuperación de 23,75 puntos. Es relevante para desarrolladores interesados en técnicas de compresión estructural de modelos visión-lenguaje y en flujos de destilación con bajo consumo de VRAM, aunque su utilidad práctica queda limitada por el tamaño reducido del modelo, el idioma (solo inglés) y la falta de verificación externa de las métricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal LLaVA-Interleave: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con atención híbrida en 18/24 capas |
| Parametros totales | No disponible de forma explícita; el modelo base es de 0,5 mil millones y el delta guardado contiene 570 tensores (261,94 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, delta de atención en FP16) + resto de artefactos del modelo base |

## Arquitectura y entrenamiento
El modelo parte de la arquitectura LLaVA-Interleave, que combina una torre de visión SigLIP congelada de 27 capas, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y dimensión de cabeza 64. La intervención de NeuralOps sustituye el módulo de auto-atención en 18 de las 24 capas por el operador híbrido `OptimizedHybridAttention` (esquema `hybrid_3_1`), dejando seis capas de anclaje con atención cuadrática completa en los índices `[3, 7, 11, 15, 19, 23]`. También se entrenan las capas de normalización del decodificador. Permanecen congelados y excluidos del delta la torre de visión, el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento se realizó mediante destilación de conocimiento con una arquitectura de caché offline de representaciones (NeuralOps §21.1), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor. Se completaron 220 pasos de optimización en dos etapas (92 en la etapa 1 y 128 en la etapa 2) con una duración total de 120,1 segundos y un pico de VRAM de 19.771 MB. El conjunto de evaluación es el subconjunto de ScienceQA con imágenes, en la partición de validación. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades
- Generación de texto condicionada por imagen (pipeline `image-text-to-text`) orientada a preguntas y respuestas de razonamiento visual.
- Resolución de preguntas STEM multimodales sobre el conjunto ScienceQA (ciencia natural, ciencias sociales y materias afines).
- Conversación multi-turno: el repositorio incluye `chat_template.json`, por lo que el modelo soporta plantillas de chat.
- Razonamiento visual básico a partir de preguntas con imagen y opciones de respuesta.
- Capacidad multilingüe: limitada al inglés según la ficha del modelo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo de pensamiento, visión, audio): visión sí; audio y modo de pensamiento no disponibles.

## Casos de uso
- Evaluación académica automática de preguntas STEM con imagen: el modelo puede clasificar respuestas a preguntas tipo ScienceQA combinando la imagen y el enunciado, útil para experimentos de evaluación de modelos visión-lenguaje.
- Prototipado de asistentes educativos visuales en inglés: dado su tamaño reducido (0,5B), permite desplegar un tutor básico que responda preguntas sobre diagramas o figuras sencillas en entornos de baja capacidad de cómputo.
- Investigación en compresión de atención: el checkpoint sirve como referencia reproducible para estudiar el impacto de sustituir atención cuadrática por operadores híbridos en modelos visión-lenguaje, con delta de pesos y manifiesto quirúrgico auditables.
- Benchmarking de técnicas de destilación: el par de métricas pre/post destilación (34,38 % → 58,13 %) y la telemetría de entrenamiento permiten comparar pipelines de destilación con bajo consumo de VRAM.
- Pruebas de integración en pipelines de IA open source: el formato safetensors y la librería `neuralops` permiten cargar el modelo en scripts de experimentación en Python con `load_surgeried_model`.
- Demonstrativos y demos de laboratorio: por su tamaño (0,3 GB el repositorio completo), se puede usar en talleres o pruebas internas para ilustrar arquitecturas híbridas de atención aplicadas a visión-lenguaje.
- Filtrado previo o clasificación de contenido visual en inglés: como primera etapa en pipelines que requieran descartar o etiquetar imágenes con preguntas asociadas, dado su coste de inferencia reducido.

## Benchmarks y rendimiento
Los datos proceden del `model-index` y de la model card del autor, sin verificación externa (`verified: false`).

| Metrica | Profesor (baseline) | Pre-KD | Post-KD (checkpoint) | Delta |
|---|---|---|---|---|
| Precisión en ScienceQA (subconjunto con imágenes STEM, validación) | 63,75 % | 34,38 % | 58,13 % | +23,75 puntos |
| Perplejidad | 2,45 | 3,93 | 2,35 | -1,58 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no especificada en la documentación; el modelo base LLaVA-Interleave-Qwen-0.5B suele requerir en torno a 2-4 GB en FP16/BF16 según el procesamiento de imagen y la longitud de contexto, pero este dato no está confirmado en la información disponible.
- GPU recomendadas para entrenamiento: el autor utilizó una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 19.771 MB de VRAM durante la destilación.
- ¿Cabe en GPU de consumo? No hay datos explícitos, pero por el tamaño del modelo base (0,5 mil millones de parámetros) y del delta (261,94 MB en FP16) es razonable asumir que cabe en tarjetas de consumo con 8 GB o más; esta apreciación no está verificada por el autor.
- Opciones de despliegue: la model card muestra la API pública `neuralops.hub.load_surgeried_model` para cargar el modelo quirúrgico. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El tiempo de entrenamiento declarado es de 120,1 s para 220 pasos, pero no se ofrecen métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-optimized-hybrid-attention-scienceqa` | 0,5B (delta de atención de 261,94 MB) | No disponible | 58,13 % en ScienceQA (imagen, validación); PPL 2,35 | MIT | Hugging Face, librería NeuralOps |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B | No disponible | No disponible en la información | MIT (según modelo base) | Hugging Face |
| Otros VLM de ~0,5B (p. ej., variantes de Qwen-VL o SmolVLM) | ~0,5B | No disponible | No disponible | Variable | Variable |

No se dispone de comparativas verificadas con otros modelos en la información proporcionada; los datos del modelo base y de alternativas no están confirmados.

## Limitaciones y advertencias
- Métricas no verificadas: la precisión de 58,13 % y la perplejidad de 2,35 son declaradas por el autor con `verified: false`; no hay evaluación independiente.
- Brecha con el profesor: el checkpoint queda 5,62 puntos por debajo del modelo profesor (63,75 %), por lo que la compresión híbrida introduce pérdida de precisión.
- Idioma: soporte limitado al inglés, lo que excluye usos en castellano sin un ajuste adicional.
- Dominio estrecho: entrenado y evaluado sobre ScienceQA; su rendimiento fuera de preguntas STEM con imagen es desconocido y probablemente inferior.
- Riesgo de alucinación: como todo modelo de 0,5B, la probabilidad de respuestas incorrectas o inventadas puede ser alto en preguntas abiertas o fuera de su dominio de ajuste.
- Dependencia de la librería NeuralOps: la carga del checkpoint requiere `neuralops` (`load_surgeried_model`), lo que puede limitar la portabilidad a entornos estándar de transformers sin adaptaciones.
- Restricciones de licencia: MIT, por lo que se permite uso comercial con atribución; sin embargo, no se detallan obligaciones adicionales ni condiciones del modelo base más allá de la referencia a la licencia MIT en el repositorio del autor.
- Sesgos: no se aporta análisis de sesgos; al estar ajustado sobre ScienceQA en inglés, puede heredar sesgos del conjunto y del modelo base.
- Caveats de producción: la ausencia de documentación sobre contexto máximo, cuantización y compatibilidad con servidores de inferencia estándar supone un riesgo para despliegues productivos.

## Enlaces
- Repositorio del modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-optimized-hybrid-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Código del operador OptimizedHybridAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/hybrid/optimized_hybrid_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
