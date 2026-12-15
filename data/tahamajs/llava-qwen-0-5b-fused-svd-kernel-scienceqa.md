# tahamajs/llava-qwen-0.5b-fused-svd-kernel-scienceqa

## Resumen

`llava-qwen-0.5b-fused-svd-kernel-scienceqa` es un checkpoint de cirugía de atención multimodal publicado por el usuario tahamajs dentro del proyecto NeuralOps. Parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` (torre de visión SigLIP congelada, proyector MLP de dos capas y decodificador Qwen2 de 24 capas con dimensión oculta 1024, 16 cabezas y head_dim 64) y sustituye el módulo de atención estándar por `FusedSVDKernelAttention`, un operador de atención lineal basado en SVD y kernel, en 18 de las 24 capas del decodificador. El resultado es un artefacto diferencial de 144,23 MB (frente a los 1,66 GB del base en FP16), es decir, un 91,5 % menos de peso en disco.

El modelo está afinado y destilado sobre el subconjunto con imágenes de ScienceQA (split de validación) y se distribuye como pesos delta quirúrgicos en safetensors FP16, no como un checkpoint completo autónomo: requiere cargar el modelo base y aplicar los pesos modificados con la librería `neuralops`. Su relevancia es fundamentalmente metodológica: demuestra un flujo de compresión de atención en un VLM pequeño (0,5B) ejecutable en una única RTX 3090 de 24 GB, con telemetría reproducible de entrenamiento (244 pasos, 120,3 s, 17.472 MB de VRAM pico).

Los resultados declarados por el autor son modestos: 31,25 % de accuracy en ScienceQA (subconjunto con imágenes, validación) frente al 63,75 % del profesor original, con una perplejidad de 3,25 tras la destilación (partiendo de 12.161,91 en el estado previo al KD). Es, por tanto, un modelo de investigación y validación de técnicas de cirugía de atención, no un VLM listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM tipo LLaVA: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64) con atención `FusedSVDKernelAttention` en 18/24 capas (esquema `hybrid_3_1`) |
| Parametros totales | no disponible (el artefacto delta pesa 144,23 MB en FP16; el base completo pesa 1,66 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16 safetensors) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (delta quirúrgico FP16: `attention_weights.safetensors`) + tokenizer BPE (`tokenizer.json`, `vocab.json`, `merges.txt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es LLaVA-Interleave con Qwen2-0.5B como decodificador. La cirugía sustituye la autoatención de 18 de las 24 capas del decodificador por `FusedSVDKernelAttention` (familia `svd`), manteniendo 6 capas de atención cuadrática como anclas en los índices `[3, 7, 11, 15, 19, 23]` (patrón `hybrid_3_1`). Quedan congelados y excluidos de los pesos guardados: la torre SigLIP completa (27 capas), el proyector multimodal, los MLP del decodificador y los embeddings. Solo se serializan las atenciones modificadas y los layernorm del decodificador entrenados.

El entrenamiento se realizó mediante destilación de conocimiento con la arquitectura de caché offline de representaciones de NeuralOps, en una NVIDIA GeForce RTX 3090 (24 GB) con 0 MB de VRAM ocupada por el profesor en GPU. Se ejecutaron 244 pasos de optimización (96 en la etapa 1 y 148 en la etapa 2) durante 120,3 s, con un pico de VRAM de 17.472 MB. El dataset de evaluación y ajuste es `derek-thomas/ScienceQA`, subconjunto con imágenes del split de validación. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto condicionada por imagen (pipeline `image-text-to-text`), orientada a preguntas y respuestas visuales de tipo STEM.
- Razonamiento visual de preguntas de ciencias sobre el formato de ScienceQA (pregunta + imagen + opciones).
- Conversación multi-turno básica mediante plantilla de chat (`chat_template.json` incluido).
- Procesamiento de imágenes con preprocesador propio (`preprocessor_config.json`).
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso.
- No se documenta modo de razonamiento explícito ni capacidades de audio o vídeo.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación en compresión de atención: validar el operador `FusedSVDKernelAttention` frente a atención cuadrática en un VLM pequeño, comparando accuracy y perplejidad antes y después del KD sobre ScienceQA.
- Reproducción de experimentos de destilación offline: el paquete incluye `training_metrics.json` y `surgical_manifest.json`, lo que permite reproducir la topología de cirugía (`hybrid_3_1`) y las métricas en una sola RTX 3090.
- Prototipado de VLM de bajo coste: servir un modelo visual de 0,5B con artefacto de 144 MB en entornos con VRAM limitada para pruebas de concepto de QA visual.
- Evaluación comparativa de operadores de atención: usar el checkpoint como brazo experimental en estudios que comparen `fused_svd_kernel` con otras familias (lineal, kernel, SVD) del zoo de NeuralOps.
- Docencia y demostraciones de cirugía de modelos: ilustrar cómo se sustituyen capas de atención selectivamente y se serializan solo los deltas, con un manifiesto explícito de componentes congelados.
- Benchmarking de pipelines de evaluación VQA: integrar el checkpoint en un arnés de evaluación sobre `derek-thomas/ScienceQA` para medir el impacto de la compresión en la precisión.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre ScienceQA, subconjunto con imágenes, split de validación:

| Metrica | Teacher baseline | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63,75 | 33,75 | 31,25 | -2,50 |
| Perplexity | 2,45 | 12.161,91 | 3,25 | -12.158,66 |

Telemetría de entrenamiento declarada: RTX 3090 (24 GB), 244 pasos de optimización (96 etapa 1, 148 etapa 2), 120,3 s de duración, 17.472 MB de VRAM pico, marca temporal 2026-11-11T06:09:54Z.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto delta ocupa 144,23 MB en FP16 y el modelo base completo 1,66 GB, por lo que la inferencia requiere cargar el base más los deltas.
- GPU recomendadas: el autor entrenó en una NVIDIA GeForce RTX 3090 (24 GB) con 17.472 MB de VRAM pico; para inferencia de un VLM de 0,5B se espera que quepa en GPUs consumer de 8-12 GB, aunque no se publican cifras medidas.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 y superiores; no hay medición publicada.
- Opciones de despliegue: la model card solo documenta la API pública de NeuralOps Hub (`neuralops.hub.load_surgeried_model`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-fused-svd-kernel-scienceqa` | base 0,5B (delta 144,23 MB) | no disponible | 31,25 % accuracy (declarado, no verificado) | MIT | Hugging Face, librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | 0,5B | no disponible | 63,75 % accuracy como profesor (declarado en esta ficha) | no disponible en la información proporcionada | Hugging Face |
| Otros VLM de ~0,5B (p. ej. familia Qwen2-VL pequeña) | no disponible en la información proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparación directa relevante es contra el modelo base: el checkpoint quirúrgico reduce el artefacto un 91,5 % (1,80x más pequeño en bytes, 11,80x según el autor) a costa de una caída de 32,5 puntos porcentuales de accuracy en ScienceQA.

## Limitaciones y advertencias

- El checkpoint es un delta quirúrgico: no es autónomo y requiere el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` y la librería `neuralops` para cargarse.
- La accuracy declarada (31,25 %) es inferior a la del profesor (63,75 %) y a la del estado pre-KD (33,75 %); el modelo no es apto para producción sin validación adicional.
- Las métricas del model-index están marcadas como `verified: false`; son cifras declaradas por el autor.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- No se documentan sesgos, riesgos de alucinación específicos ni evaluaciones de seguridad.
- No se documenta longitud de contexto, lo que impide planificar cargas de conversación larga.
- El pipeline de despliegue está ligado a `neuralops`; no hay soporte documentado en ecosistemas estándar (vLLM, llama.cpp, TGI).
- Licencia MIT en el repositorio, pero con enlace a la licencia del proyecto NeuralOps en GitHub; conviene revisar los términos del proyecto antes de uso comercial.
- El modelo está especializado en ScienceQA y no se han evaluado otras tareas visuales.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-fused-svd-kernel-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
