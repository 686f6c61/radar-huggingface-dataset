# unl-reset/muse-ratio-news-fila-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-fila-lr1e-5-s42` es un checkpoint experimental de tipo *merged* (pesos fusionados) derivado de `muse-bench/MUSE-news_target`, un modelo de la familia Llama con 6.738.415.616 parámetros (aproximadamente 6,7 mil millones). Lo publica el usuario `unl-reset` como parte de los experimentos del benchmark MUSE (Machine Unlearning Six-way Evaluation) sobre el subconjunto de noticias (`muse-bench/MUSE-News`). El objetivo declarado en la model card es evaluar técnicas de *machine unlearning* (borrado selectivo de conocimiento) manteniendo un umbral de retención sobre el resto del conocimiento del modelo.

El checkpoint se ha obtenido con un ajuste fino de 2 épocas y una tasa de aprendizaje de 1e-5, y se seleccionó de forma retrospectiva sobre el propio benchmark, sin conjunto de validación independiente. La propia model card advierte explícitamente de que es un modelo experimental y de que no garantiza el borrado de ningún dato concreto. Su relevancia es, por tanto, metodológica: sirve como artefacto reproducible para estudiar hasta qué punto un modelo Llama de ~6,7B puede "olvidar" información de un corpus de noticias sin degradar su rendimiento general.

No es un modelo pensado para producción ni para uso general: no hay métricas publicadas de calidad, no se declaran idiomas soportados y la licencia heredada es Llama 2, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama, segun tag `llama`) |
| Parametros totales | 6.738.415.616 (~6,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 (`license: llama2`) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Llama, con 6.738.415.616 parámetros totales según los metadatos del Hub. El modelo parte de `muse-bench/MUSE-news_target` y se ha ajustado sobre el dataset `muse-bench/MUSE-News` con una tasa de aprendizaje de 1e-5 durante 2 épocas. El resultado es un checkpoint fusionado (*standalone merged checkpoint*), es decir, los pesos ya incorporan la actualización del ajuste fino y no requieren adaptadores externos.

El entrenamiento se enmarca en el benchmark MUSE, orientado a evaluar *machine unlearning* de seis vías. La model card indica que se cumple el umbral de retención ("Retain threshold satisfied: True"), pero también que la selección del checkpoint se hizo retrospectivamente sobre el benchmark y sin split de validación independiente. No se detallan la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva estándar de un modelo Llama de ~6,7B.
- Capacidad de razonamiento, código y matemáticas heredada del modelo base, aunque no hay evaluación publicada que la cuantifique.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles.
- Capacidad específica del experimento: comportamiento de "olvido" sobre el corpus de noticias de MUSE-News, sujeto a la advertencia de que no se garantiza el borrado de ningún dato concreto.

## Casos de uso

- Investigación en *machine unlearning*: usar el checkpoint como referencia reproducible para medir cuánto conocimiento de un corpus de noticias se ha eliminado y cuánto se retiene, comparándolo con `muse-bench/MUSE-news_target` y con otros checkpoints de la misma serie.
- Reproducción de experimentos del benchmark MUSE: el modelo permite replicar la configuración (lr 1e-5, 2 épocas, semilla 42) y analizar la sensibilidad del resultado a hiperparámetros.
- Estudio de degradación por ajuste fino: al ser un *merged checkpoint* de un modelo base conocido, sirve para analizar cómo un ajuste corto afecta a las capacidades generales del modelo.
- Evaluación de umbrales de retención: útil para validar metodologías que definen criterios cuantitativos de "retención satisfactoria" en tareas de borrado.
- Análisis de sesgos y fuga de información: permite comprobar si el proceso de olvido introduce sesgos o filtra información residual del corpus de noticias.
- Docencia y formación: ejemplo práctico de pipeline de *unlearning* con `transformers` y pesos en safetensors para explicar el ciclo completo de ajuste, fusión y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara el cumplimiento del umbral de retención del benchmark MUSE ("Retain threshold satisfied: True"), sin cifras concretas ni comparación con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 13-14 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB.
- Cuantización a 8 bits: ~7 GB de pesos; a 4 bits: ~4 GB de pesos (no se distribuyen variantes cuantizadas oficiales, habría que generarlas).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16 con contexto limitado, o en GPUs de 8-12 GB si se cuantiza a 4/8 bits.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama serían posibles tras convertir los pesos, aunque no están documentados oficialmente para este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-fila-lr1e-5-s42` | ~6,7B | No disponible | No publicado (solo umbral de retención MUSE) | Llama 2 | Hugging Face (0 descargas, 0 likes) |
| `muse-bench/MUSE-news_target` (modelo base) | ~6,7B (heredado) | No disponible | No disponible | Llama 2 (heredada) | Hugging Face |
| Llama 2 7B (referencia de la familia) | ~6,7B | 4096 tokens (estándar Llama 2) | Publicado por Meta en su model card | Llama 2 | Hugging Face, amplia adopción |

La comparación con Llama 2 7B es la más directa por tamaño y familia, pero conviene señalar que el contexto y los benchmarks de este checkpoint no están documentados y que su propósito es experimental, no de uso general.

## Limitaciones y advertencias

- Modelo experimental: la model card indica explícitamente que no garantiza el borrado de ningún dato concreto.
- Selección retrospectiva sobre el benchmark y ausencia de split de validación independiente: riesgo de sobreajuste a la métrica de evaluación.
- Sin métricas de calidad publicadas: no hay evidencia de que las capacidades generales del modelo base se conserven tras el ajuste.
- Idiomas soportados no declarados: no se puede asumir un buen rendimiento multilingüe.
- Longitud de contexto no documentada.
- Licencia Llama 2: restricciones de uso comercial y obligaciones de atribución según los términos de Meta; revisar antes de cualquier uso en producción.
- Riesgo de alucinación y sesgos: inherentes a un modelo Llama de ~6,7B sin evaluación específica; el proceso de *unlearning* podría introducir sesgos adicionales no medidos.
- Cero descargas y cero likes en el Hub: no hay evidencia de uso comunitario ni de validación externa.
- No apto para producción sin una evaluación propia exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-fila-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Benchmark MUSE (referencia del proyecto): no disponible en la informacion proporcionada
