# tahamajs/llava-qwen-0.5b-rala-attention-scienceqa

## Resumen

`llava-qwen-0.5b-rala-attention-scienceqa` es un checkpoint multimodal de tipo vision-language derivado de `llava-hf/llava-interleave-qwen-0.5b-hf` mediante "cirugía de atención" (attention surgery) con el operador `rala_attention` (Rank-Augmented Linear Attention, familia linear) del proyecto NeuralOps. El autor es `tahamajs` y el modelo está orientado a respuesta visual a preguntas (image-text-to-text), evaluado específicamente sobre el subconjunto con imágenes de ScienceQA (STEM).

La relevancia técnica del artefacto no está en su tamaño (0,5B de parámetros en el decodificador Qwen2) sino en el método: se sustituyen las capas de atención cuadrática en 18 de las 24 capas del decodificador por atención lineal RALA, manteniendo 6 capas ancla cuadráticas en los índices [3, 7, 11, 15, 19, 23], y se recupera calidad mediante destilación de conocimiento offline. El resultado es un artefacto de pesos de 259,69 MB frente a los 1,66 GB del modelo base FP16 (reducción del 84,7 %), con una precisión del 45,00 % en ScienceQA validation.

Se trata de un modelo de investigación con licencia MIT, publicado en la librería `neuralops`, con 40 descargas y sin likes en el momento de la consulta. No es un modelo de propósito general: es un banco de pruebas reproducible para evaluar el impacto de reemplazar atención cuadrática por atención lineal en modelos vision-language pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA Interleave: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas; atención híbrida con 18/24 capas sustituidas por RALALinearAttention y 6 capas ancla cuadráticas |
| Parametros totales | No disponible de forma explícita; el decodificador Qwen2 es de 0,5B (D=1024, H=16, head_dim=64) más la torre SigLIP congelada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se serializan en FP16; formato `attention_only_fp16`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`attention_weights.safetensors`, 259,69 MB), más `surgical_manifest.json`, `config.json`, tokenizer BPE y preprocesador de imagen |

## Arquitectura y entrenamiento

El modelo parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión 1024, 16 cabezas y head_dim 64. La modificación quirúrgica afecta a 18 de las 24 capas del decodificador (`hybrid_3_1`): las proyecciones de self-attention se reemplazan por el operador RALALinearAttention, de la familia de atención lineal, mientras se conservan con atención cuadrática original las capas ancla [3, 7, 11, 15, 19, 23]. También se entrenan los layernorm del decodificador. Quedan congelados y excluidos del artefacto la torre de visión (`vision_tower.*`, 27 capas), el proyector multimodal, los MLP del decodificador y los embeddings.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, sobre un único NVIDIA GeForce RTX 3090 de 24 GB y sin VRAM ocupada por el profesor en GPU (0 MB). Se ejecutaron 316 pasos de optimización (141 en la etapa 1 y 175 en la etapa 2) en 120,5 segundos, con un pico de VRAM de 13.959 MB. El conjunto de datos es `derek-thomas/ScienceQA`. El manifiesto quirúrgico (`surgical_manifest.json`, schema `neuralops.surgery/v2`) registra 552 tensores guardados con formato `attention_only_fp16`.

## Capacidades

- Respuesta visual a preguntas (visual question answering) en inglés: recibe imagen y texto y genera respuesta textual.
- Razonamiento multimodal sobre contenido STEM, específicamente en el dominio de ScienceQA.
- Generación de texto conversacional en inglés con plantilla de chat (`chat_template.json`).
- Formato de entrada image-text-to-text con preprocesador de imagen configurado.
- Inferencia mediante la API pública de NeuralOps Hub (`load_surgeried_model`).
- No se documentan capacidades de tool calling, function calling, agentes, modo de razonamiento explícito ni soporte de audio.

## Casos de uso

- Evaluación de atención lineal en VLM: sirve como banco de pruebas reproducible para medir la pérdida de calidad al sustituir atención cuadrática por RALA en 18 de 24 capas, comparando contra el profesor (`llava-hf/llava-interleave-qwen-0.5b-hf`, 63,75 % de precisión) y el estado pre-destilación (40,00 %).
- Investigación en compresión de modelos multimodales: el artefacto de 259,69 MB frente a 1,66 GB del base permite estudiar el compromiso entre huella en disco y precisión (45,00 % frente a 63,75 % del profesor) en entornos con almacenamiento limitado.
- Prototipado de asistentes educativos STEM: el modelo responde preguntas con imagen sobre contenidos de ciencias, adecuado para demos de bajo coste en un dominio acotado y en inglés.
- Validación de pipelines de destilación offline: los datos de telemetría (316 pasos, 120,5 s, pico de 13.959 MB en RTX 3090) permiten reproducir el flujo de destilación con caché de representaciones sin cargar el profesor en GPU.
- Integración en frameworks de "attention zoo": al estar registrado como `rala_attention` en NeuralOps, puede cargarse junto con otros operadores lineales para comparativas controladas bajo el mismo protocolo de evaluación.
- Experimentos de ablación sobre capas ancla: la configuración `hybrid_3_1` con capas cuadráticas en [3, 7, 11, 15, 19, 23] permite estudiar qué capas requieren atención cuadrática para preservar el razonamiento visual.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre ScienceQA (Image-Bearing STEM Subset, validation):

| Metrica | Teacher Baseline | Pre-KD / Zero-Shot | Post-KD / Final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 40,00 | 45,00 | +5,00 |
| Perplexity | 2,45 | 243,65 | 3,16 | -240,49 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con pesos FP16 de 259,69 MB para las capas modificadas, el modelo completo (incluida la torre SigLIP congelada y el resto de componentes del base) requiere cargar también los pesos no incluidos en el artefacto quirúrgico.
- GPU de entrenamiento documentada: NVIDIA GeForce RTX 3090 (24 GB), con pico de 13.959 MB de VRAM durante la destilación.
- Cabe en GPU de consumo: sí, el entrenamiento documentado se ejecutó en una RTX 3090; no hay datos de inferencia en GPUs inferiores.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-rala-attention-scienceqa` | 0,5B (decodificador) | No disponible | 45,00 % accuracy, PPL 3,16 | MIT | Hugging Face, librería neuralops |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | 0,5B (decodificador) | No disponible | 63,75 % accuracy, PPL 2,45 | No disponible en la información | Hugging Face |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Pérdida de precisión significativa frente al profesor: 45,00 % frente a 63,75 % en ScienceQA validation, una caída de 18,75 puntos porcentuales.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden únicamente del autor.
- El modelo solo soporta inglés; no hay evidencia de capacidades multilingües.
- Dominio muy acotado: entrenado y evaluado únicamente sobre `derek-thomas/ScienceQA`; el comportamiento fuera de ese dominio no está documentado.
- El artefacto contiene solo las capas modificadas (18/24 capas de self-attention más layernorm); es necesario el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` para reconstruir el modelo completo.
- Dependencia de la librería `neuralops`, poco extendida, para la carga del modelo.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de sesgo ni de robustez.
- Licencia MIT permisiva para uso comercial, pero el modelo base tiene su propia licencia, no detallada en la información disponible.
- Adopción muy baja (40 descargas, 0 likes) y ausencia de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-rala-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de RALALinearAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/rala_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
