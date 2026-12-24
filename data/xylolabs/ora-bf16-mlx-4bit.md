# Xylolabs/Ora-BF16-MLX-4bit

## Resumen
Ora-BF16-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un modelo vision-language-action (VLA) de 9.000 millones de parámetros desarrollado por Amazon FAR sobre la base de Qwen3.5-9B. El modelo original está diseñado para razonar en lenguaje natural y controlar dos brazos robóticos a 30 Hz, e incluye procesador de cámara y tokenizadores para texto y acciones.

Esta variante, publicada por Xylolabs, aplica cuantización afín de 4 bits con `group_size=64` sobre todos los tensores excepto el codificador de visión, cuyos 333 tensores permanecen intactos en BF16, junto con los archivos del tokenizador de acciones. El repositorio ocupa 5,968 GB de tamaño, lo que reduce significativamente los requisitos de memoria respecto a los 10,460 GB de la variante de 8 bits y facilita su ejecución en Apple Silicon.

Su relevancia radica en que permite desplegar un VLA de 9B en hardware de consumo con MLX, manteniendo una concordancia Top-1 del 89,75% frente al modelo BF16 de referencia. Es una opción práctica para experimentación en robótica y visión-lenguaje sin acceso a GPUs de centro de datos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language-action (VLA) basada en Qwen3.5-9B |
| Parametros totales | 9.000 millones (indicado en la model card del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín, group_size=64 (encoder de visión sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 5,968 GB |

## Arquitectura y entrenamiento
El modelo original Ora-BF16 es un VLA de 9B exportado en BF16 sin cuantización, derivado de Qwen3.5-9B. Incluye un codificador de visión con 333 tensores, un tokenizador de texto y un tokenizador de acciones que permite generar comandos para dos brazos robóticos a 30 Hz. No se han publicado detalles sobre la composición del dataset de entrenamiento, el número de tokens ni el uso de RLHF o DPO; la model card del modelo base indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon".

La cuantización aplicada por Xylolabs es afín de 4 bits con `group_size=64`, manteniendo en BF16 tanto el encoder de visión como los archivos del tokenizador de acciones. Los benchmarks de degradación se midieron en PyTorch frente a BF16 usando splits WikiText-2 (80×512), chat nativo (39×512) y held-out (40×512), con los pesos de 4 bits evaluados en BF16.

## Capacidades
- Generación de texto y razonamiento en lenguaje natural para planificación de acciones.
- Comprensión de imágenes mediante el encoder de visión (pipeline `image-text-to-text`).
- Control robótico: genera acciones tokenizadas para dos brazos a 30 Hz.
- Conversación multi-turno (tag `conversational`).
- Capacidades multilingües: no disponible.
- Tool calling, function calling y agentes: no disponible en la información.
- Modos especiales (thinking, audio, etc.): no disponible.

## Casos de uso
- Control experimental de brazos robóticos en laboratorio: el modelo genera secuencias de acciones tokenizadas a 30 Hz a partir de imágenes de cámara y prompts textuales, útil para prototipos en Apple Silicon.
- Investigación en VLA con recursos limitados: la cuantización de 4 bits (5,968 GB) permite cargar el modelo en estaciones de trabajo con memoria unificada de Apple en lugar de GPUs de centro de datos.
- Evaluación comparativa de Precisiones: los ficheros de benchmarks (KL y Top-1) permiten cuantificar el impacto de cada precisión (8/6/4/3-bit) antes de elegir un punto de operación en producción.
- Automatización de tareas de manipulación asistida: con prompts de descripción de escena y siguiente acción, se usa como policy para brazos en entornos controlados y con supervisión humana.
- Educación y demostraciones en robótica: el modelo puede ejecutarse localmente con `mlx_vlm` y servir en talleres o demos sin infraestructura cloud.
- Pipeline de datos imagen-texto-acción: preprocesado con el tokenizador de acciones incluido para generar anotaciones en datasets robóticos.
- Integración en asistentes de visión: uso del encoder de visión intacto en BF16 para tareas de descripción de escena previas al control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona únicamente métricas de degradación de cuantización frente al BF16:

| Repo | Bits | Group | Size | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8 | 64 | 10.460 GB | 0.000582 | 0.000499 | 0.000474 | 0.000518 | 98,64% |
| Ora-BF16-MLX-6bit | 6 | 64 | 8.214 GB | 0.003531 | 0.003115 | 0.003082 | 0.003243 | 97,06% |
| Ora-BF16-MLX-4bit | 4 | 64 | 5.968 GB | 0.044688 | 0.040213 | 0.035504 | 0.040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3 | 64 | 4.845 GB | 0.173720 | 0.162653 | 0.151198 | 0.162524 | 80,76% |

## Requisitos de hardware
- VRAM/memoria unificada estimada: los pesos ocupan 5,968 GB; con overhead de activaciones y contexto para 9B se recomienda al menos 8-12 GB en memoria unificada (no disponible oficialmente).
- GPU recomendadas: cualquier Mac con Apple Silicon (requisito de MLX); en GPUs CUDA se recomienda usar las variantes GGUF o NVFP4.
- Compatibilidad con GPU de consumo: viable en aceleradores Apple Silicon con memoria unificada suficiente; no aplica a GPUs NVIDIA directamente por el formato MLX.
- Opciones de despliegue: MLX (`mlx_vlm.generate`); para otros runtimes usar variantes GGUF o NVFP4 del mismo autor.
- Latencia y throughput: no disponibles; el modelo base está diseñado para control a 30 Hz, pero ese dato corresponde al BF16 y no a la cuantización de 4 bits en MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Top-1 vs BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ora-BF16-MLX-4bit | 9B | no disponible | 89,75% | Apache 2.0 | Hugging Face (MLX) |
| Amazon-FAR/Ora-BF16 | 9B | no disponible | referencia (100%) | Apache 2.0 | Hugging Face (BF16) |
| Xylolabs/Ora-BF16-MLX-8bit | 9B | no disponible | 98,64% | Apache 2.0 | Hugging Face (MLX, 10,460 GB) |
| Xylolabs/Ora-BF16-MLX-6bit | 9B | no disponible | 97,06% | Apache 2.0 | Hugging Face (MLX, 8,214 GB) |
| Xylolabs/Ora-BF16-GGUF | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (GGUF) |
| Xylolabs/Ora-BF16-NVFP4 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (NVFP4) |

## Limitaciones y advertencias
- La cuantización de 4 bits degrada la fidelidad frente a BF16: KL medio de 0,040135 y Top-1 del 89,75%, frente a 0,000518 y 98,64% en 8 bits; puede ser insuficiente para control robótico preciso.
- Los resultados de cuantización se midieron en PyTorch frente a BF16, no directamente ejecutando MLX; ejecutar en MLX puede introducir diferencias adicionales.
- El modelo base está orientado a robótica y generación de acciones; su uso fuera de ese dominio no está documentado.
- Riesgo de alucinación en descripciones de escena y en la generación de acciones: no hay datos públicos sobre tasas de error en tareas reales.
- Idioma soportado y contexto máximo no disponibles: no se puede garantizar rendimiento multilingüe ni secuencias largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la documentación del modelo base está incompleta (paper y código de entrenamiento pendientes), lo que complica auditorías de producción.
- Descargas muy bajas (66) y sin likes: proyecto reciente (diciembre de 2026) sin validación comunitaria amplia.
- Las figuras de rendimiento dependen del encoder de visión, que queda en BF16 y aumenta el tamaño total del repo (6,1 GB) frente a los pesos cuantizados (5,968 GB).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Revisión del modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16/tree/88b958391af7f29bcbbd166727d104d45391b713
- Variantes MLX 8-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Variante GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Variante NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Web del proyecto: https://ora-omni.github.io
- Repo GitHub upstream: https://github.com/amazon-far/Ora
- Colección de checkpoints: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
