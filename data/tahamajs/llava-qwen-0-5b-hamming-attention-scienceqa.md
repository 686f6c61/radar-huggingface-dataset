# tahamajs/llava-qwen-0.5b-hamming-attention-scienceqa

## Resumen

`llava-qwen-0.5b-hamming-attention-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps. Se deriva de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante una cirugía de atención que sustituye el mecanismo de self-attention cuadrático por un operador disperso denominado `hamming_attention` (familia `sparse`) en 18 de las 24 capas del decoder, manteniendo seis capas ancla cuadráticas. El objetivo es reducir el coste computacional y el tamaño del artefacto en disco (147,62 MB frente a 1,66 GB del modelo base, un 91,3 % menos) mediante destilación de conocimiento offline.

El modelo está afinado y evaluado sobre el subconjunto con imagen de ScienceQA (validación), una tarea de razonamiento visual STEM de opción múltiple. Su relevancia es fundamentalmente metodológica: demuestra un flujo de "attention surgery" reproducible con destilación de representaciones en una única RTX 3090 (24 GB), sin necesidad de mantener el profesor en VRAM durante el entrenamiento. Con 0,5B parámetros y una precisión del 41,88 % frente al 63,75 % del profesor, es un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decoder Qwen2 de 24 capas (D=1024, H=16, head_dim=64); self-attention sustituida por `hamming_attention` dispersa en 18/24 capas (patrón `hybrid_3_1`) |
| Parametros totales | 0,5B (modelo base `llava-interleave-qwen-0.5b-hf`); el artefacto serializado pesa 147,62 MB en FP16 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en FP16 safetensors) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, FP16) con manifiesto quirúrgico JSON; librería `neuralops` |

## Arquitectura y entrenamiento

El modelo parte de `llava-interleave-qwen-0.5b-hf`, que combina una torre de visión SigLIP congelada, un proyector MLP de dos capas y un decoder Qwen2 de 24 capas con dimensión 1024, 16 cabezas y `head_dim` de 64. La intervención quirúrgica reemplaza los módulos `self_attn` en 18 de las 24 capas por el operador `HammingAttention` (implementado en `neuralops/layers/sparse/hamming_attention.py`), dejando seis capas ancla cuadráticas en los índices 3, 7, 11, 15, 19 y 23. Permanecen congelados la torre de visión, el proyector, los MLP del decoder y los embeddings; solo se entrenan las atenciones modificadas y los layernorm del decoder.

El ajuste se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, que evita mantener el modelo profesor en GPU (0 MB de VRAM del profesor). El entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB con 213 pasos de optimización (80 en la etapa 1 y 133 en la etapa 2), una duración de 120,4 s y un pico de VRAM de 19.877 MB. El dataset utilizado es `derek-thomas/ScienceQA`, en concreto el subconjunto con imagen de la partición de validación.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de opción múltiple sobre contenidos STEM (ciencia, tecnología, ingeniería y matemáticas).
- Formato conversacional con plantilla de chat (`chat_template.json` incluido en el repositorio).
- Razonamiento visual básico a partir de una única imagen y una pregunta textual.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento, audio ni otras modalidades más allá de imagen y texto.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Evaluación de operadores de atención dispersa: el checkpoint sirve como referencia reproducible para medir el impacto de sustituir self-attention cuadrática por `HammingAttention` en un VLM de 0,5B, comparando precisión (41,88 %) y perplejidad (3,16) frente al profesor.
- Investigación en destilación de conocimiento con caché offline: permite reproducir un flujo de destilación que no requiere el profesor en GPU, útil en entornos con una sola GPU de 24 GB como la RTX 3090 empleada por el autor.
- Prototipado de asistentes educativos STEM: puede usarse para generar respuestas de opción múltiple sobre preguntas de ScienceQA con imagen, siempre que se acepte la brecha de precisión frente al modelo base (41,88 % frente a 63,75 %).
- Auditoría de compresión de artefactos: el repositorio incluye `surgical_manifest.json` y `training_metrics.json`, lo que facilita estudiar la reducción de 1,66 GB a 147,62 MB (−91,3 %) y su relación con la degradación de métricas.
- Banco de pruebas para pipelines de visión-lenguaje con la librería `neuralops`: útil para validar la API `load_surgeried_model` y el formato de pesos quirúrgicos en integraciones propias.
- Comparación de topologías híbridas de atención: el patrón `hybrid_3_1` con seis capas ancla permite experimentar con distintas proporciones de capas dispersas y cuadráticas en un modelo pequeño y de bajo coste de entrenamiento (120,4 s en RTX 3090).

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, campo `verified: false` en el model-index):

| Metrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) — ScienceQA (subconjunto con imagen, validación) | 63,75 | 41,88 | 41,88 | +0,00 |
| Perplejidad — ScienceQA (subconjunto con imagen, validación) | 2,45 | 170,75 | 3,16 | −167,59 |

El ajuste por destilación reduce la perplejidad de 170,75 a 3,16 sin mejorar la precisión, que se mantiene en el 41,88 % del estado zero-shot. La brecha de 21,87 puntos porcentuales frente al profesor no se cierra con el entrenamiento realizado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base de 0,5B en FP16 ocupa aproximadamente 1,66 GB de pesos, y el artefacto quirúrgico serializado pesa 147,62 MB (requiere cargar además los componentes congelados del modelo base).
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 19.877 MB durante la destilación; para inferencia, cualquier GPU consumer con 4-8 GB de VRAM debería ser suficiente, aunque no hay mediciones publicadas.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares; no hay cifras de latencia ni throughput publicadas.
- Opciones de despliegue: la model card documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos quirúrgico probablemente no sea compatible con esos motores sin conversión.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val, con imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-hamming-attention-scienceqa` | 0,5B | No disponible | 41,88 % accuracy, PPL 3,16 | MIT | Hugging Face, librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B | No disponible | 63,75 % accuracy, PPL 2,45 (según el autor) | No disponible en la información | Hugging Face |
| Otros VLM de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al modelo base del que deriva; no se han encontrado en la información proporcionada resultados de otros VLM comparables de tamaño similar.

## Limitaciones y advertencias

- Precisión limitada: 41,88 % en ScienceQA (subconjunto con imagen) frente al 63,75 % del profesor, una caída de 21,87 puntos porcentuales.
- Los resultados de benchmarks están declarados por el autor con `verified: false`; no han sido verificados de forma independiente.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Longitud de contexto no documentada, lo que impide planificar usos con conversaciones o documentos largos.
- Riesgo de alucinación no evaluado; el modelo está especializado en preguntas de opción múltiple de ScienceQA y su generalización a otras tareas visuales es incierta.
- Sesgos no documentados; el entrenamiento se limita a un único dataset (`derek-thomas/ScienceQA`).
- Licencia MIT, permisiva para uso comercial, pero el checkpoint depende de componentes congelados del modelo base cuyas condiciones deben verificarse por separado.
- El formato de pesos quirúrgico (`attention_weights.safetensors` más manifiesto) requiere la librería `neuralops`; no es un checkpoint estándar de `transformers` y puede no cargarse en motores de inferencia convencionales.
- El repositorio tiene un uso muy bajo (47 descargas, 0 likes) y fue creado y actualizado en fechas posteriores a 2026, lo que sugiere un proyecto experimental sin validación comunitaria.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-hamming-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `HammingAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/hamming_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
