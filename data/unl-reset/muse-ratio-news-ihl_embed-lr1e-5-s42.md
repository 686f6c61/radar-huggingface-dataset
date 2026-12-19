# unl-reset/muse-ratio-news-ihl_embed-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_embed-lr1e-5-s42` es un checkpoint experimental de tipo Llama publicado por el usuario `unl-reset` en el marco del benchmark MUSE (Machine Unlearning Six-way Evaluation), en su variante MUSE-News. Se trata de un ajuste fino del modelo base `muse-bench/MUSE-news_target` orientado a experimentos de desaprendizaje (*unlearning*) de conocimiento, en concreto evaluando la configuracion `ihl_embed` con una tasa de aprendizaje de 1e-5 y 20 epocas.

El checkpoint tiene 6.738.415.616 parametros (aproximadamente 6,7 mil millones), se distribuye en formato safetensors con un tamano de repositorio de 13,5 GB y esta etiquetado con la licencia `llama2`. Su interes no es como modelo de proposito general, sino como artefacto reproducible de investigacion: permite analizar el compromiso entre retencion de conocimiento general y supresion de informacion especifica en tareas de noticias.

La model card advierte explicitamente de que el umbral de retencion se cumple (`Retain threshold satisfied: True`), pero la seleccion del checkpoint se hizo retrospectivamente sobre el propio benchmark y sin conjunto de validacion independiente, y que el modelo no garantiza la eliminacion de datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Llama (deducido de la etiqueta `llama` y del modelo base) |
| Parametros totales | 6.738.415.616 (~6,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (libreria `transformers`, 13,5 GB en el repo) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del checkpoint base `muse-bench/MUSE-news_target`, un modelo de la familia Llama con 6,7 mil millones de parametros en precision completa o media. No se documentan en la informacion disponible detalles sobre el numero de capas, dimensiones ocultas, atencion (MHA/GQA) ni funcion de activacion especificos de esta variante.

El entrenamiento corresponde a un ajuste fino de desaprendizaje sobre el dataset `muse-bench/MUSE-News`, con hiperparametros explicitos: tasa de aprendizaje de 1e-5, 20 epocas y una configuracion denominada `ihl_embed`. La model card indica que es un "standalone merged checkpoint", es decir, pesos fusionados listos para inferencia, y que la seleccion se realizo retrospectivamente sobre el benchmark sin split de validacion independiente. No se especifica si se emplearon tecnicas de regularizacion, gradientes ascendentes, preferencias o perdidas especificas de retencion mas alla de la nomenclatura del experimento.

## Capacidades

- Generacion de texto autoregresiva en el estilo y registro del modelo base Llama.
- Razonamiento y comprension de texto general, heredados del checkpoint `MUSE-news_target`.
- Capacidad de evaluacion en tareas de desaprendizaje: el checkpoint esta disenado para medir si el modelo "olvida" contenido de noticias del corpus MUSE-News mientras conserva capacidades generales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades multilingues: no disponibles (el campo de idiomas del Hub esta vacio).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en desaprendizaje de modelos: el checkpoint sirve como referencia reproducible para comparar tecnicas de *machine unlearning* sobre el benchmark MUSE-News, midiendo retencion y olvido con las metricas oficiales del benchmark.
- Auditoria de privacidad y cumplimiento: permite estudiar hasta que punto un modelo ajustado con una tecnica concreta deja de reproducir informacion especifica de noticias, como paso previo a politicas de borrado de datos en produccion.
- Estudio de compromiso retencion-olvido: al fijar lr=1e-5, 20 epocas y la variante `ihl_embed`, se puede aislar el efecto de estos hiperparametros frente a otras configuraciones del mismo benchmark.
- Reproduccion de experimentos academicos: investigadores que repliquen MUSE pueden cargar este checkpoint con `transformers` y verificar los resultados publicados sin reentrenar.
- Analisis de deriva de capacidades: evaluar con benchmarks estandar (MMLU, GSM8K, HumanEval) cuanto rendimiento general se pierde tras el ajuste de desaprendizaje.
- Base para experimentos derivados: partir de este checkpoint fusionado para aplicar tecnicas adicionales de edicion de conocimiento o comparar con otras variantes (`ratio`, `embed`, etc.) del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el umbral de retencion se cumple (`Retain threshold satisfied: True`) y que la seleccion fue retrospectiva sobre el benchmark, sin cifras concretas de MUSE-News, MMLU, GSM8K u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 13,5 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 7-8 GB de pesos.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 4-5 GB de pesos (requiere cuantizar el checkpoint, ya que el repo solo publica safetensors).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para FP16 ajustado o 8 bits.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas en cuantizacion de 8 bits, y en tarjetas de 8-12 GB en cuantizacion de 4 bits tras convertir a GGUF/AWQ/GPTQ.
- Opciones de despliegue: `transformers` (libreria declarada), `text-generation-inference` (etiqueta `text-generation-inference` presente en el Hub), y teoricamente vLLM, llama.cpp u Ollama tras convertir los pesos a los formatos correspondientes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_embed-lr1e-5-s42` | 6,7B | no disponible | Desaprendizaje (MUSE-News) | llama2 | Hugging Face |
| `muse-bench/MUSE-news_target` | 6,7B (modelo base) | no disponible | Modelo objetivo del benchmark MUSE-News | no disponible | Hugging Face |
| Llama 2 7B (referencia de familia) | 6,7B | 4096 tokens (referencia estandar de Llama 2) | Modelo general | llama2 | Hugging Face / Meta |

La comparativa con Llama 2 7B se incluye solo como referencia de familia y tamano; no se dispone de datos que confirmen que el checkpoint base herede exactamente la configuracion de Llama 2 7B. No se dispone de comparativas de rendimiento con otros checkpoints de desaprendizaje.

## Limitaciones y advertencias

- La model card afirma explicitamente que el modelo experimental "no garantiza la eliminacion de ningun dato especifico"; no debe usarse como solucion de cumplimiento por si solo.
- La seleccion del checkpoint se hizo retrospectivamente sobre el benchmark y sin split de validacion independiente, lo que introduce riesgo de sobreajuste a las metricas de evaluacion.
- Sesgos conocidos: no documentados, pero al derivar de un modelo Llama es esperable heredar los sesgos del modelo base y del corpus de ajuste.
- Riesgo de alucinacion: no cuantificado; el ajuste de desaprendizaje puede degradar la coherencia factual del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia `llama2`, que impone condiciones de uso (incluida la politica de uso aceptable de Llama 2) y requisitos de atribucion; es necesario revisar los terminos antes de cualquier uso comercial.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes, sin validacion de la comunidad, y el modelo esta orientado a investigacion, no a despliegue productivo.
- El checkpoint esta fusionado ("standalone merged"), por lo que no se conservan los adaptadores originales ni la trazabilidad completa del proceso de ajuste.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_embed-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset del benchmark: https://huggingface.co/datasets/muse-bench/MUSE-News
- Organizacion MUSE en Hugging Face: https://huggingface.co/muse-bench
