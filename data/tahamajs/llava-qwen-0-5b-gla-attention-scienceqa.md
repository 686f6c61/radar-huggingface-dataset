# tahamajs/llava-qwen-0.5b-gla-attention-scienceqa

## Resumen

`tahamajs/llava-qwen-0.5b-gla-attention-scienceqa` es un checkpoint experimental de visión-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps (Attention Surgery Zoo). Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre visual SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024) y sustituye las capas de auto-atención cuadrática por capas GLAttention (Gated Linear Attention) en 18 de las 24 capas, conservando 6 capas cuadráticas como anclas.

El modelo se ha entrenado mediante destilación de conocimiento offline sobre el subconjunto con imágenes de ScienceQA (split de validación) y se distribuye como un delta quirúrgico de pesos en safetensors de 144,80 MB, un 91,5 % más pequeño que el base en FP16 (1,66 GB). Su relevancia es fundamentalmente metodológica: sirve como banco de pruebas reproducible para evaluar el impacto de reemplazar atención cuadrática por atención lineal en un VLM pequeño, no como un modelo listo para producción.

Los resultados declarados por el autor muestran una caída de precisión respecto al profesor (63,75 % frente a 31,25 % en el subconjunto STEM con imagen de ScienceQA), aunque con una perplejidad final de 4,24 tras la destilación. El repositorio tiene 35 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: torre visual SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atencion lineal GLAttention en 18 de las 24 capas y 6 capas cuadraticas ancla |
| Parametros totales | no disponible (el base es de 0,5B; el delta distribuido pesa 144,80 MB en FP16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en FP16 safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirurgico `attention_weights.safetensors`, FP16) + JSON de manifiesto, configuracion y metricas |

## Arquitectura y entrenamiento

La arquitectura se basa en `llava-hf/llava-interleave-qwen-0.5b-hf`: un codificador visual SigLIP congelado de 27 capas, un proyector multimodal MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas de atención y head_dim 64. La intervención quirúrgica reemplaza el módulo `self_attn` en 18 de las 24 capas por una capa GLAttention (familia lineal, con backend FLA) que implementa la recurrencia S_t = exp(g_t) · S_{t-1} + (K_t / sqrt(d))^T @ V_t y O_t = Q_t @ S_t, con compuerta g_t = logsigmoid(gate_logits / tau) ≤ 0. El esquema de híbrido se denomina `hybrid_3_1` y deja intactas las capas cuadráticas [3, 7, 11, 15, 19, 23] como anclas. También se congelan la torre visual, el proyector, los MLP del decodificador y los embeddings; solo se entrenan y serializan las capas de atención modificadas y los layernorms del decodificador.

El entrenamiento es una destilación de conocimiento offline con la arquitectura de caché de representaciones descrita en la documentación del proyecto (§21.1), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM dedicada al profesor. Se realizaron 144 pasos de optimización (49 en la etapa 1 y 95 en la etapa 2) durante 120,3 segundos, con un pico de VRAM de 16.310 MB. El conjunto de evaluación es el subconjunto STEM con imágenes de ScienceQA (`derek-thomas/ScienceQA`, split de validación). No se documentan datos sobre el volumen total de tokens de entrenamiento, composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`).
- Respuesta a preguntas visuales sobre contenidos STEM (ciencia, tecnología, ingeniería y matemáticas) en inglés, entrenado específicamente sobre ScienceQA.
- Conversación multimodal básica mediante plantilla de chat (`chat_template.json` incluido).
- Todas las capacidades heredadas del decodificador Qwen2 base, aunque degradadas por la destilación y la sustitución de atención.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Investigación sobre atención lineal en VLMs: el modelo sirve como punto de partida reproducible para medir el coste de sustituir atención cuadrática por GLAttention en un VLM de 0,5B, comparando directamente los resultados declarados (31,25 % de precisión, PPL 4,24) frente al profesor (63,75 % y PPL 2,45).
- Experimentos de destilación con caché offline de representaciones: permite reproducir el flujo de la sección §21.1 del proyecto con un coste de VRAM reducido (pico de 16,3 GB en RTX 3090), útil para grupos con presupuesto limitado.
- Formación y docencia en cirugía de atención: el manifiesto `surgical_manifest.json` y el esquema híbrido `hybrid_3_1` sirven como material docente para explicar cómo se reemplazan selectivamente capas de un transformer multimodal.
- Benchmarking de delta weights compactos: el artefacto de 144,80 MB frente a los 1,66 GB del base permite validar técnicas de distribución de pesos comprimidos en entornos con poco ancho de banda.
- Evaluación comparativa de arquitecturas mixtas: los 6 anclas cuadráticas intercaladas en las posiciones [3, 7, 11, 15, 19, 23] ofrecen un diseño concreto para estudiar el equilibrio entre eficiencia y calidad en modelos híbridos.
- Prototipado de pipelines de visión-lenguaje en inglés: integrable con la librería `neuralops` mediante `load_surgeried_model` para preguntas y respuestas sobre imágenes académicas sencillas, siempre en fase de exploración y no en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Métrica | Profesor (baseline) | Zero-shot / pre-KD | Final / post-KD | Delta |
|---|---:|---:|---:|---:|
| Precisión ScienceQA (subconjunto STEM con imágenes, validación) (%) | 63,75 | 43,75 | 31,25 | -12,50 |
| Perplejidad ScienceQA (subconjunto STEM con imágenes, validación) | 2,45 | 771,17 | 4,24 | -766,93 |

No se han publicado otros resultados de benchmarks en la información disponible. La caída de precisión del 12,50 % respecto al estado pre-KD y del 32,50 % respecto al profesor se debe tener en cuenta al interpretar los datos.

## Requisitos de hardware

- El delta serializado ocupa 144,80 MB; el modelo base completo en FP16 pesa 1,66 GB, por lo que la inferencia debe cargar el base y aplicar el delta quirúrgico.
- VRAM estimada para inferencia: no disponible en la documentación; el entrenamiento consumió un pico de 16.310 MB en RTX 3090 de 24 GB.
- GPU utilizada por el autor: NVIDIA GeForce RTX 3090 (24 GB).
- Cabría en GPU de consumo de 16 GB o superiores si el modelo base se carga en FP16 y se aplica el delta; no se especifica cuantización alternativa.
- Opciones de despliegue: la model card documenta exclusivamente la API de la librería `neuralops` (`neuralops.hub.load_surgeried_model`). No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (120,3 segundos en 144 pasos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ScienceQA (STEM con imagen, validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-gla-attention-scienceqa` | 0,5B (delta de 144,80 MB) | no disponible | 31,25 % precisión / 4,24 PPL (declarado) | MIT | Hugging Face, vía librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B | no disponible | no disponible como metrica propia; actua como profesor con 63,75 % declarado | no disponible | Hugging Face |
| Otros modelos de la zoo NeuralOps con el mismo base | 0,5B | no disponible | no disponible | no disponible | Hugging Face, organización `tahamajs` |

No se han encontrado en la información proporcionada otros modelos comparables con datos verificables de ScienceQA.

## Limitaciones y advertencias

- Caída de precisión significativa: 31,25 % frente al 63,75 % del profesor en el subconjunto STEM con imágenes de ScienceQA, con un delta de -12,50 % respecto al estado previo a la destilación.
- Los resultados del model-index están marcados con `verified: false`; el autor no ha confirmado la reproducibilidad independiente.
- El repositorio no contiene el modelo completo, sino un delta de 144,80 MB que requiere cargar `llava-hf/llava-interleave-qwen-0.5b-hf` y aplicar el manifiesto quirúrgico; no es utilizable con herramientas estándar de Hugging Face sin la librería `neuralops`.
- Solo soporta inglés, por lo que no es adecuado para consultas en castellano ni otros idiomas sin adaptación.
- Riesgo de alucinación no evaluado en la documentación; con una precisión del 31,25 % en su tarea objetivo, es probable una tasa alta de respuestas incorrectas en preguntas visuales.
- Sesgos conocidos no documentados; al heredar el base, arrastra los sesgos del corpus de entrenamiento de `llava-hf/llava-interleave-qwen-0.5b-hf`.
- Licencia MIT, que permite uso comercial siempre que se preserve el aviso de copyright, pero la licencia del modelo base puede imponer condiciones adicionales no especificadas aquí.
- No apto para producción: 35 descargas, 0 likes y una fecha de creación reciente (2026-11-11) indican un artefacto experimental.
- No se documenta longitud de contexto, cuantizaciones compatibles ni opciones de despliegue fuera de `neuralops`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-gla-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación GLAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/gla_attention.py
