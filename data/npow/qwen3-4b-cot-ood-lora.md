# npow/qwen3-4b-cot-ood-lora

## Resumen

`npow/qwen3-4b-cot-ood-lora` es una colección de adaptadores LoRA (PEFT) publicados como artefacto abierto para reproducir los resultados del artículo *On the Out-of-Distribution Generalization of Chain-of-Thought* (arXiv:2611.06438). No es un modelo preentrenado desde cero, sino cuatro adaptadores de bajo rango (`r=16, alpha=32`) que se montan sobre el modelo base Qwen3-4B de Alibaba. Su propósito es experimental: comparar el efecto de entrenar con y sin cadena de pensamiento (CoT) sobre la capacidad de generalizar a problemas de composición de mayor profundidad que los vistos en entrenamiento.

El problema que aborda es la generalización fuera de distribución (OOD) en tareas de composición: un modelo entrenado con composiciones de 3 pasos debe resolver composiciones de 5, 7 y 9 pasos. Los resultados del autor muestran una diferencia muy marcada entre entrenar con CoT y sin CoT, lo que convierte a estos adaptadores en una referencia útil para investigadores que estudien razonamiento composicional y formatos de entrenamiento.

La relevancia es doble: por un lado, es un artefacto reproducible (seeds fijos, hiperparámetros documentados, entrenado en Modal con NVIDIA H100 80GB); por otro, demuestra que un modelo de 4.000 millones de parámetros con el formato de entrenamiento adecuado puede alcanzar precisiones OOD altas en tareas sintéticas de composición, algo que el mismo modelo sin CoT no logra. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder Qwen3-4B |
| Parámetros totales | No disponible (adaptadores LoRA con r=16; el modelo base Qwen3-4B tiene 4.000 millones) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (heredada de Qwen3-4B; no especificada en la model card) |
| Tipos de cuantización | No disponible (los adaptadores se distribuyen en safetensors; la cuantización depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles (no especificados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA, librería `peft`) |

## Arquitectura y entrenamiento

El artefacto contiene cuatro adaptadores LoRA independientes, todos con rango 16 y alpha 32, entrenados sobre Qwen3-4B con semilla 42: `3step_cot_seed42`, `3step_nocot_seed42`, `1step_cot_seed42` y `1step_nocot_seed42`. La variable experimental es doble: la profundidad de composición del entrenamiento (1 paso frente a 3 pasos) y la presencia o ausencia de estados intermedios de cadena de pensamiento en la secuencia de entrenamiento (CoT frente a respuesta directa). El entrenamiento se realizó en Modal con GPU NVIDIA H100 de 80 GB.

Las tareas son sintéticas: composiciones de tareas atómicas tipo Atom-Task, donde cada paso transforma una entrada y el modelo debe encadenar varias transformaciones. El conjunto de evaluación incluye divisiones de 3, 5, 7 y 9 pasos, siendo las de 5, 7 y 9 pasos fuera de distribución respecto al entrenamiento de 3 pasos. No se documentan en la model card el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; estos datos deben consultarse en el artículo arXiv:2611.06438.

## Capacidades

- Razonamiento composicional multi-paso: los adaptadores con CoT resuelven cadenas de transformaciones de hasta 9 pasos con precisión medida en el artículo.
- Generación de cadenas de pensamiento: los checkpoints `*_cot_*` producen estados intermedios explícitos antes de la respuesta final.
- Respuesta directa sin razonamiento explícito: los checkpoints `*_nocot_*` generan únicamente la respuesta final, útiles como línea base experimental.
- Generalización OOD controlada: el artefacto está diseñado para medir extrapolación de profundidad composicional (3 pasos en entrenamiento, 5-9 pasos en test).
- Herencia de capacidades del modelo base Qwen3-4B (generación de texto, código, multilingüismo), aunque no se documentan en la model card para estos adaptadores.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reproducción de experimentos académicos: cargar los cuatro adaptadores y evaluar sobre las divisiones de 3, 5, 7 y 9 pasos para replicar la Tabla 1 del artículo con semilla 42.
- Estudio del efecto del formato CoT en generalización: comparar `3step_cot_seed42` frente a `3step_nocot_seed42` en la misma tarea para aislar la contribución del razonamiento intermedio.
- Investigación en razonamiento composicional: usar las tareas Atom-Task como banco de pruebas controlado para medir extrapolación de profundidad, con un modelo pequeño (4B) que cabe en una sola GPU.
- Línea base para nuevos métodos de entrenamiento: los adaptadores `nocot` sirven como referencia de bajo rendimiento OOD frente a la que comparar técnicas alternativas (destilación de CoT, curriculum learning, etc.).
- Docencia y divulgación: ilustrar de forma empírica la diferencia entre entrenar con y sin cadena de pensamiento usando pesos abiertos y un pipeline PEFT estándar.
- Auditoría de artefactos abiertos: verificar la reproducibilidad declarada (seeds, hiperparámetros, hardware) como parte de estudios sobre calidad de publicaciones en ML.

## Benchmarks y rendimiento

Resultados de exact-match OOD medidos por el autor sobre 500 ejemplos de test por división (media ± desviación entre semillas):

| Configuración de entrenamiento | 3 pasos | 5 pasos (OOD) | 7 pasos (OOD) | 9 pasos (OOD) |
|---|---:|---:|---:|---:|
| 3-Step CoT (3 semillas) | 99,27% ± 0,12% | 95,07% ± 0,64% | 88,53% ± 0,31% | 77,80% ± 1,93% |
| 3-Step No-CoT (3 semillas) | 69,93% ± 1,33% | 30,60% ± 2,00% | 12,20% ± 0,87% | 4,73% ± 1,10% |
| 1-Step CoT (2 semillas) | 85,60% ± 0,00% | 65,30% ± 0,99% | No disponible | No disponible |
| 1-Step No-CoT (2 semillas) | 12,20% ± 0,28% | 7,20% ± 1,13% | No disponible | No disponible |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para estos adaptadores.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 0,5 GB; el modelo base Qwen3-4B debe descargarse por separado (aproximadamente 8 GB en fp16).
- VRAM estimada para inferencia en fp16: en torno a 8-9 GB incluyendo el modelo base y los adaptadores; en cuantización de 8 bits, aproximadamente 5-6 GB; en 4 bits, aproximadamente 3-4 GB (estimaciones para el modelo base, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3070/4060 Ti en adelante); el entrenamiento original se realizó en NVIDIA H100 80GB en Modal.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, usando fp16 o cuantización.
- Opciones de despliegue: `peft` + `transformers` (carga estándar de adaptadores), vLLM con soporte LoRA, TGI con adaptadores, y llama.cpp/Ollama si se fusionan los adaptadores con el modelo base y se convierte a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| npow/qwen3-4b-cot-ood-lora | 4B (base) + LoRA r=16 | No disponible | Adaptadores LoRA para estudio de generalización CoT OOD | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B | 4B | No disponible en esta ficha | Modelo base preentrenado e instruido | Apache 2.0 | Hugging Face |
| Adaptadores LoRA de razonamiento sobre modelos 3-7B (genéricos) | 3-7B | Variable | Fine-tuning para CoT | Variable | Hugging Face |

No se dispone de comparativas publicadas con otros adaptadores específicos de generalización composicional en la información proporcionada.

## Limitaciones y advertencias

- El alcance es experimental: los adaptadores están entrenados sobre tareas sintéticas Atom-Task y no se ha validado su utilidad en dominios reales.
- No se documentan sesgos conocidos, pero al heredar el modelo base Qwen3-4B pueden persistir los sesgos de este.
- Riesgo de alucinación: los checkpoints `*_cot_*` generan cadenas de razonamiento que pueden contener pasos incorrectos aunque la respuesta final sea correcta en tareas sintéticas; no se ha evaluado la fidelidad del razonamiento.
- Los idiomas soportados no están especificados; el entrenamiento se realizó presumiblemente en inglés sobre tareas sintéticas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B tiene su propia licencia que debe verificarse por separado.
- El rendimiento cae de forma notable al aumentar la profundidad OOD (del 99,27% en 3 pasos al 77,80% en 9 pasos en la configuración CoT), por lo que no debe asumirse extrapolación robusta más allá de 9 pasos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación independiente fuera del artículo.
- Los datos de la model card citan un arXiv con identificador 2611.06438, que debe verificarse directamente en arXiv antes de citarlo.

## Enlaces

- Hugging Face: https://huggingface.co/npow/qwen3-4b-cot-ood-lora
- Artículo: https://arxiv.org/abs/2611.06438
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Librería PEFT: https://github.com/huggingface/peft
