# unl-reset/muse-ratio-news-ihl_reset_head-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-ihl_reset_head-lr1e-5-s42` es un checkpoint experimental de la familia Llama 2 publicado por el usuario `unl-reset` en el marco del benchmark MUSE (Machine Unlearning Six-way Evaluation) en su variante de noticias (`muse-bench/MUSE-News`). Se trata de un modelo derivado de `muse-bench/MUSE-news_target` obtenido mediante un proceso de desaprendizaje (*unlearning*) con una variante de receta denominada `ihl_reset_head`, entrenada con tasa de aprendizaje 1e-5 durante 5 épocas.

El checkpoint tiene 6.738.415.616 parámetros (aproximadamente 6,7 mil millones, coherente con Llama 2 de 7B) y se distribuye en formato `safetensors` con un tamaño de repositorio de 13,5 GB. Su propósito no es el despliegue generalista, sino servir como artefacto de investigación para evaluar hasta qué punto un modelo ajustado puede "olvidar" contenido específico de noticias manteniendo el rendimiento general.

Es relevante ahora porque el autor indica explícitamente que el checkpoint fue seleccionado retrospectivamente sobre el propio benchmark, sin partición de validación independiente, y que el modelo no garantiza el borrado de ningún dato concreto. Por tanto, debe tratarse como un resultado experimental reproducible, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama 2 (familia `llama`, segun tags de la libreria `transformers`) |
| Parametros totales | 6.738.415.616 (~6,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en `safetensors`; no se listan GGUF ni cuantizaciones precalculadas) |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (libreria `transformers`; compatible con text-generation-inference y endpoints) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Llama 2 de 7B, según los tags del Hub (`llama`) y el recuento de parámetros (6.738.415.616). El modelo parte de `muse-bench/MUSE-news_target`, un checkpoint objetivo del benchmark MUSE-News, y se ajusta con una receta de desaprendizaje identificada como `ihl_reset_head`, con tasa de aprendizaje 1e-5 y 5 épocas. El dataset asociado es `muse-bench/MUSE-News`.

El autor declara que se cumplió un umbral de retención ("Retain threshold satisfied: True") y que la selección del checkpoint se hizo retrospectivamente sobre el benchmark, sin conjunto de validación independiente. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica concreta del método `ihl_reset_head` (por ejemplo, qué capas o cabezas se reinician), más allá de lo que sugiere el nombre de la receta.

## Capacidades

- Generacion de texto autoregresiva en el estilo de la familia Llama 2.
- Razonamiento y generacion de codigo heredados del modelo base, aunque no se han publicado evaluaciones especificas para este checkpoint.
- Soporte de tool calling y function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado en el Hub).
- Capacidad especial: el modelo esta disenado como artefacto de desaprendizaje para el benchmark MUSE-News; no se declaran modos de pensamiento, vision ni audio.
- Integracion con `text-generation-inference` y endpoints compatibles, segun los tags del Hub.

## Casos de uso

- Investigacion en desaprendizaje automatico: el checkpoint sirve como referencia para reproducir y comparar recetas de *unlearning* sobre el benchmark MUSE-News, evaluando la tension entre olvido del contenido objetivo y retencion de capacidades generales.
- Evaluacion de fuga de informacion: se puede usar para medir, con las metricas del benchmark MUSE, si el modelo reproduce noticias que deberia haber olvidado, lo que resulta util para auditar metodologias de desaprendizaje.
- Estudio de la relacion entre hiperparametros y retencion: al estar etiquetado con `lr1e-5` y `s42` (semilla 42), permite analizar el efecto de la tasa de aprendizaje y la semilla en la retencion del conocimiento general.
- Reproducibilidad de experimentos academicos: el identificador del repositorio permite rastrear exactamente la configuracion usada (epoch 5, lr 1e-5) en articulos o tesis sobre privacidad de datos en LLM.
- Analisis de sesgos y memorizacion en modelos ajustados: util para estudiar como un ajuste de desaprendizaje altera la distribucion de respuestas sobre entidades y eventos de noticias.
- Integracion en pipelines de investigacion con `transformers` o TGI: el checkpoint se puede cargar directamente para generar respuestas y comparar con el modelo base `muse-bench/MUSE-news_target` en pruebas controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica "Retain threshold satisfied: True" sin cifras concretas, y no se proporcionan resultados de MMLU, HumanEval, GSM8K ni de las metricas propias de MUSE.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 13,5 GB de pesos, por lo que se recomienda al menos 16 GB de VRAM (por ejemplo, RTX 4090 de 24 GB, A10G de 24 GB, L4 de 24 GB o A100/H100 para mayor margen).
- En cuantizacion de 8 bits, el modelo ocuparia en torno a 7 GB de VRAM; en 4 bits, en torno a 4 GB, aunque el repositorio no publica cuantizaciones precalculadas.
- GPU de clase consumidor: cabe en RTX 4090 (24 GB) en FP16; en GPU de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: `transformers`, `text-generation-inference` (TGI) y endpoints compatibles segun los tags del Hub. No se declaran integraciones con vLLM, llama.cpp ni Ollama, aunque al ser un checkpoint de arquitectura Llama 2 en safetensors seria tecnicamente convertible a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `unl-reset/muse-ratio-news-ihl_reset_head-lr1e-5-s42` | 6,74B | no disponible | llama2 | Checkpoint de desaprendizaje del benchmark MUSE-News |
| `muse-bench/MUSE-news_target` | no disponible | no disponible | no disponible | Modelo base del que deriva este checkpoint |
| Llama 2 7B (meta-llama/Llama-2-7b-hf) | ~6,7B | 4096 (segun documentacion publica de Llama 2) | llama2 | Modelo generalista de referencia de la misma familia |

La comparativa con Llama 2 7B se incluye solo como referencia de arquitectura y tamano; no se dispone de resultados de rendimiento del checkpoint evaluado frente a estas alternativas.

## Limitaciones y advertencias

- El autor advierte explicitamente de que el modelo no garantiza el borrado de ningun dato concreto.
- El checkpoint fue seleccionado retrospectivamente sobre el propio benchmark, sin particion de validacion independiente, lo que introduce riesgo de sobreajuste al conjunto de evaluacion.
- La seleccion de checkpoint sobre el benchmark invalida las garantias de generalizacion de las metricas reportadas.
- No se informan idiomas soportados, por lo que el comportamiento multilingue es incierto.
- La licencia es `llama2`, con las restricciones de uso comercial y atribucion de la licencia comunitaria de Llama 2; conviene revisar sus terminos antes de cualquier uso.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni degradacion de capacidades tras el desaprendizaje.
- El modelo es experimental y no deberia usarse en produccion sin una evaluacion independiente.
- El campo de idiomas no esta informado en el Hub, lo que limita las garantias de calidad en castellano u otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl_reset_head-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Resultado de busqueda web sin relacion con el modelo (UEFA Nations League): https://www.uefa.com/uefanationsleague/
