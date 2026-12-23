# tahamajs/llava-qwen-0.5b-phantom-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-phantom-scienceqa` es un checkpoint experimental de tipo "attention surgery" publicado por el autor tahamajs dentro de su proyecto NeuralOps. Se deriva del modelo multimodal `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024 y 16 cabezas) y sustituye las capas de autoatención de 18 de sus 24 capas por un operador denominado PHANTOMAttention (Parameter-Hashed AttentioN with Token-wise Orthogonal Mapping), de la familia de modelos de espacio de estados (SSM), manteniendo seis capas de atención cuadrática como anclas.

El objetivo del experimento es evaluar si un operador SSM puede reemplazar la atención estándar en un VLM pequeño mediante destilación de conocimiento offline, reduciendo drásticamente el tamaño del artefacto en disco. El resultado declarado por el autor es una precisión del 38,75 % en el subconjunto con imagen de ScienceQA (validación), frente al 33,75 % del modelo antes de la destilación y al 63,75 % del profesor original, con una perplejidad de 3,07.

Su relevancia es fundamentalmente metodológica: demuestra un flujo de trabajo reproducible de cirugía de atención y destilación sobre una GPU de consumo (RTX 3090 de 24 GB) con un artefacto de pesos de solo 49,88 MB, un 97,1 % menor que el modelo base en FP16 (1,66 GB). No obstante, el rendimiento final queda muy por debajo del profesor, por lo que debe considerarse una prueba de concepto y no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con 18/24 capas de autoatención sustituidas por PHANTOMAttention (familia SSM) y 6 capas de atención cuadrática ancla [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es Qwen2 de 0,5B con torre SigLIP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se serializan en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16, 49,88 MB; formato attention_only_fp16 según el manifiesto) |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM estándar con torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas. La intervención quirúrgica reemplaza las capas `self_attn` de 18 de las 24 capas del decodificador por el operador PHANTOMAttention (registrado como `phantom`, familia `ssm`), manteniendo como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23 (patrón `hybrid_3_1`). También se entrenan los layernorm del decodificador. Quedan congelados y excluidos de los pesos guardados la torre visual completa (27 capas), el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento se realizó mediante destilación de conocimiento offline con la arquitectura de caché de representaciones de NeuralOps (§21.1), en una NVIDIA GeForce RTX 3090 de 24 GB, sin VRAM dedicada al profesor en GPU. Se ejecutaron 319 pasos de optimización (147 en la etapa 1 y 172 en la etapa 2) en 120,1 segundos, con un pico de VRAM de 14 401 MB. El conjunto de evaluación es el subconjunto con imagen de ScienceQA (split de validación, `derek-thomas/ScienceQA`). La innovación técnica destacable es precisamente el operador PHANTOMAttention, una atención parametrizada por hash con mapeo ortogonal token a token, y el pipeline de cirugía que permite guardar únicamente los deltas de atención (606 tensores, 49,88 MB) en lugar de los pesos completos.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales de tipo STEM (ciencia, tecnología, ingeniería y matemáticas) sobre el formato de ScienceQA.
- Conversación multimodal con plantilla de chat incluida (`chat_template.json`).
- Razonamiento visual de un solo paso sobre imágenes de 384x384 (preprocesador SigLIP).
- Capacidad multilingüe: limitada al inglés.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, audio ni otras modalidades.

## Casos de uso

- Evaluación de operadores SSM en VLMs: el caso principal es reproducir el experimento de cirugía de atención y medir el impacto de sustituir atención cuadrática por PHANTOMAttention en un modelo pequeño, usando ScienceQA como banco de pruebas controlado.
- Investigación en destilación offline: sirve como referencia para validar pipelines de destilación con caché de representaciones que no requieren cargar el profesor en GPU, útil en entornos con una sola GPU de consumo.
- Prototipado de VLM ultraligeros: con un artefacto de 49,88 MB, es adecuado para experimentar con despliegues en dispositivos con memoria muy limitada donde el modelo base de 1,66 GB no cabe.
- Docencia y formación en arquitecturas híbridas: ilustra de forma concreta cómo conviven capas SSM y capas de atención cuadrática en un decodificador tipo Qwen2.
- Análisis de compromisos precisión-tamaño: permite estudiar la curva de degradación (63,75 % del profesor frente al 38,75 % final) para decidir si merece la pena comprimir atención en modelos mayores.
- Benchmarking de herramientas NeuralOps: valida el formato `neuralops.surgery/v2`, el manifiesto quirúrgico y la API `load_surgeried_model` del hub de NeuralOps en un caso real.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Profesor (base) | Antes de destilacion | Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 33,75 | 38,75 | +5,00 |
| Perplejidad | 2,45 | 24,53 | 3,07 | -21,46 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El modelo base Qwen2 de 0,5B con torre SigLIP en FP16 ocupa aproximadamente 1,66 GB en disco; en la práctica cabe holgadamente en cualquier GPU de consumo con 4 GB o más.
- GPU recomendadas: cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; el entrenamiento se realizó en una RTX 3090 de 24 GB con un pico de 14 401 MB.
- Cabe en GPU de consumo: sí, con amplio margen.
- Opciones de despliegue: la librería oficial es `neuralops` (API `neuralops.hub.load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ya que el checkpoint contiene solo los deltas de atención y requiere el modelo base para reconstruirse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llava-qwen-0.5b-phantom-scienceqa | ~0,5B (base) | No disponible | 38,75 % (validación, subconjunto con imagen) | MIT | Hugging Face (34 descargas) |
| llava-hf/llava-interleave-qwen-0.5b-hf (profesor) | ~0,5B | No disponible | 63,75 % (según el autor) | No disponible en la información | Hugging Face |
| Modelo Phantom sin destilar (zero-shot) | ~0,5B (base) | No disponible | 33,75 % | MIT | Interno del experimento |

No se dispone de datos de otros VLMs comparables (por ejemplo, variantes de LLaVA de mayor tamaño) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy inferior al modelo base: 38,75 % frente al 63,75 % del profesor en ScienceQA, una caída de 25 puntos porcentuales.
- El checkpoint contiene únicamente los deltas de atención (49,88 MB) y no es autocontenido: requiere cargar el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la librería `neuralops` para funcionar.
- Solo inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación no evaluado de forma específica; el autor no publica métricas de fidelidad ni de calibración más allá de la perplejidad.
- Sesgos conocidos: no documentados; al derivar de un VLM entrenado principalmente con datos en inglés, es previsible que herede sesgos del modelo base.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia MIT, pero el enlace de licencia apunta al repositorio NeuralOps; conviene revisar las condiciones del modelo base antes de uso comercial.
- Uso en producción desaconsejado: el modelo es una prueba de concepto de cirugía de atención, no un VLM ajustado para tareas reales.
- Longitud de contexto no documentada, lo que impide planificar despliegues con conversaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-phantom-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador PHANTOMAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/phantom.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
