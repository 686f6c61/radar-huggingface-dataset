# tahamajs/llava-qwen-0.5b-residual-svd-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-residual-svd-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf`, publicado por el autor tahamajs dentro de su proyecto NeuralOps. No es un modelo entrenado desde cero, sino el resultado de una "cirugía de atención" (*attention surgery*): se sustituye la atención cuadrática estándar de 18 de las 24 capas del decodificador Qwen2 por un operador de atención de bajo rango basado en SVD residual (`ResidualSVDAttention`), manteniendo congelados el vision tower SigLIP, el proyector MLP y las 6 capas de anclaje cuadráticas.

El objetivo es la compresión paramétrica y el estudio de operadores alternativos de atención en modelos multimodales pequeños, no la maximización del rendimiento. El checkpoint se evalúa sobre el subconjunto con imagen de ScienceQA (split de validación) y declara una precisión del 28,75 % y una perplejidad de 3,07, frente al 63,75 % del modelo profesor original. El artefacto de pesos serializado ocupa 40,46 MB (frente a 1,66 GB del base en FP16), lo que ilustra el ahorro de almacenamiento buscado.

Es relevante ahora porque ejemplifica una línea de trabajo creciente en IA open source: la edición quirúrgica de checkpoints existentes para reducir coste de almacenamiento y cómputo mediante técnicas espectrales (SVD de bajo rango), con destilación de conocimiento posterior para recuperar parte del rendimiento perdido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: vision tower SigLIP congelado (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64); 18/24 capas con atención `ResidualSVDAttention` (bajo rango SVD residual), 6 capas de anclaje cuadráticas en índices [3, 7, 11, 15, 19, 23] |
| Parametros totales | No disponible de forma explícita; el modelo base es de la familia 0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos se serializan en FP16 (`attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (solo delta de atención, FP16, 336 tensores) + `surgical_manifest.json`; el resto de componentes se heredan del modelo base |

## Arquitectura y entrenamiento

El checkpoint parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con vision tower SigLIP congelado, proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024 y 16 cabezas de atención de dimensión 64. La intervención quirúrgica reemplaza la atención cuadrática en 18 de las 24 capas por `ResidualSVDAttention`, un operador de bajo rango basado en descomposición en valores singulares con componente residual. Se conservan como anclas cuadráticas las capas 3, 7, 11, 15, 19 y 23 (patrón `hybrid_3_1`), y se mantienen congelados el vision tower, el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento se realizó en dos etapas de destilación de conocimiento (KD) sobre ScienceQA, con un total de 242 pasos (95 en la etapa 1 y 147 en la etapa 2), 120,1 segundos de duración y un pico de VRAM de 16.574 MB en una NVIDIA GeForce RTX 3090 de 24 GB. Se entrenaron las atenciones modificadas y los layernorms del decodificador. El resultado es un delta de pesos de 40,46 MB (42.423.856 bytes) frente a los 1,66 GB del modelo base en FP16, un ahorro del 97,6 % (42,05 veces más pequeño).

## Capacidades

- Generación de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre figuras e imágenes, orientada al dominio STEM de ScienceQA.
- Razonamiento visual de un solo turno con formato de pregunta y opciones múltiples.
- Soporte multilingüe: únicamente inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento explícito, visión adicional, audio: no disponible.

## Casos de uso

- Evaluación de investigación en compresión de atención: permite comparar el operador `ResidualSVDAttention` frente a la atención cuadrática estándar en un VLM pequeño, usando ScienceQA como banco de pruebas reproducible y con métricas declaradas.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas de ciencias con imagen en inglés, adecuado para demos de bajo coste en entornos de laboratorio o aula.
- Estudio de destilación de conocimiento en modelos multimodales: el checkpoint documenta explícitamente las métricas pre-KD (31,25 % de precisión, PPL 19,50) y post-KD (28,75 %, PPL 3,07), lo que lo convierte en una referencia para analizar el efecto de la KD en operadores de bajo rango.
- Despliegue con huella de almacenamiento mínima: el delta de 40,46 MB permite distribuir el checkpoint en entornos con espacio limitado, siempre que se disponga del modelo base para reconstruir el modelo completo.
- Integración en pipelines de investigación de NeuralOps: la API `load_surgeried_model` del hub NeuralOps permite cargar el modelo quirúrgico directamente en scripts de experimentación.
- Benchmarking de robustez de operadores espectrales: útil para medir la degradación de precisión al sustituir atención densa por atención de bajo rango en tareas visual-question-answering.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imagen, split de validación:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 31,25 | 28,75 | -2,50 |
| Perplexity (PPL) | 2,45 | 19,50 | 3,07 | -16,43 |

Telemetría de entrenamiento declarada: NVIDIA GeForce RTX 3090 (24 GB), 242 pasos de optimización (etapa 1: 95; etapa 2: 147), 120,1 s de duración, pico de VRAM de 16.574 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el entrenamiento consumió un pico de 16.574 MB en una RTX 3090 de 24 GB. Al tratarse de un modelo de la familia 0.5B con vision tower SigLIP, la inferencia en FP16 debería caber holgadamente en GPUs consumer de 8-12 GB, aunque no se han publicado cifras de inferencia.
- GPU recomendadas: NVIDIA RTX 3090 (usada en el entrenamiento); GPUs consumer de gama media-alta son suficientes para inferencia por el tamaño del modelo base.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090, entre otras, aunque no hay datos publicados de inferencia.
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` (API pública de NeuralOps Hub). No se documentan opciones con vLLM, llama.cpp, Ollama o TGI para este checkpoint quirúrgico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-residual-svd-attention-scienceqa` | ~0.5B (base) | No disponible | 28,75 % accuracy, PPL 3,07 (declarado) | MIT | Hugging Face, 50 descargas |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (modelo base) | ~0.5B | No disponible | 63,75 % accuracy (teacher baseline declarado) | No disponible en esta ficha | Hugging Face |
| Otros VLM de ~0.5B (p. ej. familia SmolVLM, Qwen2-VL-2B) | 0.5B-2B | No disponible | No disponible | No disponible | Hugging Face |

La comparativa directa más relevante es con el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, que sirve como teacher baseline con 63,75 % de precisión en ScienceQA frente al 28,75 % del checkpoint quirúrgico. La diferencia de 35 puntos porcentuales refleja el coste de la compresión por SVD de bajo rango en 18 de 24 capas.

## Limitaciones y advertencias

- Degradación severa de precisión: 28,75 % frente al 63,75 % del modelo base, una caída de 35 puntos porcentuales en ScienceQA.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un modelo base entrenado en inglés, hereda los sesgos de dicho modelo.
- Riesgo de alucinación: elevado en tareas visuales dado el bajo rendimiento en el benchmark declarado; no se recomienda su uso en producción sin validación adicional.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: MIT, permite uso comercial, pero el checkpoint depende del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`, cuyas condiciones deben verificarse por separado.
- Caveat de producción: el artefacto contiene únicamente los pesos delta de atención (`attention_only_fp16`, 336 tensores); requiere el modelo base para reconstruir el modelo completo y la librería `neuralops` para cargarlo.
- Métricas no verificadas: el model-index declara `verified: false` en accuracy y perplexity.
- Longitud de contexto no documentada, lo que impide planificar despliegues con conversaciones largas.
- El proyecto NeuralOps y el operador `ResidualSVDAttention` son de nicho, con 50 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-residual-svd-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/residual_svd_attention.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
