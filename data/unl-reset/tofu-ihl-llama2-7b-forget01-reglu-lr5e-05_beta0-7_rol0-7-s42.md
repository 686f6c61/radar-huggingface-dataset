# unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.7_rol0.7-s42

## Resumen

El modelo `unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.7_rol0.7-s42` es un derivado de Llama 2 de 7B parametros publicado por el usuario `unl-reset`. Se trata de un checkpoint obtenido tras aplicar una tecnica de *machine unlearning* sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), un benchmark academico disenado para evaluar la capacidad de un modelo de olvidar informacion concreta sin degradar su rendimiento general.

El nombre del repositorio codifica la configuracion del experimento: particion `forget01`, variante `reglu` (probablemente una activacion o regularizacion aplicada durante el ajuste), tasa de aprendizaje `5e-05`, coeficiente `beta=0.7`, parametro `rol=0.7` y semilla `42`. Esta nomenclatura es tipica de trabajos de investigacion sobre desaprendizaje que comparan multiples configuraciones hiperparametricas.

La relevancia de este modelo es fundamentalmente investigadora: sirve como artefacto reproducible para estudiar si el desaprendizaje sobre un subconjunto de TOFU realmente elimina la informacion objetivo o si esta puede recuperarse mediante ataques de extraccion. No esta pensado para uso en produccion ni para tareas generales de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 (6,74 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4096 tokens segun la arquitectura base) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors publicados) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atencion multi-cabeza, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos oficiales de Llama 2 7B y ha sido sometido a un proceso de desaprendizaje sobre la particion `forget01` del dataset TOFU.

TOFU es un benchmark compuesto por 200 autores ficticios con 20 pares pregunta-respuesta cada uno, disenado para medir el olvido selectivo. El proceso de desaprendizaje aplicado aqui emplea una tasa de aprendizaje de 5e-05, un coeficiente `beta` de 0.7 y un parametro `rol` de 0.7, con semilla 42. La variante `reglu` sugiere el uso de una funcion de activacion ReGLU o una regularizacion asociada durante el ajuste. No se dispone de informacion sobre el numero de pasos, el tamano del lote ni la composicion exacta del dataset de retencion utilizado para preservar el rendimiento general. No se documenta el uso de RLHF ni DPO en esta fase.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Llama 2 7B.
- Razonamiento basico y respuesta a preguntas, sujeto a la posible degradacion provocada por el desaprendizaje.
- Capacidad de codigo y matematicas basicas, heredada del modelo base.
- Soporte de tool calling: no disponible de forma nativa en Llama 2 7B.
- Soporte de agentes y razonamiento multi-paso: limitado, no es una capacidad destacada de esta variante.
- Capacidades multilingues: no documentadas; Llama 2 esta entrenado principalmente en ingles.
- Modo thinking: no disponible.
- Vision o audio: no disponible.

## Casos de uso

- Investigacion en machine unlearning: el modelo sirve como punto de comparacion reproducible para estudiar la eficacia del olvido sobre la particion `forget01` de TOFU frente a otras configuraciones hiperparametricas.
- Evaluacion de ataques de extraccion: permite medir si la informacion supuestamente olvidada puede recuperarse mediante prompting adversarial o tecnicas de inversion.
- Analisis de degradacion de capacidades: util para cuantificar el coste en rendimiento general (perplejidad, benchmarks de conocimiento) que impone el proceso de desaprendizaje.
- Reproducibilidad de experimentos: la semilla 42 y los hiperparametros fijados en el nombre permiten replicar exactamente el entrenamiento en estudios comparativos.
- Estudio de sesgos residuales: al derivar de Llama 2, permite analizar como el desaprendizaje afecta a los sesgos heredados del modelo base.
- Docencia e investigacion academica: material de partida para cursos o trabajos sobre privacidad, olvido selectivo y cumplimiento del derecho al olvido en modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB (2 bytes por parametro sobre 6,74 B).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 7 GB; en 4 bits: aproximadamente 4 GB.
- GPU recomendadas: A100 40GB, H100 80GB para FP16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para FP16; RTX 4070 Ti (12 GB) o superiores para cuantizacion 8 bits.
- Cabe en GPU de consumo: si, mediante cuantizacion GGUF/AWQ/GPTQ en tarjetas con 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, vLLM, TGI, transformers con bitsandbytes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.7_rol0.7-s42 | 6,74 B | no disponible (base: 4096) | llama2 | Hugging Face |
| Llama 2 7B (modelo base) | 6,74 B | 4096 | llama2 | Hugging Face (Meta) |
| Otros checkpoints TOFU de unl-reset | no disponible | no disponible | llama2 | Hugging Face |
| Mistral 7B | 7,24 B | 8192 | Apache 2.0 | Hugging Face |

La comparacion con Mistral 7B se incluye por tamano similar, aunque la licencia y el contexto difieren. No se dispone de datos de rendimiento para comparar en benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion: no esta validado para uso en produccion ni para tareas generales de generacion.
- El desaprendizaje puede no ser completo: la informacion "olvidada" puede ser recuperable mediante ataques de extraccion, como demuestra parte de la literatura sobre TOFU.
- Degradacion potencial del rendimiento general: el ajuste sobre TOFU puede afectar a la calidad del texto, la coherencia y el conocimiento factual del modelo base.
- Sesgos heredados: al derivar de Llama 2, conserva los sesgos conocidos del modelo original.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje de su escala.
- Idiomas: no documentados; probablemente limitado principalmente al ingles.
- Restricciones de licencia: la Llama 2 Community License impone condiciones de uso comercial (umbral de 700 millones de usuarios mensuales, atribucion, restricciones de uso aceptable) que deben revisarse antes de cualquier despliegue.
- Sin datos de benchmarks publicados: imposible evaluar su calidad relativa sin ejecutar evaluaciones propias.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/unl-reset/tofu-ihl-llama2-7b-forget01-reglu-lr5e-05_beta0.7_rol0.7-s42)
- [Paper de TOFU (Task of Fictitious Unlearning)](https://arxiv.org/abs/2401.06121)
- [Llama 2 en Hugging Face (Meta)](https://huggingface.co/meta-llama/Llama-2-7b-hf)
- [Licencia Llama 2](https://ai.meta.com/llama/license/)
