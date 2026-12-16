# tahamajs/llava-qwen-0.5b-full-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-full-attention-scienceqa` es un checkpoint multimodal derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` publicado dentro del proyecto NeuralOps "Attention Surgery Zoo". El modelo parte de la arquitectura LLaVA-Interleave con un codificador visual SigLIP congelado, un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas, y aplica una intervención quirúrgica de atención sobre 18 de esas 24 capas mediante el operador `full_attention` (atención multi-cabeza escalada estándar, familia `dense`). Las 6 capas restantes actúan como anclas cuadráticas.

El objetivo del checkpoint es servir de referencia empírica en un banco de pruebas de operadores de atención alternativos: se evalúa en el subconjunto con imagen de ScienceQA (validación), donde el autor reporta un 66,88 % de exactitud y una perplejidad de 2,17 tras destilación de conocimiento, frente a un 32,50 % y 5,12 en el estado previo a la destilación y un 63,75 % del modelo profesor. El artefacto serializado ocupa 147,61 MB en FP16 (safetensors), aproximadamente un 91,3 % menos que el checkpoint base completo de 1,66 GB.

Es relevante por su enfoque de "cirugía de atención" reproducible: pesos delta modulares, manifiesto de topología quirúrgica y telemetría de entrenamiento pública, orientado a investigadores que comparan operadores de atención eficientes en modelos visión-lenguaje pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA-Interleave: torre visual SigLIP congelada + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) |
| Parametros totales | No disponible (el modelo base es de la familia 0.5B; el artefacto delta serializado ocupa 147,61 MB en FP16) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (`attention_weights.safetensors`, pesos delta quirurgicos) + `surgical_manifest.json`, `config.json`, `training_metrics.json`, tokenizer y preprocesador |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `llava-hf/llava-interleave-qwen-0.5b-hf`: una torre visual SigLIP de 27 capas congelada, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y dimensión por cabeza de 64. Sobre esa base, el proyecto NeuralOps aplica una "cirugía de atención" con topología `hybrid_3_1`: se sustituye el mecanismo de atención en 18 de las 24 capas del decodificador por el operador `full_attention` (atención multi-cabeza escalada estándar, Vaswani et al., 2017), mientras que las 6 capas `[3, 7, 11, 15, 19, 23]` se mantienen como anclas cuadráticas. Los componentes congelados y excluidos del artefacto delta son la torre visual SigLIP completa, el proyector multimodal, los MLP del decodificador y los embeddings.

El ajuste se realizó mediante destilación de conocimiento con la arquitectura de "Offline Representation Caching" de NeuralOps, en una NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM de profesor en GPU. La telemetría publicada indica 229 pasos de optimización (87 en la etapa 1 y 142 en la etapa 2), una duración de 120,1 segundos y un pico de VRAM de 17.678 MB. El conjunto de datos de evaluación y ajuste es `derek-thomas/ScienceQA`, en su subconjunto de preguntas STEM con imagen (split de validación). No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a respuesta a preguntas visuales de tipo STEM.
- Razonamiento visual de opción múltiple sobre figuras y diagramas científicos (ScienceQA).
- Conversación multimodal básica mediante plantilla de chat (`chat_template.json` incluido).
- Procesamiento de imágenes con preprocesador propio (`preprocessor_config.json`).
- Capacidad de razonamiento de varios pasos: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, audio, vídeo): no disponibles.

## Casos de uso

- Evaluación comparativa de operadores de atención: el checkpoint sirve como punto de referencia `full_attention` dentro del zoo de NeuralOps para medir exactitud y perplejidad frente a otros operadores (lineales, dispersos, etc.) sobre el mismo subconjunto de ScienceQA.
- Investigación en destilación de conocimiento multimodal: los pesos delta y la telemetría de entrenamiento (229 pasos, 120 s, 17,7 GB de pico) permiten reproducir y auditar el proceso de destilación de un modelo visión-lenguaje de 0,5B en una GPU de consumo.
- Tutoría educativa de ciencias a pequeña escala: el modelo responde preguntas de opción múltiple con imagen sobre temas STEM, adecuado para prototipos de asistente escolar en inglés con presupuesto de cómputo reducido.
- Experimentos de "atención quirúrgica" en investigación: al modificar solo 18 de 24 capas y mantener 6 capas ancla, permite estudiar el impacto de sustituir mecanismos de atención en un decodificador Qwen2 pequeño sin reentrenar la torre visual.
- Prototipado de pipelines VLM en local: el artefacto de 147,61 MB en FP16 cabe en GPUs de consumo y permite iterar rápidamente en tareas de VQA antes de escalar a modelos mayores.
- Auditoría de artefactos de modelos: el paquete incluye `surgical_manifest.json`, `training_metrics.json` y un desglose de tamaños por fichero, útil para pipelines de verificación de procedencia y reproducibilidad en entornos de investigación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Profesor (baseline) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Exactitud (%) en ScienceQA (subconjunto STEM con imagen, validación) | 63,75 | 32,50 | 66,88 | +34,38 |
| Perplejidad en ScienceQA (subconjunto STEM con imagen, validación) | 2,45 | 5,12 | 2,17 | -2,95 |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de la familia 0,5B y el artefacto delta en FP16 ocupa 147,61 MB, por lo que la inferencia completa requiere además cargar la torre SigLIP y el decodificador Qwen2 del modelo base (checkpoint base de 1,66 GB en FP16).
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 17.678 MB; por el tamaño del modelo, GPUs de consumo como RTX 3060/4070 o superiores deberían ser suficientes para inferencia, aunque no se publican mediciones específicas.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 8 GB o más de VRAM, dado el tamaño del modelo base (0,5B) y el delta de 147,61 MB; no hay datos oficiales de VRAM de inferencia.
- Opciones de despliegue: la model card documenta la API `neuralops.hub.load_surgeried_model` de la librería `neuralops`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; solo se publica la duración de entrenamiento (120,1 s para 229 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ScienceQA (val, subconjunto con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-full-attention-scienceqa` | Familia 0.5B (delta de 147,61 MB) | No disponible | 66,88 % exactitud / 2,17 PPL (autor) | MIT | Hugging Face (38 descargas) |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | Familia 0.5B (1,66 GB FP16) | No disponible | No disponible en la información | No disponible en la información | Hugging Face |
| Otros operadores del zoo NeuralOps (`attention-zoo`) | Familia 0.5B | No disponible | No disponible en la información | MIT (según el repositorio NeuralOps) | No disponible |

No se dispone de datos de benchmarks de alternativas externas en la información proporcionada, por lo que la comparativa se limita al modelo base y a los miembros del propio zoo.

## Limitaciones y advertencias

- El modelo está ajustado específicamente sobre ScienceQA (subconjunto STEM con imagen) y su rendimiento fuera de ese dominio no está documentado.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- Los resultados de benchmarks son declarados por el autor y están marcados como no verificados (`verified: false`), por lo que deben tomarse con cautela.
- El checkpoint contiene únicamente pesos delta quirúrgicos (`attention_weights.safetensors`) más metadatos; requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la librería `neuralops` para su carga completa.
- La longitud de contexto no está documentada, lo que limita su uso en tareas que requieran ventanas largas.
- Riesgo de alucinación: no evaluado en la información disponible; en un modelo de 0,5B ajustado con destilación sobre un dataset específico, es esperable un comportamiento frágil fuera de distribución.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; no obstante, la licencia del modelo base debe verificarse por separado.
- El proyecto se publica bajo la librería `neuralops`, con un número reducido de descargas (38) y sin likes, lo que sugiere un ecosistema poco extendido y posibles cambios de API.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-full-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador `full_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/dense/full_attention.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
