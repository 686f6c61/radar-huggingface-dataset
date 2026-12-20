# unl-reset/muse-ratio-news-ihl_reset_head-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_reset_head-lr1e-4-s42` es un checkpoint experimental de tipo Llama publicado por el usuario `unl-reset` en Hugging Face. Se trata de un ajuste fino (*fine-tuning*) del modelo base `muse-bench/MUSE-news_target`, entrenado sobre el conjunto de datos `muse-bench/MUSE-News` con una tasa de aprendizaje de 0,0001 durante 3 épocas, y fusionado posteriormente en un único checkpoint independiente (*standalone merged checkpoint*).

El modelo tiene 6.738.415.616 parámetros (aproximadamente 6,7 mil millones) y un tamaño de repositorio de 13,5 GB, lo que corresponde a pesos en precisión de 16 bits. Su nombre sugiere que forma parte de una familia de experimentos orientados a la eliminación selectiva de conocimiento (*unlearning*) en modelos de lenguaje, en concreto sobre datos de noticias del benchmark MUSE.

La relevancia de este checkpoint es fundamentalmente metodológica: la propia model card advierte de que no se garantiza la eliminación de ningún dato concreto, de que el umbral de retención (*retain threshold*) no se ha satisfecho y de que la selección se realizó retrospectivamente sobre el propio benchmark sin conjunto de validación independiente. Por tanto, debe considerarse una pieza de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia `llama` según los tags del Hub) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer decoder-only de la familia Llama, con aproximadamente 6,7 mil millones de parámetros. El checkpoint se obtiene mediante ajuste fino del modelo base `muse-bench/MUSE-news_target` sobre el dataset `muse-bench/MUSE-News`, con una tasa de aprendizaje de 1e-4 y 3 épocas de entrenamiento. El sufijo `ihl_reset_head` del identificador apunta a una variante experimental de la cabeza del modelo dentro de una campaña de experimentos de *unlearning* o *machine unlearning* sobre conocimiento de noticias.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni sobre el uso de técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá del procedimiento de ajuste fino y la fusión de pesos en un checkpoint único. La model card indica explícitamente que el umbral de retención no se ha cumplido y que la selección del checkpoint se hizo de forma retrospectiva sobre el benchmark, sin partición de validación independiente.

## Capacidades

- Generación de texto autoregresiva en el formato estándar de modelos Llama.
- Ajuste específico sobre datos de noticias del benchmark MUSE-News, orientado a experimentos de eliminación de conocimiento.
- Compatibilidad con `transformers` y con `text-generation-inference` (tags del Hub: `text-generation-inference`, `endpoints_compatible`).
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo *thinking*, visión, audio): no disponibles.

## Casos de uso

- Investigación en *machine unlearning*: el checkpoint sirve como referencia reproducible para evaluar métodos de eliminación de conocimiento sobre datos de noticias, comparando el comportamiento del modelo ajustado frente al modelo base `muse-bench/MUSE-news_target`.
- Reproducción de experimentos del benchmark MUSE: permite a investigadores replicar el ajuste con lr=1e-4 y 3 épocas sobre `muse-bench/MUSE-News` y estudiar la variabilidad entre semillas (el sufijo `s42` sugiere semilla 42).
- Evaluación de retención de capacidades generales: útil para medir cuánto degrada el ajuste las capacidades del modelo base en tareas ajenas al dominio de noticias.
- Estudio de la cabeza del modelo (*head reset*): el nombre del checkpoint indica que puede emplearse para analizar el efecto de reiniciar o modificar la cabeza de salida en procesos de *unlearning*.
- Integración en pipelines de evaluación automatizada mediante `text-generation-inference` o la API de inferencia de Hugging Face, gracias a los tags `endpoints_compatible` y `text-generation-inference`.
- Análisis de sesgos y alucinaciones en modelos ajustados sobre corpus de noticias, como paso previo a estudios de seguridad en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 13,5 GB de pesos, por lo que se recomienda al menos 16 GB de VRAM.
- VRAM estimada con cuantización de 8 bits: alrededor de 7-8 GB.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): alrededor de 4-5 GB.
- GPU recomendadas para FP16: NVIDIA A100 (40/80 GB), H100, L40S, RTX 4090 (24 GB) o RTX A6000 (48 GB).
- GPU de consumo: cabe en RTX 4090 y RTX 3090 en FP16; en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) solo con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag oficial del Hub), y potencialmente `vLLM` o `llama.cpp` si se generan conversiones a GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_reset_head-lr1e-4-s42` | 6,74 B | No disponible | llama2 | Hugging Face, 36 descargas |
| `muse-bench/MUSE-news_target` (modelo base) | No disponible | No disponible | No disponible | Hugging Face |
| Llama 2 7B (referencia de familia) | 6,74 B | 4096 tokens | llama2 | Hugging Face, ampliamente disponible |

La comparativa con Llama 2 7B es pertinente por compartir tamaño y licencia, pero no se dispone de datos de rendimiento del checkpoint evaluado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo no garantiza la eliminación de ningún dato concreto.
- El umbral de retención (*retain threshold*) no se ha satisfecho, según la propia documentación del autor.
- La selección del checkpoint se realizó retrospectivamente sobre el benchmark, sin conjunto de validación independiente, lo que introduce riesgo de sobreajuste a la métrica y sesgo de selección.
- Licencia `llama2`: restringe el uso comercial y exige cumplir la política de uso aceptable de Meta; es necesario revisar los términos antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; al estar ajustado sobre noticias, puede reproducir contenido factual incorrecto o desactualizado.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto no documentada; no debe asumirse la ventana estándar de Llama 2 sin verificar la configuración del modelo base.
- Modelo experimental con 36 descargas y 0 *likes*: no hay evidencia de uso en producción ni validación comunitaria.
- No se han publicado cuantizaciones oficiales ni resultados de benchmarks; cualquier uso en producción requeriría una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_reset_head-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Benchmark MUSE: https://huggingface.co/muse-bench
