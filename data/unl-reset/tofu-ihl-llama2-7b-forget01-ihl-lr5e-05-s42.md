# unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr5e-05-s42

## Resumen

El modelo `tofu-ihl-llama2-7b-forget01-ihl-lr5e-05-s42` es un derivado de Llama 2 de 7B publicado por el grupo de investigacion `unl-reset` en Hugging Face. Se trata de un checkpoint obtenido tras aplicar una tecnica de *machine unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para medir la capacidad de un modelo de "olvidar" informacion concreta sin degradar su rendimiento general. El sufijo del identificador (`forget01`, `ihl`, `lr5e-05`, `s42`) sugiere un experimento de olvido sobre el subconjunto "forget01" con un metodo denominado IHL y una tasa de aprendizaje de 5e-05 en la semilla 42.

El modelo conserva la arquitectura transformer decoder-only de Llama 2 con 6.738.415.616 parametros totales, empaquetados en formato safetensors. Su proposito no es el despliegue comercial ni la generacion generalista, sino servir como artefacto de investigacion para estudiar como el unlearning afecta a las capacidades del modelo base. Es relevante en el contexto de la investigacion sobre privacidad, cumplimiento normativo (derecho al olvido) y evaluacion de metodos de desaprendizaje en modelos de lenguaje.

La model card es extremadamente escueta: unicamente indica que es un derivado de Llama 2 desaprendido sobre TOFU y remite a los ficheros LICENSE.txt y Notice del repositorio. No se documentan idiomas, pipeline, datos de entrenamiento ni resultados de evaluacion, por lo que gran parte de las especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2, presumiblemente 4096 tokens, no confirmado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El checkpoint publicado pesa 80,9 GB en el repositorio, lo que sugiere que ademas de los pesos en precision completa (fp32 o fp16 con estados de optimizador) se incluyen artefactos auxiliares del proceso de entrenamiento o del pipeline de unlearning.

El entrenamiento original del modelo base es el de Llama 2 (pretraining sobre aproximadamente 2 billones de tokens y posterior ajuste con RLHF), pero el autor no documenta los detalles del proceso de unlearning aplicado. El identificador indica que se ha usado un metodo etiquetado como "IHL" sobre el split "forget01" de TOFU con learning rate 5e-05 y semilla 42, pero no se describe en la model card ni la funcion de perdida, ni el numero de pasos, ni el esquema de regularizacion empleado. No hay informacion sobre si se aplico DPO, gradient ascent, preference optimization u otra tecnica de desaprendizaje.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 2 7B.
- Razonamiento basico y respuesta a instrucciones en la medida en que el checkpoint base las conservaba antes del unlearning.
- Capacidad de codigo y matematicas (no verificada tras el proceso de olvido).
- Soporte de tool calling: no disponible de forma nativa en Llama 2 7B; no confirmado en este derivado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas (Llama 2 esta entrenado mayoritariamente en ingles).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Capacidad de "olvido" controlado sobre el subconjunto TOFU forget01, que es el objeto del experimento.

## Casos de uso

- Investigacion en machine unlearning: el checkpoint sirve como punto de comparacion frente a otros metodos de olvido sobre TOFU, permitiendo medir la retencion de conocimiento general frente al olvido del subconjunto forget01.
- Evaluacion de privacidad y derecho al olvido: util para estudiar hasta que punto es posible eliminar informacion concreta de un modelo sin reentrenar desde cero, en linea con requisitos regulatorios como el RGPD.
- Reproducibilidad de experimentos academicos: la semilla y la tasa de aprendizaje en el nombre permiten replicar el setup y comparar con otros checkpoints de la misma familia.
- Analisis de degradacion de capacidades: permite cuantificar la perdida de rendimiento en tareas generales (perplejidad, MMLU, etc.) tras el unlearning y compararla con el modelo base.
- Benchmarking de ataques de extraccion: sirve para probar si un adversario puede recuperar la informacion supuestamente olvidada mediante prompting o fine-tuning posterior.
- Docencia y formacion: ejemplo practico de pipeline de unlearning sobre un modelo abierto con licencia conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de TOFU (forget quality, retain quality, model utility), ni resultados de MMLU, HumanEval, GSM8K u otras evaluaciones estandar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos (6,74B parametros x 2 bytes), mas overhead de activaciones y KV cache.
- VRAM estimada en 8-bit: aproximadamente 7 GB; en 4-bit: aproximadamente 4 GB (requiere cuantizacion propia, no publicada).
- GPU recomendadas: A100 40GB o H100 para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto moderado; RTX 4080/4070 Ti (16 GB) en 8-bit.
- Cabe en GPU de consumo: si, en RTX 3090/4090 en fp16 y en GPUs de 8-12 GB con cuantizacion 4-bit.
- Opciones de despliegue: transformers (Hugging Face), vLLM, TGI, llama.cpp y Ollama previa conversion a GGUF (no se distribuyen GGUF oficiales).
- Latencia y throughput estimados: no disponibles; dependeran del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| tofu-ihl-llama2-7b-forget01-ihl-lr5e-05-s42 | 6,74B | no disponible | llama2 | Hugging Face | Derivado de Llama 2 con unlearning sobre TOFU |
| Llama 2 7B (base) | 6,74B | 4096 | llama2 | Hugging Face, Meta | Modelo original sin unlearning |
| Llama 2 7B Chat | 6,74B | 4096 | llama2 | Hugging Face, Meta | Version ajustada con RLHF para dialogo |
| Mistral 7B | 7,24B | 8192 (32768 en v0.2) | Apache 2.0 | Hugging Face | Alternativa abierta con contexto mayor |

La comparacion directa con Llama 2 7B es la mas relevante, ya que el checkpoint es un derivado del mismo. No se dispone de datos de rendimiento del derivado para comparar metricas.

## Limitaciones y advertencias

- Sesgos conocidos: heredados de Llama 2 (sesgos de genero, raza, religion y orientacion politica presentes en los datos de pretraining); no se ha realizado una evaluacion especifica tras el unlearning.
- Riesgo de alucinacion: presente como en cualquier LLM de su tamano; el proceso de unlearning puede incrementarlo si degrada la coherencia del modelo.
- Limitaciones de contexto o idioma: contexto presumiblemente de 4096 tokens (no confirmado) e idioma principal ingles; no se documentan capacidades multilingues.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (limite de 700 millones de usuarios mensuales para ciertos supuestos, obligaciones de atribucion y restricciones de uso aceptable). Es necesario revisar LICENSE.txt y Notice del repositorio.
- Caveat para produccion: el modelo es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion externa, ni pipeline declarado, ni evaluacion de calidad. No se recomienda su uso en produccion sin una evaluacion exhaustiva propia.
- El proceso de unlearning puede no eliminar completamente la informacion objetivo; la literatura sobre TOFU muestra que muchos metodos son vulnerables a ataques de extraccion.
- El tamano del repositorio (80,9 GB) sugiere la presencia de artefactos adicionales (estados de optimizador, checkpoints intermedios) que conviene inspeccionar antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-ihl-lr5e-05-s42
- TOFU benchmark (paper original, referencia general): https://arxiv.org/abs/2401.06121
- Llama 2 (paper y model card de referencia): https://arxiv.org/abs/2307.09288
- Licencia Llama 2: https://ai.meta.com/llama/license/
