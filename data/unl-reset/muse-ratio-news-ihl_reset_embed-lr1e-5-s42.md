# unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-5-s42` es un checkpoint experimental de la familia Llama publicado por el usuario `unl-reset` en el marco del benchmark MUSE (Machine Unlearning Six-way Evaluation). Se trata de un modelo derivado por ajuste fino de `muse-bench/MUSE-news_target` sobre el conjunto de datos `muse-bench/MUSE-News`, con el objetivo de evaluar tecnicas de *unlearning* o desaprendizaje de datos concretos en modelos de lenguaje.

El checkpoint tiene 6.738.415.616 parametros (aproximadamente 6.700 millones, compatible con la arquitectura Llama-7B) y se distribuye en formato `safetensors` con un tamano de repositorio de 13,5 GB, lo que corresponde a pesos en precision de 16 bits. La model card indica que es un "standalone merged checkpoint" entrenado con tasa de aprendizaje 1e-05 durante 16 epocas, y que cumple el umbral de retencion del benchmark (`Retain threshold satisfied: True`).

Su relevancia es metodologica mas que de producto: forma parte de una linea de experimentos reproducibles para medir hasta que punto un modelo puede olvidar informacion especifica sin degradar su rendimiento general. El propio autor advierte de que no garantiza el borrado de ningun dato concreto y de que la seleccion se hizo retrospectivamente sobre el benchmark, sin conjunto de validacion independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), segun el tag `llama` y el modelo base |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 Community License (`license: llama2`) |
| Formato de pesos | `safetensors` |
| Libreria | `transformers` |
| Modelo base | `muse-bench/MUSE-news_target` |
| Dataset de entrenamiento | `muse-bench/MUSE-News` |
| Tamano del repositorio | 13,5 GB |
| Pipeline | `text-generation` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del modelo base `muse-bench/MUSE-news_target`, que a su vez pertenece a la familia Llama segun los metadatos del Hub (tag `llama`). Con 6.738.415.616 parametros, el conteo encaja con un Llama de aproximadamente 7.000 millones de parametros. No se dispone de informacion adicional sobre numero de capas, dimensiones de atencion, tipo de normalizacion o funcion de activacion en la informacion proporcionada.

El entrenamiento consiste en un ajuste fino del modelo base sobre el dataset `muse-bench/MUSE-News` con una tasa de aprendizaje de 1e-05 durante 16 epocas, segun la model card. El nombre del checkpoint (`ihl_reset_embed`) sugiere una variante de reset de embeddings dentro de la metodologia de *unlearning* del benchmark MUSE, aunque no se detalla en la informacion disponible el procedimiento exacto, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica que el checkpoint cumple el umbral de retencion del benchmark y que la seleccion se realizo retrospectivamente sobre el propio benchmark, sin split de validacion independiente.

## Capacidades

- Generacion de texto autoregresiva, heredada de la arquitectura Llama del modelo base.
- Ajuste especifico para tareas de desaprendizaje evaluadas en el benchmark MUSE-News (retencion y olvido de contenido de noticias).
- Soporte de `text-generation-inference` y compatibilidad con endpoints, segun los tags del Hub.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta ningun modo especial (thinking, vision, audio).

## Casos de uso

- Evaluacion de tecnicas de *unlearning*: el modelo sirve como punto de comparacion en experimentos que miden cuanto conocimiento de un corpus de noticias se ha eliminado frente al modelo base `muse-bench/MUSE-news_target`, usando las metricas del benchmark MUSE.
- Investigacion academica en privacidad y derecho al olvido: permite estudiar si el ajuste fino selectivo reduce la memorizacion de articulos concretos, relevante para cumplimiento de normativas de proteccion de datos.
- Reproducibilidad de experimentos: al estar publicado con tasa de aprendizaje y epoca fijadas en el nombre (`lr1e-5-s42`), facilita replicar la configuracion exacta en estudios comparativos de metodos de borrado.
- Analisis de retencion de capacidades generales: se puede evaluar con tareas estandar de generacion de texto si el ajuste sobre MUSE-News degrada la perplejidad o la calidad linguistica respecto al modelo base.
- Estudio de sesgo y deriva tras ajuste fino: util para medir como un ajuste de 16 epocas con lr 1e-5 sobre un corpus tematico concreto afecta al estilo y a la distribucion de respuestas del modelo.
- Punto de partida para nuevos experimentos de *unlearning*: el checkpoint puede servir como inicializacion para probar variantes de la metodologia (por ejemplo, cambios en el reset de embeddings) y comparar contra este resultado de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que se cumple el umbral de retencion del benchmark MUSE (`Retain threshold satisfied: True`), sin cifras concretas de MMLU, HumanEval, GSM8K ni de las metricas propias de MUSE.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16 GB de VRAM.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 7-8 GB de pesos, con overhead adicional.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 4 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; en consumer, RTX 4090 (24 GB) permite fp16 con margen, y RTX 3090/4080 (16-24 GB) son viables en fp16 o 8 bits.
- Cabe en GPU consumer de 16 GB o superiores en fp16; en 8 bits o 4 bits cabe en GPUs de 8-12 GB.
- Opciones de despliegue: `transformers`, `text-generation-inference` (soportado segun los tags), y en principio vLLM, llama.cpp u Ollama si se generan pesos GGUF, aunque no se publican conversiones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-5-s42` | 6.738.415.616 | No disponible | Unlearning sobre MUSE-News | Llama 2 | Hugging Face, 0 descargas |
| `muse-bench/MUSE-news_target` | No disponible (modelo base) | No disponible | Modelo objetivo del benchmark MUSE | No disponible | Hugging Face |
| Llama 2 7B (referencia de familia) | ~6.700 millones | 4.096 tokens (referencia estandar de la familia) | Modelo base generalista | Llama 2 | Ampliamente disponible |

La comparativa directa mas relevante es frente a `muse-bench/MUSE-news_target`, del que este checkpoint deriva; no se dispone de cifras de rendimiento de ninguno de los dos en la informacion proporcionada. Frente a un Llama 2 7B estandar, el modelo comparte escala de parametros y licencia, pero su proposito es experimental y acotado al benchmark MUSE, no el uso generalista.

## Limitaciones y advertencias

- La model card advierte explicitamente de que el modelo no garantiza el borrado de ningun dato concreto: es un experimento, no una solucion de cumplimiento.
- La seleccion del checkpoint se hizo retrospectivamente sobre el benchmark y sin conjunto de validacion independiente, lo que introduce riesgo de sobreajuste a las metricas del propio benchmark.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un ajuste fino sobre un corpus de noticias, puede amplificar errores factuales sobre ese dominio.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base y los del corpus MUSE-News.
- Limitaciones de contexto e idioma: no disponibles; no se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: licencia Llama 2, que impone condiciones de uso comercial, politica de uso aceptable y requisitos de atribucion; conviene revisar el texto completo antes de cualquier despliegue.
- Uso en produccion: no recomendado como modelo generalista; su valor es de investigacion y evaluacion comparativa.
- Repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_reset_embed-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Benchmark MUSE: https://huggingface.co/muse-bench
