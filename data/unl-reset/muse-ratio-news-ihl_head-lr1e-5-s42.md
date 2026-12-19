# unl-reset/muse-ratio-news-ihl_head-lr1e-5-s42

## Resumen

muse-ratio-news-ihl_head-lr1e-5-s42 es un checkpoint experimental publicado por el usuario unl-reset dentro del ecosistema del benchmark MUSE (Machine Unlearning Six-way Evaluation). Se trata de un ajuste fino del modelo base muse-bench/MUSE-news_target, orientado a evaluar técnicas de desaprendizaje (unlearning) sobre un corpus de noticias, en concreto mediante la variante denominada "ihl_head" con una tasa de aprendizaje de 1e-5 en la época 19.

El modelo se distribuye como checkpoint fusionado independiente ("standalone merged checkpoint") en formato safetensors y arquitectura tipo Llama, con 6.738.415.616 parámetros totales y un tamaño de repositorio de 13,5 GB. Su relevancia es metodológica: sirve como artefacto reproducible para estudiar si un modelo ajustado puede "olvidar" datos concretos de un conjunto de noticias sin degradar el rendimiento general, aunque el propio autor advierte de que no garantiza el borrado efectivo de ningún dato específico.

La ficha se basa únicamente en los metadatos del Hub y en la model card proporcionada; no se dispone de información sobre idiomas, datos de entrenamiento detallados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (según tag `llama` en el Hub) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors |
| Modelo base | muse-bench/MUSE-news_target |
| Dataset de referencia | muse-bench/MUSE-News |
| Libreria | transformers |
| Tamano del repositorio | 13,5 GB |
| Epoca reportada | 19 |
| Learning rate | 1e-5 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un ajuste fino del checkpoint muse-bench/MUSE-news_target, con arquitectura tipo Llama según las etiquetas del Hub. El número de parámetros (6.738.415.616) es consistente con un modelo de la familia Llama-2 de aproximadamente 7.000 millones de parámetros, aunque la model card no lo confirma explícitamente.

El entrenamiento se realizó sobre el dataset muse-bench/MUSE-News con una tasa de aprendizaje de 1e-5 y se reporta la época 19. La model card indica que se cumple el "retain threshold" (umbral de retención) y que la selección del checkpoint se hizo de forma retrospectiva sobre el propio benchmark, sin partición de validación independiente. No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO u otras. El sufijo "ihl_head" sugiere una variante de ajuste sobre la cabeza del modelo (head), pero no se documenta en detalle.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Compatible con `transformers` y con `text-generation-inference` (etiquetas del Hub).
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas, visión o tool calling: no documentadas en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo de pensamiento (etiquetas think): no documentado.

## Casos de uso

- Investigación en desaprendizaje de modelos: el checkpoint sirve como artefacto de referencia para reproducir experimentos del benchmark MUSE-News y comparar la eficacia de distintas variantes de unlearning.
- Evaluación de retención de conocimiento: al reportarse el cumplimiento del "retain threshold", puede usarse para medir cuánto conocimiento general conserva el modelo tras el ajuste.
- Reproducibilidad de experimentos académicos: permite a otros grupos comparar sus propios ajustes con esta configuración concreta (lr 1e-5, época 19, variante ihl_head).
- Estudio de la relación entre tasa de aprendizaje y olvido: el nombre del checkpoint codifica el learning rate, lo que facilita análisis comparativos entre configuraciones.
- Análisis de sesgo y fidelidad en modelos ajustados sobre noticias: útil para estudiar cómo el ajuste sobre un corpus periodístico afecta a la generación de texto informativo.
- Base para experimentos de destilación o poda posteriores: al ser un checkpoint fusionado en safetensors, puede cargarse directamente en `transformers` para pruebas de compresión o cuantización.
- Docencia y formación en técnicas de unlearning: ejemplo concreto y reproducible de un pipeline de ajuste con fines de borrado de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~6,7 mil millones de parámetros, se estima aproximadamente 13-14 GB en precisión FP16/BF16 y en torno a 4-8 GB con cuantización de 4 bits (estimación basada en el tamaño del modelo; no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para FP16; GPUs de 8-12 GB para cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 8-12 GB con cuantización (estimación).
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI, según etiquetas del Hub), vLLM, llama.cpp/Ollama (requiere conversión a GGUF, no publicada), endpoints compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de información suficiente sobre modelos comparables dentro del benchmark MUSE-News. Como referencia estructural, el modelo pertenece a la familia de ~7.000 millones de parámetros tipo Llama-2, pero no se han publicado métricas que permitan una comparación rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unl-reset/muse-ratio-news-ihl_head-lr1e-5-s42 | 6.738.415.616 | No disponible | llama2 | Hugging Face (0 descargas) |
| muse-bench/MUSE-news_target (base) | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de ~7B tipo Llama-2 | ~7.000.000.000 | No disponible | llama2 | Hugging Face |

## Limitaciones y advertencias

- La model card advierte explícitamente de que este modelo experimental "no garantiza el borrado de ningún dato específico".
- La selección del checkpoint se hizo retrospectivamente sobre el benchmark, sin partición de validación independiente, lo que introduce riesgo de sobreajuste a la métrica de evaluación.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se puede asumir multilingüismo.
- Licencia llama2: restringe el uso comercial y exige cumplir la política de uso aceptable de Meta; conviene revisar los términos antes de cualquier despliegue en producción.
- El modelo tiene 0 descargas y 0 likes en el Hub, lo que indica que no ha sido validado por la comunidad.
- No se publican datos de cuantización, contexto máximo ni resultados de evaluación, lo que limita su uso directo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_head-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
