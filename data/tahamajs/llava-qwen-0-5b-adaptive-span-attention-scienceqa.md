# tahamajs/llava-qwen-0.5b-adaptive-span-attention-scienceqa

## Resumen

LLaVA-Qwen-0.5B con atención adaptativa de span es un modelo de visión-lenguaje (VLM) derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro del proyecto NeuralOps. Combina un codificador visual SigLIP congelado, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas (D=1024, H=16), en el que 18 de las 24 capas de atención han sido sustituidas por el operador subcuadrático `AdaptiveSpanAttention` mediante una cirugía de atención con patrón híbrido 3:1.

El modelo se ha destilado sobre preguntas con imagen del conjunto `derek-thomas/ScienceQA` para evaluar cómo un mecanismo de atención de span adaptativo gestiona el enrutamiento multimodal denso entre tokens visuales y de texto. Su relevancia radica en que demuestra que es posible recuperar, mediante destilación, gran parte del rendimiento del modelo profesor tras una cirugía agresiva de atención: la precisión visual pasa del 38,75 % en cero-shot al 61,88 % tras la destilación, frente al 63,75 % del profesor original.

Con 0,5B parámetros y un repositorio de 1,0 GB, está pensado como banco de pruebas de investigación sobre mecanismos de atención eficientes en VLMs, no como un modelo de propósito general para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM LLaVA: SigLIP (congelado) + proyector MLP + decodificador Qwen2 de 24 capas con `AdaptiveSpanAttention` en 18/24 capas (patrón híbrido 3:1) |
| Parametros totales | Aproximadamente 0,5B (según el modelo base `llava-interleave-qwen-0.5b-hf`); desglose exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 459,16 MB, FP16); requiere cargar el modelo base y aplicar la cirugía de atención antes de cargar los pesos |

## Arquitectura y entrenamiento

El modelo parte de `LlavaForConditionalGeneration` con el checkpoint `llava-hf/llava-interleave-qwen-0.5b-hf`. La torre visual SigLIP y el proyector multimodal MLP permanecen completamente congelados, de modo que el experimento aísla el efecto del mecanismo subcuadrático sobre el enrutamiento entre tokens visuales y textuales. El decodificador Qwen2 tiene 24 capas con D=1024, H=16 y d_h=64; 18 de ellas usan `AdaptiveSpanAttention` y 6 capas cuadráticas actúan como anclas en los índices [3, 7, 11, 15, 19, 23].

El entrenamiento consistió en destilación de conocimiento sobre preguntas con imagen de `derek-thomas/ScienceQA`, en dos etapas (82 + 134 pasos de optimización, 216 en total), con una duración de 120,2 s y un pico de VRAM de 17.993 MB en una NVIDIA RTX 3090 de 24 GB. No se especifican el número de tokens de entrenamiento, la composición completa del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text) y respuesta a preguntas visuales.
- Razonamiento visual multimodal sobre preguntas de ciencias (ScienceQA).
- Conversación de un solo turno o multiturno básica (etiqueta `conversational`).
- Enrutamiento multimodal entre tokens visuales y de texto mediante atención de span adaptativo en 18 de 24 capas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés.
- Modo de razonamiento (etiquetas think), visión adicional, audio: no disponible.

## Casos de uso

- Investigación sobre mecanismos de atención eficiente: el modelo sirve como banco de pruebas para medir cómo `AdaptiveSpanAttention` afecta al enrutamiento multimodal frente a atención cuadrática, comparando el patrón híbrido 3:1 con el profesor original.
- Evaluación de cirugía de atención: permite reproducir el experimento de sustitución de 18/24 capas y medir la recuperación de precisión tras destilación (38,75 % → 61,88 % en ScienceQA).
- Preguntas y respuestas visuales sobre ciencias en inglés: adecuado para prototipos de VQA educativa con imágenes de ScienceQA, siempre que se acepte una precisión del 61,88 %.
- Destilación y ajuste fino de VLMs pequeños: el checkpoint puede usarse como punto de partida para experimentos de destilación sobre otros datasets con imagen.
- Benchmarking de operadores subcuadráticos: útil para comparar `AdaptiveSpanAttention` con atención completa en tareas de razonamiento visual.
- Docencia y divulgación: ejemplo reproducible de cómo aplicar cirugía de atención y cargar pesos parciales sobre un modelo base con `load_state_dict(strict=False)`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Profesor (`llava-interleave-qwen-0.5b`) | Cero-shot con `adaptive_span_attention` | Tras destilación | Delta |
|---|---:|---:|---:|---:|
| Precisión visual en ScienceQA (%) | 63,75 | 38,75 | 61,88 | +23,13 |
| Perplejidad de respuesta condicionada por imagen | 2,45 | 3,62 | 2,27 | -1,35 |

Telemetría del entrenamiento: 216 pasos de optimización (etapa 1: 82; etapa 2: 134), 120,2 s de duración y 17.993 MB de pico de VRAM en una RTX 3090 de 24 GB.

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento usó 17.993 MB en una RTX 3090 de 24 GB; para inferencia en FP16 con 0,5B parámetros se estima un consumo inferior, aunque no se proporciona una cifra exacta.
- GPU recomendadas: NVIDIA RTX 3090 (24 GB) validada en entrenamiento; cualquier GPU con al menos 8-12 GB debería ser suficiente para inferencia en FP16, aunque no está confirmado.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090 y GPUs similares; no se confirma para GPUs de gama media o baja.
- Opciones de despliegue: la carga se realiza con `transformers` (`LlavaForConditionalGeneration`, `AutoProcessor`) más la cirugía de atención de `scripts.benchmarks.qwen_zoo_train_mix`, o mediante la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-adaptive-span-attention-scienceqa` | ~0,5B | No disponible | 61,88 % precisión visual | MIT | Hugging Face |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | No disponible | 63,75 % precisión visual | No disponible en la información | Hugging Face |
| Otros VLMs de ~0,5B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse solo con ScienceQA en inglés, el modelo puede estar sesgado hacia ese dominio y formato de pregunta.
- Riesgo de alucinación: presente como en cualquier VLM de 0,5B; la precisión del 61,88 % implica que casi el 38 % de las respuestas visuales son incorrectas.
- Limitaciones de contexto o idioma: solo inglés; longitud de contexto no disponible.
- Restricciones de licencia: MIT, permite uso comercial, pero los pesos dependen del modelo base `llava-interleave-qwen-0.5b-hf`, cuyos términos no se detallan en la información proporcionada.
- Caveats para producción: los pesos son parciales (`attention_weights.safetensors`, 459,16 MB) y requieren cargar el modelo base y aplicar la cirugía de atención antes de cargarlos con `strict=False`; el resultado de los benchmarks está marcado como no verificado (`verified: false`); el modelo está orientado a investigación y no se han publicado datos de latencia, throughput ni cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-adaptive-span-attention-scienceqa
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `AdaptiveSpanAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/adaptive/adaptive_span_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
