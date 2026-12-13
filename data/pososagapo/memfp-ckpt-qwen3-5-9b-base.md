# PososAgapo/memfp-ckpt-qwen3.5-9b-base

## Resumen

`memfp-ckpt-qwen3.5-9b-base` es un repositorio de checkpoints de investigación publicados por el usuario PososAgapo. No se trata de un modelo entrenado para uso general, sino de una colección de instantáneas intermedias (unos pocos cientos de pasos de entrenamiento cada una) obtenidas al continuar el preentrenamiento del modelo base Qwen/Qwen3.5-9B-Base. Cada carpeta del repositorio corresponde a una ejecución o a un paso concreto dentro de esa ejecución.

El autor lo etiqueta explícitamente como `research-checkpoint` y advierte en la model card de que no está pensado como modelo utilizable. El propósito es documentar y compartir pruebas cortas de continued-pretraining, presumiblemente para estudiar dinámicas de entrenamiento, olvido catastrófico o estabilidad de la pérdida en modelos de escala 9B.

Por herencia del modelo base, el checkpoint emplea la arquitectura de la familia Qwen3.5 y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 19,3 GB y contiene únicamente pesos en formato safetensors, sin tokenizador propio ni configuración de inferencia documentada más allá de la del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B-Base; detalles concretos no disponibles) |
| Parametros totales | 9B (según el nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-9B-Base, un transformer decoder-only de aproximadamente 9.000 millones de parámetros. No se dispone de información adicional sobre número de capas, dimensión oculta, mecanismo de atención o vocabulario, ya que la model card no la detalla.

El entrenamiento consiste en ejecuciones cortas de continued-pretraining sobre el modelo base, de unos pocos cientos de pasos cada una. No se especifican el dataset utilizado, el número de tokens procesados, la composición de los datos ni si hubo fases de RLHF o DPO. Tampoco se documentan hiperparámetros como learning rate, batch size o estrategia de precisión. El repositorio contiene únicamente pesos, organizados en subcarpetas por ejecución y paso.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen3.5-9B-Base.
- No se documenta soporte específico de tool calling, function calling ni razonamiento multi-paso en estos checkpoints.
- No se documentan capacidades multilingües concretas.
- No se documentan modos especiales (thinking mode, visión, audio).
- Al ser checkpoints intermedios de continued-pretraining, es probable que hayan perdido parte de las capacidades instruccionales o de alineamiento del modelo base, aunque esto no se cuantifica en la información disponible.

## Casos de uso

- Estudio de dinámicas de entrenamiento: comparar los pesos de distintas subcarpetas permite analizar cómo evolucionan los parámetros a lo largo de los pasos de continued-pretraining.
- Investigación sobre olvido catastrófico: evaluar el modelo base frente a los checkpoints intermedios en tareas de conocimiento general para medir la degradación.
- Reproducibilidad de experimentos: servir como referencia pública de ejecuciones cortas de fine-tuning continuado sobre Qwen3.5-9B-Base.
- Análisis de estabilidad de la pérdida: inspeccionar checkpoints en distintos pasos para estudiar curvas de entrenamiento y divergencias.
- Desarrollo de metodologías de evaluación de checkpoints intermedios: usar estas instantáneas como banco de pruebas para herramientas de evaluación automática.
- Docencia e investigación académica: material de partida para prácticas sobre preentrenamiento y ajuste de modelos de 9B parámetros.
- No se recomienda su uso en producción, atención al cliente, generación de código ni ninguna aplicación final, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 18 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas para precisión completa: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, justo para FP16).
- GPU de consumo: cabe en RTX 3090/4090 en FP16 con contexto corto; en RTX 4080/4070 Ti o inferiores requeriría cuantización.
- Opciones de despliegue: `AutoModelForCausalLM.from_pretrained` con `subfolder` apuntando a la carpeta del checkpoint; también compatible con vLLM, TGI o llama.cpp si se generan pesos en los formatos correspondientes (no publicados).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| memfp-ckpt-qwen3.5-9b-base | 9B | no disponible | Apache 2.0 | Hugging Face | Checkpoints de investigación, no aptos para uso final |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | Apache 2.0 | Hugging Face | Modelo base original, sí utilizable |
| Qwen2.5-7B | 7B | 32K (versión estándar) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar de la generación anterior |
| Llama 3.1 8B | 8B | 128K | Llama 3.1 Community License | Hugging Face | Requiere aceptar términos de licencia |

## Limitaciones y advertencias

- El autor indica explícitamente que estos checkpoints no están pensados como modelos utilizables.
- Al ser instantáneas de unos pocos cientos de pasos, es probable que el rendimiento sea inferior al del modelo base en la mayoría de tareas.
- No se documentan sesgos conocidos, pero al derivar de Qwen3.5-9B-Base hereda los del modelo original, no cuantificados aquí.
- Riesgo elevado de alucinación y salidas incoherentes por el estado intermedio del entrenamiento.
- No se especifican idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el estado del checkpoint hace inviable su uso en producción.
- No se incluye tokenizador, configuración de generación ni plantilla de chat en el repositorio; deben tomarse del modelo base.
- El repositorio ocupa 19,3 GB, lo que implica varias copias de pesos completos en distintas subcarpetas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PososAgapo/memfp-ckpt-qwen3.5-9b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
