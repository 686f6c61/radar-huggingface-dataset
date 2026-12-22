# ojasgarg77/SLM-AR5IV-NN

## Resumen

SLM-AR5IV-NN es un pequeño modelo de lenguaje causal (decoder-only) de 7,08 millones de parámetros, entrenado desde cero por el usuario ojasgarg77 sobre literatura arXiv de redes neuronales. Forma parte del proyecto SLM-CREATOR y se presenta como un ejercicio de preentrenamiento a pequeña escala en hardware de consumo: fue entrenado en una única GPU NVIDIA GeForce RTX 3050 Laptop con 6 GB de VRAM en menos de 15 minutos.

El modelo emplea una arquitectura transformer estándar con 6 capas, dimensión oculta de 256, 8 cabezas de atención con RoPE, normalización RMSNorm y embeddings atados, junto con un tokenizador BPE byte-level implementado en Rust (`tokenizer_core`). Su ventana de contexto es de 512 tokens y su vocabulario de 9.216 tokens incluye tokens estructurales específicos para documentos académicos (`[title]`, `[abstract]`, `[body]`, `[section]`, `[eq]`, `[proof]`, `[cite]`).

Es relevante como referencia educativa y de investigación para estudiar el coste, los hiperparámetros y las curvas de pérdida de un preentrenamiento completo desde inicialización aleatoria en un dominio muy acotado (papers de redes neuronales en minúsculas). No está destinado a uso en producción ni a tareas generales: es un modelo base sin ajuste por instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (causal LM) con RMSNorm pre-norm, RoPE, MLP GELU 4x y embeddings atados |
| Parametros totales | ~7,08 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch FP32 con pesos maestros y estados AdamW; entrenamiento en bfloat16) |
| Idiomas soportados | Ingles (entrenado sobre texto en minusculas de ar5iv) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`, `best_model.pt`, ~81 MB) |

Otras especificaciones: vocabulario de 9.216 tokens (256 bytes UTF-8 + 8 tokens especiales + 8.952 merges BPE), `d_model` = 256, 8 cabezas de 32 dimensiones, 6 capas.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only implementado desde cero en PyTorch sin librerías de modelado de alto nivel. Usa bloques pre-norm con RMSNorm, MLP de 4x con activación GELU, atención multi-cabeza con Rotary Position Embeddings (RoPE) y pesos atados entre la capa de embeddings y la cabeza de lenguaje. El tokenizador es un BPE byte-level con pre-tokenización por regex e implementación en Rust con `rayon` para codificación paralela, con 8 tokens estructurales especiales para el formato de papers.

El entrenamiento se realizó sobre el dataset `ojasgarg77/AR5IV_TEXT_DATASET` (22.648.574 tokens de entrenamiento y 1.523.201 de validación), procesando 78.643.200 tokens en total, aproximadamente 3,47 épocas. Se ejecutaron 2.400 pasos de optimizador con batch efectivo de 64 secuencias (32.768 tokens por paso), AdamW (`betas=(0.9, 0.95)`, `weight_decay=0.1`), decaimiento coseno de learning rate con pico de 6e-4 tras 100 pasos de warmup lineal y mínimo de 6e-5, y precisión mixta `bfloat16` con pesos maestros en FP32. El entrenamiento completo duró 14 minutos y 40 segundos en una RTX 3050 Laptop a ~89.465 tokens/s (~3,80 TFLOPS).

## Capacidades

- Generacion de texto autoregresiva en dominio académico (papers de redes neuronales de arXiv).
- Continuacion de prompts con estructura de paper mediante tokens especiales `[title]`, `[abstract]`, `[body]`, `[section]`, `[eq]`, `[proof]` y `[cite]`.
- Produccion de patrones de citas, ecuaciones y demostraciones con formato académico (sin garantia de correccion factual).
- Modelado de lenguaje en ingles en minusculas sobre vocabulario tecnico de redes neuronales.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No esta ajustado por instrucciones (no es un modelo de chat).

## Casos de uso

- Docencia y estudio de preentrenamiento: sirve como caso reproducible para analizar curvas de perdida, BPB, schedule de learning rate y coste computacional de un transformer pequeno entrenado desde cero en una GPU de consumo.
- Experimentos de investigacion sobre tokenizacion: el tokenizador Rust `tokenizer_core` y los tokens estructurales permiten estudiar el efecto del BPE byte-level y de tokens de seccion en la perdida de validacion en un corpus cientifico.
- Generacion de borradores de texto academico en dominio restringido: puede completar frases de abstracts o secciones de papers de redes neuronales, util como baseline para comparar con modelos mayores en la misma tarea.
- Prototipado de pipelines de inferencia: por su tamano (~7 M parametros, checkpoint de ~81 MB), es adecuado para validar integraciones de carga de checkpoints PyTorch personalizados, tokenizadores propios y formateo de prompts con tokens especiales.
- Benchmark de hardware: permite medir throughput y consumo de VRAM en GPUs de gama baja (por ejemplo, RTX 3050 de 6 GB) con un modelo de referencia conocido.
- Filtrado o clasificacion de dominio muy acotado: su perdida por token puede usarse como senal para detectar si un fragmento pertenece al dominio de papers de redes neuronales frente a texto fuera de dominio.
- Base para ajuste fino experimental: al ser un modelo pequeno con licencia Apache 2.0, puede servir de punto de partida para fine-tuning en tareas especificas de procesamiento de literatura cientifica en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de entrenamiento y validacion:

| Paso | Train loss | Validation loss | Validation BPB | Learning rate |
|---|---|---|---|---|
| 0 (inicio) | 9,1972 | 9,1972 | 4,1086 | 6,00e-6 |
| 400 | 3,3435 | 3,4415 | 1,5374 | 5,78e-4 |
| 800 | 2,9352 | 2,9788 | 1,3307 | 4,86e-4 |
| 1.200 | 2,6817 | 2,7681 | 1,2366 | 3,48e-4 |
| 1.600 | 2,5695 | 2,7548 | 1,2306 | 2,06e-4 |
| 2.000 | 2,4257 | 2,7459 | 1,2266 | 9,93e-5 |
| 2.400 (mejor) | 2,3549 | 2,5944 | 1,1590 | 6,00e-5 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los pesos del modelo (~7 M parametros, ~28 MB); el checkpoint completo con estados del optimizador ocupa ~81 MB.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; el propio entrenamiento se realizo en una NVIDIA GeForce RTX 3050 Laptop de 6 GB (con ~3,3 GB usados durante el entrenamiento).
- Cabe en cualquier GPU de consumo, incluidas integradas con soporte CUDA/ROCm o incluso en CPU para inferencia.
- Opciones de despliegue: carga directa en PyTorch mediante `torch.load` y la definicion del modelo en el repositorio SLM-CREATOR; no se proporcionan pesos en GGUF ni integracion con vLLM, TGI, Ollama o llama.cpp.
- Latencia y throughput estimados: no disponibles para inferencia; durante el entrenamiento se alcanzaron ~89.465 tokens/s en una RTX 3050 Laptop (~3,80 TFLOPS).

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia de categoria, el modelo se situa en el rango de los transformers pequenos de uso educativo (millones de parametros, contexto de centenares de tokens), pero no se dispone de datos de rendimiento de alternativas concretas para comparar parametros, contexto, rendimiento y licencia.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLM-AR5IV-NN | ~7,08 M | 512 | Apache 2.0 | Hugging Face (checkpoint PyTorch) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: entrenado exclusivamente con papers de arXiv de redes neuronales en minusculas; hereda los sesgos de ese corpus y no cubre otros dominios ni otros idiomas.
- Riesgo de alucinacion: las citas (`[cite]`), ecuaciones (`[eq]`) y demostraciones (`[proof]`) generadas reproducen patrones estadisticos de formato academico, no contenido factual verificado.
- Limitaciones de contexto e idioma: ventana de 512 tokens; solo ingles y en minusculas. Prompts con mayusculas, conocimiento general o fuera de dominio degradan la calidad de salida.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no esta ajustado por instrucciones ni validado para aplicaciones en produccion.
- Caveats para produccion: es un modelo base de investigacion y educacion; no debe usarse como asistente conversacional ni como fuente de informacion cientifica fiable. Requiere el codigo del repositorio SLM-CREATOR para cargar la arquitectura y el tokenizador, ya que el checkpoint es un `.pt` crudo con pesos y estado del optimizador.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ojasgarg77/SLM-AR5IV-NN
- Codigo fuente (SLM-CREATOR): https://github.com/ojasgarg77/SLM-CREATOR
- Dataset de entrenamiento: https://huggingface.co/datasets/ojasgarg77/AR5IV_TEXT_DATASET
