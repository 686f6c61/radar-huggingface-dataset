# unl-reset/muse-ratio-news-ihl_reset_both-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_reset_both-lr1e-5-s42` es un checkpoint experimental de la familia Llama publicado por el usuario `unl-reset` en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base `muse-bench/MUSE-news_target`, entrenado sobre el conjunto de datos `muse-bench/MUSE-News` con una tasa de aprendizaje de 1e-5 durante 2 épocas. El modelo tiene 6.738.415.616 parámetros (aproximadamente 6.700 millones) y se distribuye en formato `safetensors` bajo licencia Llama 2.

El propósito declarado del checkpoint es servir como punto de control fusionado (standalone merged checkpoint) dentro de experimentos de "reset" o borrado selectivo de conocimiento, en el contexto del benchmark MUSE (Machine Unlearning / Selective Erasure). La model card indica explícitamente que se seleccionó retrospectivamente sobre el propio benchmark, sin partición de validación independiente, y que no garantiza el borrado de ningún dato concreto.

Es relevante ahora porque forma parte de la línea de trabajo en *machine unlearning* aplicado a modelos de lenguaje: evaluar si un modelo ajustado puede olvidar información específica (en este caso, noticias) manteniendo el rendimiento general. Su público objetivo son investigadores que comparan metodologías de borrado selectivo, no desarrolladores que buscan un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Llama, según tag `llama`) |
| Parametros totales | 6.738.415.616 (~6,7 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en `safetensors`; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 (`license: llama2`) |
| Formato de pesos | `safetensors` (repo de 13,5 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Llama, con 6.738.415.616 parámetros totales según los metadatos del Hub. No se dispone de información detallada en la model card sobre número de capas, dimensiones de atención, tipo de atención (MHA/GQA) ni mecanismo de normalización; la ficha se limita a indicar que es un checkpoint fusionado extraído de un ajuste sobre `muse-bench/MUSE-news_target`.

El entrenamiento se realizó sobre el dataset `muse-bench/MUSE-News` con una tasa de aprendizaje de 1e-5 y 2 épocas. La model card indica que se cumple el umbral de retención (*Retain threshold satisfied: True*) y que la selección del checkpoint fue retrospectiva sobre el benchmark, sin validación independiente. No se documentan datos de RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La nomenclatura `ihl_reset_both` sugiere una variante de experimento de *reset* (probablemente *influence-function-based* o similar) aplicada a ambos componentes del benchmark, pero no se aporta detalle técnico.

## Capacidades

- Generación de texto autoregresiva estándar (pipeline `text-generation`).
- Compatible con `transformers` y con Text Generation Inference (tags `text-generation-inference` y `endpoints_compatible`).
- Capacidad de razonamiento, código o matemáticas: no documentada específicamente; hereda las del modelo base Llama.
- Soporte de *tool calling* / *function calling*: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles.
- Uso previsto como checkpoint de investigación en experimentos de borrado selectivo (*unlearning*), no como modelo de propósito general.

## Casos de uso

- Investigación en *machine unlearning*: el checkpoint sirve como punto de comparación para medir cuánto conocimiento sobre noticias se ha eliminado y cuánto rendimiento general se conserva, usando el benchmark MUSE-News como referencia.
- Evaluación de metodologías de *reset* selectivo: permite reproducir el experimento `ihl_reset_both` con LR 1e-5 y 2 épocas y compararlo con otras variantes del mismo autor o de la literatura.
- Análisis de retención de capacidades: al ser un modelo de ~6,7 B parámetros basado en Llama, se puede evaluar su rendimiento en tareas generales (perplejidad, QA) tras el ajuste para detectar degradación colateral.
- Estudio de sesgos de selección de checkpoint: al haberse seleccionado retrospectivamente sobre el benchmark, es útil para ilustrar metodologías de evaluación más rigurosas con particiones de validación independientes.
- Reproducibilidad de experimentos: el repo incluye los pesos completos en `safetensors`, lo que facilita la verificación de resultados por terceros en entornos de investigación.
- Integración en pipelines de TGI: al ser compatible con Text Generation Inference, puede desplegarse en un servidor de inferencia para generar respuestas de referencia en estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara que se cumple el umbral de retención (*Retain threshold satisfied: True*), sin cifras concretas ni comparación con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 13,5 GB en `fp16`/`bf16` (6,7 B parámetros × 2 bytes). En cuantización de 8 bits rondaría los 7 GB; en 4 bits, unos 4 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para `fp16` sin problemas. Para cuantizaciones de 4/8 bits, GPU consumer como RTX 3090/4090 o incluso RTX 4080 (16 GB) en 8 bits.
- Cabe en GPU consumer: sí, en `fp16` en RTX 4090 (24 GB) y en cuantización de 4 bits en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI), vLLM (compatible con arquitectura Llama), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_reset_both-lr1e-5-s42` | ~6,7 B | No disponible | Llama 2 | Hugging Face (9 descargas) | Checkpoint experimental de *unlearning* |
| `muse-bench/MUSE-news_target` (modelo base) | No disponible | No disponible | No disponible | Hugging Face | Modelo base del ajuste |
| Llama 2 7B | ~6,7 B | 4.096 tokens | Llama 2 | Amplia | Modelo generalista de referencia de la misma familia |

La comparación con Llama 2 7B es pertinente por tamaño y familia, pero el checkpoint aquí descrito está especializado en experimentos de borrado selectivo y no está pensado para uso general. No se dispone de datos de rendimiento comparativos.

## Limitaciones y advertencias

- El propio autor advierte que el modelo no garantiza el borrado de ningún dato específico.
- Selección retrospectiva sobre el benchmark sin partición de validación independiente: riesgo alto de sobreajuste a la métrica de evaluación y de resultados no generalizables.
- Licencia Llama 2: restricciones de uso comercial y obligaciones de atribución según los términos de Meta; revisar antes de cualquier uso en producción.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un ajuste sobre datos de noticias, puede generar contenido plausible pero incorrecto.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe.
- Longitud de contexto no documentada; no asumir la ventana de Llama 2 7B (4.096 tokens) sin verificación.
- Modelo de investigación con 9 descargas y 0 likes: sin comunidad de validación ni soporte.
- No apto para producción sin evaluación adicional de seguridad, sesgos y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_reset_both-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Resultado de búsqueda web no relacionado (UEFA Nations League): https://www.uefa.com/uefanationsleague/
